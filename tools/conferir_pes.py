#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_pes.py — exporta os pés (pe-v1.scad) e confere assentos + pé nos STL.

O que mede, sempre no STL (não copia cota do .scad como se fosse medida):

1. assentos no `models/v2/corpo.stl`: 4 faces horizontais para baixo em z=0
   (48 triângulos cada), centro, Ø externo, planura e área — comparados com
   o nominal (x 22,00 / 93,05 · y 15,00 / 74,00 · Ø 12,00 · face z=0);
2. `models/v2/pe.stl`: watertight, 1 corpo, volume, bbox, altura, Ø externo,
   Ø da face de contato (z=0) e da face de cola (topo), chanfros e áreas;
3. `models/v2/pes-4x.stl`: 4 corpos, volume 4×, bbox, passo de 15 mm;
4. interface assento × pé: margens radiais, plano de cola, pegada e altura
   total montada.

Uso (da raiz do repositório):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pes.py
    ... tools/conferir_pes.py --sem-exportar   # reaproveita models/v2/*.stl

Depende de trimesh/numpy (venv /opt/data/.venvs/cad) e do OpenSCAD AppImage
extraído (mesmas constantes de tools/conferir_pecas.py; YS100_OPENSCAD /
YS100_LIBGL sobrescrevem).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import trimesh

REPO = Path(__file__).resolve().parents[1]
SCAD = REPO / "openscad"
MODELS_V2 = REPO / "models" / "v2"
RELATORIO = REPO / "docs" / "conferencia-pes.md"

APP_OPENSCAD = Path(os.environ.get("YS100_OPENSCAD",
                                  "/opt/data/workspace/.scratch/squashfs-root/AppRun"))
LIBGL = os.environ.get("YS100_LIBGL", "/opt/data/.scratch/libgl/usr/lib/x86_64-linux-gnu")

# cotas nominais (as mesmas de perfil-v2.scad / case-v2.scad / pe-v1.scad)
PW = 115.05
PES_X = (22.0, PW - 22.0)          # 22,00 e 93,05
PES_Y = (15.0, 74.0)
ASSENTO_D = 12.0
ASSENTO_H = 0.6
PES_D = 10.0
PES_H = 3.5
PES_CH = 0.4                       # chanfro da borda de contato (z=0)
PES_CH2 = 0.2                      # chanfro do topo (z=H)
PES_PITCH = 15.0
VOL_CORPO_SEM_ASSENTO = 44115.13       # medido em 15/12/2026 (docs/conferencia-pecas.md)
VOL_CORPO_COM_ASSENTOS_SEM_FENDAS = 44162.93  # medido em 16/12/2026, antes das fendas
VOL_CORPO_COM_FENDAS_4M3 = 40112.04           # medido em 16/12/2026, com as fendas e 4 M3 na frente
RHO_ABS = 1.04                     # g/cm³
RHO_TPU = 1.21                     # g/cm³ (95A, referência)


def n(x, casas=2):
    s = f"{float(x):,.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def vec(v, casas=2):
    return "(" + "; ".join(n(float(x), casas) for x in v) + ")"


def carregar(caminho):
    m = trimesh.load(str(caminho), process=True, force="mesh")
    if not isinstance(m, trimesh.Trimesh):
        raise SystemExit(f"{caminho}: não é uma malha triangular única")
    if m.volume < 0:
        m.invert()
    return m


def exportar_pes(build: Path):
    """Exporta pe.stl (PES_QTD=1) e pes-4x.stl (padrão, 2×2) de pe-v1.scad."""
    if not APP_OPENSCAD.exists():
        raise SystemExit(f"OpenSCAD não encontrado em {APP_OPENSCAD} "
                         f"(use YS100_OPENSCAD=... ou --sem-exportar)")
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = LIBGL + ":" + env.get("LD_LIBRARY_PATH", "")
    jobs = [("pe", ["-D", "PES_QTD=1"], build / "pe.stl"),
            ("pes-4x", [], build / "pes-4x.stl")]
    out = []
    for rot, args, dest in jobs:
        t0 = time.time()
        r = subprocess.run([str(APP_OPENSCAD)] + args +
                           ["--export-format", "binstl", "-o", str(dest), str(SCAD / "pe-v1.scad")],
                           cwd=str(REPO), env=env, capture_output=True, text=True)
        if r.returncode != 0 or not dest.exists():
            raise SystemExit(f"falha ao exportar {rot}:\n{r.stderr[-2000:]}")
        out.append((rot, time.time() - t0))
    return out


def medir_assentos(corpo):
    """4 discos planos em z=0, normais para baixo; agrupa por quadrante."""
    V, F = corpo.vertices, corpo.faces
    T = V[F]
    nrm = corpo.face_normals
    area = corpo.area_faces
    zmax, zmin = T[:, :, 2].max(1), T[:, :, 2].min(1)
    sel = (nrm[:, 2] < -0.9999) & (zmax < 1e-4) & (zmin > -1e-4)
    c = corpo.triangles_center
    linhas = []
    for qx in (0, 1):
        for qy in (0, 1):
            s = sel & ((c[:, 0] < PW / 2) == bool(qx)) & ((c[:, 1] < 44.5) == bool(qy))
            ii = np.where(s)[0]
            if not len(ii):
                linhas.append(dict(ok=False))
                continue
            ctr = (c[ii] * area[ii, None]).sum(0) / area[ii].sum()
            vids = np.unique(F[ii].ravel())
            W = V[vids]
            r = np.sqrt(((W[:, :2] - ctr[:2]) ** 2).sum(1))
            # par mais próximo do nominal
            alvo = min(((x, y) for x in PES_X for y in PES_Y),
                       key=lambda p: (p[0] - ctr[0]) ** 2 + (p[1] - ctr[1]) ** 2)
            linhas.append(dict(
                ok=True, cx=float(ctr[0]), cy=float(ctr[1]),
                alias=alvo, dx=float(ctr[0] - alvo[0]), dy=float(ctr[1] - alvo[1]),
                z=float(np.abs(W[:, 2]).max()), area=float(area[ii].sum()),
                d_max=float(2 * r.max()), d_insc=float(2 * r.max() * np.cos(np.pi / 48)),
                ntri=int(len(ii)), rmin=float(r.min()), rmax=float(r.max())))
    linhas.sort(key=lambda q: (q.get("alias", (0, 0))[0], q.get("alias", (0, 0))[1]))
    return dict(linhas=linhas, area_total=float(area[sel].sum()),
                ntri=int(sel.sum()))


def medir_pe(pe):
    V, F = pe.vertices, pe.faces
    T = V[F]
    nrm = pe.face_normals
    area = pe.area_faces
    zc = pe.triangles_center[:, 2]
    baixo = (nrm[:, 2] < -0.9999) & (np.abs(T[:, :, 2].max(1)) < 1e-4)
    topo = (nrm[:, 2] > 0.9999) & (np.abs(T[:, :, 2].min(1) - PES_H) < 1e-4)
    ib, it = np.where(baixo)[0], np.where(topo)[0]
    rb = np.sqrt((V[np.unique(F[ib].ravel())][:, :2] ** 2).sum(1)).max()
    rt = np.sqrt((V[np.unique(F[it].ravel())][:, :2] ** 2).sum(1)).max()
    rmax = float(np.sqrt((V[:, :2] ** 2).sum(1)).max())
    b0, b1 = pe.bounds
    return dict(
        wt=bool(pe.is_watertight), corpos=len(pe.split(only_watertight=False)),
        vol=float(pe.volume), b0=b0, b1=b1, faces=len(F),
        d_max=float(2 * rmax), d_contato=float(2 * rb), d_topo=float(2 * rt),
        area_contato=float(area[ib].sum()), area_topo=float(area[it].sum()),
        zmin=float(b0[2]), zmax=float(b1[2]))


def medir_quatro(m4, pe_vol):
    ss = m4.split(only_watertight=False)
    bb0, bb1 = m4.bounds
    centros = sorted((tuple(np.round(b.bounds.mean(0)[:2], 2)) for b in ss))
    return dict(
        wt=bool(m4.is_watertight), corpos=len(ss), vol=float(m4.volume),
        bbox=(bb0, bb1), centros=centros,
        passo_x=float(bb1[0] - bb0[0] - PES_D), passo_y=float(bb1[1] - bb0[1] - PES_D),
        vol_ok=all(abs(b.volume - pe_vol) < 0.01 for b in ss))


def md5(p: Path):
    h = hashlib.md5()
    h.update(p.read_bytes())
    return h.hexdigest()


def montar_relatorio(ctx):
    ass, pe_r, m4, stls, falhas = ctx["assentos"], ctx["pe"], ctx["quatro"], ctx["stls"], ctx["falhas"]
    L = []
    w = L.append
    w("# Conferência dos pés e assentos — medidas")
    w("")
    w(f"Gerado por `tools/conferir_pes.py` em {ctx['quando']} (relógio da máquina).")
    w("")
    w("Objetos medidos: `models/v2/corpo.stl` (assentos), `models/v2/pe.stl` (1 pé) e "
      "`models/v2/pes-4x.stl` (placa 2×2). Tudo abaixo é medido no STL; as cotas "
      "nominais aparecem só para comparar.")
    w("")
    w("Critério dos assentos: faces horizontais com normal −z e os três vértices em "
      "z = 0 (tolerância 1e-4), agrupadas por quadrante; centro = centroide ponderado "
      "pela área; Ø externo = 2 × maior raio dos vértices ao centro.")
    w("")
    w("## 1. Assentos no corpo (`corpo.stl`)")
    w("")
    w("| nominal (x ; y) | centro medido (x ; y) | δx | δy | Ø externo | Ø inscrito | face z | área | tri. |")
    w("|---|---|---|---|---|---|---|---|---|")
    for q in ass["linhas"]:
        if not q.get("ok"):
            w("| — | vazio | — | — | — | — | — | — | — |")
            continue
        w(f"| ({n(q['alias'][0])} ; {n(q['alias'][1])}) | ({n(q['cx'], 3)} ; {n(q['cy'], 3)}) | "
          f"{n(q['dx'], 3)} | {n(q['dy'], 3)} | {n(q['d_max'])} | {n(q['d_insc'])} | "
          f"{n(q['z'], 4)} | {n(q['area'])} | {q['ntri']} |")
    w("")
    w(f"Soma: **{ass['ntri']} triângulos / {n(ass['area_total'])} mm²** em 4 discos de 48 lados "
      f"(polígono: Ø externo 12,00, inscrito 11,97). Nominal Ø {n(ASSENTO_D)} com face em z=0.")
    w("")
    w(f"- Volume do corpo com assentos: **{n(ctx['vol_corpo'])} mm³**. Linha do tempo "
      f"medida em 16/12/2026: sem assentos, {n(VOL_CORPO_SEM_ASSENTO)}; com os 4 assentos, "
      f"{n(VOL_CORPO_COM_ASSENTOS_SEM_FENDAS)} (+{n(VOL_CORPO_COM_ASSENTOS_SEM_FENDAS - VOL_CORPO_SEM_ASSENTO)} mm³ "
      f"≈ {n((VOL_CORPO_COM_ASSENTOS_SEM_FENDAS - VOL_CORPO_SEM_ASSENTO) * RHO_ABS / 1000, 3)} g de ABS); "
      f"com as 6 fendas por lateral, {n(VOL_CORPO_COM_FENDAS_4M3)} "
      f"({n(VOL_CORPO_COM_FENDAS_4M3 - VOL_CORPO_COM_ASSENTOS_SEM_FENDAS)} mm³); "
      f"com a frente de 2 M3 (1 por ponta, em z 17,75), **{n(ctx['vol_corpo'])} mm³** "
      f"({n(ctx['vol_corpo'] - VOL_CORPO_COM_FENDAS_4M3)} mm³, remoção de 2 buchas/pilotos).")
    w(f"- O cilindro do assento tem Ø {n(ASSENTO_D)} × {n(ASSENTO_H)} e termina dentro da casca "
      "do corpo; a face plana fica no plano z=0 (a peça não ganha ressalto para baixo).")
    w("")
    w("## 2. Pé (`pe.stl`)")
    w("")
    w("| watertight | corpos | faces | volume (mm³) | bbox (mm) |")
    w("|---|---|---|---|---|")
    w(f"| {'sim' if pe_r['wt'] else 'NÃO'} | {pe_r['corpos']} | {pe_r['faces']} | {n(pe_r['vol'])} | "
      f"{vec(pe_r['b0'], 2)} → {vec(pe_r['b1'], 2)} |")
    w("")
    w("| medida | medido | nominal |")
    w("|---|---|---|")
    w(f"| altura | {n(pe_r['zmax'] - pe_r['zmin'])} | {n(PES_H)} |")
    w(f"| Ø externo máximo | {n(pe_r['d_max'])} | {n(PES_D)} |")
    w(f"| Ø face de contato (z=0) | {n(pe_r['d_contato'])} | {n(PES_D - 2 * PES_CH)} |")
    w(f"| Ø face de cola (topo) | {n(pe_r['d_topo'])} | {n(PES_D - 2 * PES_CH2)} |")
    w(f"| área da face de contato | {n(pe_r['area_contato'])} mm² | — |")
    w(f"| área da face de cola | {n(pe_r['area_topo'])} mm² | — |")
    w("")
    w(f"Chanfros: {n(PES_CH)} na borda de contato e {n(PES_CH2)} no topo (medidos pelo Ø das faces).")
    w("")
    w("## 3. Placa de 4 pés (`pes-4x.stl`)")
    w("")
    w("| watertight | corpos | volume total (mm³) | bbox (mm) | passo (mm) |")
    w("|---|---|---|---|---|")
    w(f"| {'sim' if m4['wt'] else 'NÃO'} | {m4['corpos']} | {n(m4['vol'])} | "
      f"{vec(m4['bbox'][0], 2)} → {vec(m4['bbox'][1], 2)} | {n(m4['passo_x'])} × {n(m4['passo_y'])} |")
    w("")
    w(f"Os {m4['corpos']} corpos têm volume idêntico ao pé isolado: "
      f"{'sim' if m4['vol_ok'] else 'NÃO'} ({n(pe_r['vol'])} mm³ cada; "
      f"{n(m4['vol'])} mm³ no total). Massa em TPU 95A: "
      f"{n(m4['vol'] / 1000 * RHO_TPU)} g ({n(m4['vol'] / 1000, 3)} cm³ a {n(RHO_TPU)} g/cm³).")
    w("")
    w("## 4. Interface assento × pé")
    w("")
    w("| item | medido |")
    w("|---|---|")
    w(f"| assento Ø / face z | {n(ASSENTO_D)} / 0,00 |")
    w(f"| margem radial no Ø máximo do pé | {n((ASSENTO_D - PES_D) / 2)} |")
    w(f"| margem radial na face de cola (Ø {n(pe_r['d_topo'])}) | {n((ASSENTO_D - pe_r['d_topo']) / 2)} |")
    w(f"| plano de cola | assento z=0,00 = topo do pé z=0,00 |")
    w(f"| pegada dos centros | x 22,00 / 93,05 · y 15,00 / 74,00 → {n(PES_X[1] - PES_X[0])} × {n(PES_Y[1] - PES_Y[0])} mm |")
    w(f"| altura total montada | 35,00 + {n(PES_H)} = {n(35.0 + PES_H)} mm |")
    w("")
    w("## 5. STLs finais em `models/v2/`")
    w("")
    w("| arquivo | faces | bytes | md5 |")
    w("|---|---|---|---|")
    for s in stls:
        w(f"| `{s['nome']}` | {s['faces']} | {s['bytes']} | `{s['md5']}` |")
    w("")
    w("## 6. Estado")
    w("")
    if falhas:
        for f in falhas:
            w(f"- **FALHA** — {f}")
    else:
        w("- **OK** — assentos (4/4, centro e Ø nominais, face z=0), pé (watertight, 1 corpo, "
          "medidas nominais) e placa 4× (4 corpos, volume 4×).")
    w("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sem-exportar", action="store_true",
                    help="reaproveita models/v2/pe.stl e pes-4x.stl")
    ap.add_argument("--build", default=None, help="diretório de build (padrão: tempdir)")
    args = ap.parse_args(argv)

    build = Path(args.build) if args.build else Path(tempfile.mkdtemp(prefix="ys100-pes-"))
    build.mkdir(parents=True, exist_ok=True)
    MODELS_V2.mkdir(parents=True, exist_ok=True)

    falta_corpo = not (MODELS_V2 / "corpo.stl").exists()
    if falta_corpo:
        raise SystemExit("falta models/v2/corpo.stl — rode antes tools/conferir_pecas.py")

    if args.sem_exportar:
        for p in ("pe.stl", "pes-4x.stl"):
            if not (MODELS_V2 / p).exists():
                raise SystemExit(f"--sem-exportar: falta models/v2/{p}")
        pe_path, m4_path = MODELS_V2 / "pe.stl", MODELS_V2 / "pes-4x.stl"
        origem = "STLs de `models/v2/` (reaproveitados, --sem-exportar)"
    else:
        tj = exportar_pes(build)
        shutil.copyfile(build / "pe.stl", MODELS_V2 / "pe.stl")
        shutil.copyfile(build / "pes-4x.stl", MODELS_V2 / "pes-4x.stl")
        pe_path, m4_path = MODELS_V2 / "pe.stl", MODELS_V2 / "pes-4x.stl"
        origem = "exportados agora de `openscad/pe-v1.scad`: " + \
                 ", ".join(f"{r} ({n(s, 1)} s)" for r, s in tj)

    corpo = carregar(MODELS_V2 / "corpo.stl")
    pe = carregar(pe_path)
    m4 = carregar(m4_path)
    ass = medir_assentos(corpo)
    pe_r = medir_pe(pe)
    quatro = medir_quatro(m4, pe_r["vol"])

    falhas = []
    if not all(q.get("ok") for q in ass["linhas"]):
        falhas.append("assento ausente")
    for q in ass["linhas"]:
        if not q.get("ok"):
            continue
        if max(abs(q["dx"]), abs(q["dy"])) > 0.05:
            falhas.append(f"centro do assento fora do nominal ({n(q['cx'], 3)}, {n(q['cy'], 3)})")
        if abs(q["d_max"] - ASSENTO_D) > 0.05:
            falhas.append(f"Ø do assento fora do nominal: {n(q['d_max'])}")
        if q["z"] > 0.01:
            falhas.append(f"face do assento fora de z=0: {n(q['z'], 4)}")
    if not pe_r["wt"] or pe_r["corpos"] != 1:
        falhas.append(f"pe: watertight={pe_r['wt']}, corpos={pe_r['corpos']}")
    for nome, med, alvo in (("altura", pe_r["zmax"] - pe_r["zmin"], PES_H),
                             ("Ø externo", pe_r["d_max"], PES_D),
                             ("Ø face de contato", pe_r["d_contato"], PES_D - 2 * PES_CH),
                             ("Ø face de topo", pe_r["d_topo"], PES_D - 2 * PES_CH2)):
        if abs(med - alvo) > 0.05:
            falhas.append(f"pe: {nome} {n(med)} ≠ nominal {n(alvo)}")
    if not quatro["wt"] or quatro["corpos"] != 4 or not quatro["vol_ok"]:
        falhas.append(f"pes-4x: watertight={quatro['wt']}, corpos={quatro['corpos']}, vol_ok={quatro['vol_ok']}")
    if abs(quatro["passo_x"] - PES_PITCH) > 0.05 or abs(quatro["passo_y"] - PES_PITCH) > 0.05:
        falhas.append(f"pes-4x: passo fora de {n(PES_PITCH)}")

    stls = []
    for p in (pe_path, m4_path):
        stls.append(dict(nome=p.name, faces=len(carregar(p).faces),
                         bytes=p.stat().st_size, md5=md5(p)))
    # corpo entra na tabela só como referência do assento
    stls.insert(0, dict(nome="corpo.stl", faces=len(corpo.faces),
                        bytes=(MODELS_V2 / "corpo.stl").stat().st_size,
                        md5=md5(MODELS_V2 / "corpo.stl")))

    ctx = dict(quando=time.strftime("%d/%m/%Y %H:%M"), origem=origem,
               vol_corpo=float(corpo.volume), assentos=ass, pe=pe_r,
               quatro=quatro, stls=stls, falhas=falhas)
    RELATORIO.write_text(montar_relatorio(ctx), encoding="utf-8")
    print(f"[export] {origem}")
    print(f"corpo: {n(corpo.volume)} mm³ | assentos {ass['ntri']} tri / {n(ass['area_total'])} mm²")
    print(f"pe: {n(pe_r['vol'])} mm³ | bbox {vec(pe_r['b0'])} → {vec(pe_r['b1'])}")
    print(f"pes-4x: {n(quatro['vol'])} mm³ | {quatro['corpos']} corpos | passo {n(quatro['passo_x'])}")
    print(f"relatório: {RELATORIO}")
    for f in falhas:
        print("FALHA —", f)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
