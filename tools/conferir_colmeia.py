#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_colmeia.py — confere a colmeia passante das laterais.

Hexágonos regulares ponta para cima, 5,0 entre faces planas, teia 1,5:
3 linhas no corpo (z 7,95..24,98) e 1 linha na tampa de cima (z 27,20..32,97),
com a junta z 24,98..27,20 maciça. O padrão aberto/fechado é o sorteio de
`openscad/colmeia_padrao.scad` (gerado por tools/gerar_padrao_colmeia.py):
hexágono fechado = parede maciça, sem corte. Os hexágonos que invadem as faixas
das cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18) são omitidos.

Mede no STL (models/v2), sempre por raio:

1. sites ABERTOS: centro e 18 pontos internos vazados; FECHADOS e omitidos:
   os mesmos pontos são parede;
2. teias: ponto médio entre hexágonos vizinhos abertos é maciço; mede uma
   teia em y (nominal 1,5);
3. geometria de um hexágono aberto (largura em y = 5,0; altura em z = 5,77);
4. faixa em z do corpo e da tampa de cima e a junta maciça em volta de z=26;
5. área aberta por lado (nº de abertos × 21,65 mm²);
6. volumes com e sem a colmeia (exporta `-D COLMEIA=false`).

Uso (da raiz do repositório, depois de tools/conferir_pecas.py):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_colmeia.py
"""
from __future__ import annotations

import math
import re
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conferir_pecas as cp  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MODELS = REPO / "models" / "v2"
RELATORIO = REPO / "docs" / "conferencia-colmeia.md"
PADRAO = REPO / "openscad" / "colmeia_padrao.scad"
SCRATCH = Path("/opt/data/cache/scratch/colmeia_none")

PW = cp.PW
AF = 5.0
WEB = 1.5
R = AF / math.sqrt(3)
DY = AF + WEB
DZ = DY * math.sqrt(3) / 2
Y0, Y1 = 10.0, 114.0
ZC = (10.837, 16.466, 22.095)
ZT = 30.087
X_CORPO = 5.0      # parede/face interna reta do corpo: corte vai a 5,2
X_TOPO = 8.0       # parede do domo na tampa de cima: corte vai a 9,0
CUNHA_Y = ((20.8, 29.2), (95.8, 104.2))
CUNHA_Z = 18.0
AREA_HEX = (math.sqrt(3) / 2) * AF ** 2


def centros(n, off=0.0):
    occ = n * AF + (n - 1) * WEB
    left = Y0 + (Y1 - Y0 - occ) / 2 + off
    return [left + AF / 2 + i * DY for i in range(n)]


COLS_EVEN = centros(16, 0.0)
COLS_ODD = centros(15, DY / 2)


def toca_cunha(y, z):
    """True se o hexágono invade a faixa de uma cunha (y 20,8..29,2 / 95,8..104,2)
    em z >= 18: esses hexágonos sao OMITIDOS no corte (parede macica)."""
    if z + R <= CUNHA_Z:
        return False
    return ((y + AF / 2 > CUNHA_Y[0][0] and y - AF / 2 < CUNHA_Y[0][1]) or
            (y + AF / 2 > CUNHA_Y[1][0] and y - AF / 2 < CUNHA_Y[1][1]))


def ler_padrao():
    txt = PADRAO.read_text(encoding="utf-8")
    m = re.search(r"COLMEIA_FECHADOS\s*=\s*\[(.*?)\];", txt, re.S)
    if not m:
        raise SystemExit(f"COLMEIA_FECHADOS não encontrado em {PADRAO}")
    fech = [(float(a), float(b)) for a, b in
            re.findall(r"\[\s*([\d.]+)\s*,\s*([\d.]+)\s*\]", m.group(1))]
    seed = re.search(r"semente\s+(\d+)", txt)
    return fech, (int(seed.group(1)) if seed else None)


def _fechado(y, z, fech):
    return any(abs(y - fy) < 0.01 and abs(z - fz) < 0.01 for fy, fz in fech)


def sites(tolcunha=True):
    """Todos os sites cortáveis (excluindo os omitidos nas cunhas) por linha."""
    out = []
    for k, z in enumerate(ZC):
        for y in (COLS_EVEN if k % 2 == 0 else COLS_ODD):
            if not toca_cunha(y, z):
                out.append((y, z, k))
    out += [(y, ZT, 3) for y in COLS_EVEN]
    return out


def hexes(fech):
    ab, fe, om = [], [], []
    for k, z in enumerate(ZC):
        for y in (COLS_EVEN if k % 2 == 0 else COLS_ODD):
            if toca_cunha(y, z):
                om.append((y, z, k))
            elif _fechado(y, z, fech):
                fe.append((y, z, k))
            else:
                ab.append((y, z, k))
    for y in COLS_EVEN:
        if _fechado(y, ZT, fech):
            fe.append((y, ZT, 3))
        else:
            ab.append((y, ZT, 3))
    return ab, fe, om


def _orig_dire(ys, zs, side):
    n = len(ys)
    if side == "L":
        return (np.column_stack([np.full(n, -1.0), ys, zs]),
                np.tile([1.0, 0.0, 0.0], (n, 1)))
    return (np.column_stack([np.full(n, PW + 1.0), ys, zs]),
            np.tile([-1.0, 0.0, 0.0], (n, 1)))


def estado(m, ys, zs, side, xlim):
    """'aberto' (sem material até xlim), 'cego' (sólido em x≈3,4) ou 'parede'."""
    orig, dire = _orig_dire(np.asarray(ys, float), np.asarray(zs, float), side)
    loc, ir, _ = m.ray.intersects_location(orig, dire, multiple_hits=True)
    n = len(ys)
    xmin = np.full(n, np.inf)
    if len(loc):
        x = loc[:, 0] if side == "L" else PW - loc[:, 0]
        ok = (x >= -1e-6) & (x <= xlim)
        np.minimum.at(xmin, ir[ok], x[ok])
    out = np.where(~np.isfinite(xmin), "aberto",
                   np.where(xmin >= 3.2, "cego", "parede"))
    return out, xmin


def pontos_hex(yc, zc):
    """Centro + 6 pontos a 0,8 R + 12 a 0,8 AF/2 em ângulos."""
    pts = [(yc, zc)]
    for k in range(6):
        a = math.radians(60 * k)
        pts.append((yc + 0.8 * (AF / 2) * math.cos(a),
                    zc + 0.8 * (AF / 2) * math.sin(a)))
    for k in range(12):
        a = math.radians(30 * k)
        pts.append((yc + 0.8 * (AF / 2) * math.cos(a),
                    zc + 0.8 * R * math.sin(a)))
    return pts


def main():
    corpo = cp.carregar(MODELS / "corpo.stl")
    topo = cp.carregar(MODELS / "tampa_topo.stl")
    fech, seed = ler_padrao()
    hc, hfe, h_omit = hexes(fech)
    falhas = []

    # 1. abertos = vazado; fechados e omitidos = parede
    for nome, m, hs, hf, xlim in (
            ("corpo", corpo, [h for h in hc if h[2] < 3],
             [h for h in hfe if h[2] < 3], X_CORPO),
            ("tampa_topo", topo, [h for h in hc if h[2] == 3],
             [h for h in hfe if h[2] == 3], X_TOPO)):
        for side in ("L", "R"):
            ruins = 0
            for (y, z, _k) in hs:
                pts = pontos_hex(y, z)
                est, _ = estado(m, [p[0] for p in pts], [p[1] for p in pts],
                                side, xlim)
                ruins += int((est == "parede").sum())
            if ruins:
                falhas.append(f"{nome} {side}: {ruins} pontos internos de "
                              "hexágono aberto com parede")
            ruins = 0
            for (y, z, _k) in hf:
                pts = pontos_hex(y, z)
                est, _ = estado(m, [p[0] for p in pts], [p[1] for p in pts],
                                side, xlim)
                ruins += int((est == "aberto").sum())
            if ruins:
                falhas.append(f"{nome} {side}: {ruins} pontos de hexágono "
                              "fechado abertos (sem parede)")
        # teias: ponto médio entre dois abertos vizinhos (mesma linha ou entre
        # linhas) tem que ser maciço
        rows_ab = {}
        for y, z, k in hs:
            rows_ab.setdefault(k, []).append((y, z))
        for side in ("L", "R"):
            xs, zs_ = [], []
            for k, pts in rows_ab.items():
                pts = sorted(pts)
                for (y1, z1), (y2, z2) in zip(pts, pts[1:]):
                    if abs(y2 - y1 - DY) < 0.01:
                        xs.append((y1 + y2) / 2)
                        zs_.append(z1)
            ks = sorted(rows_ab)
            for ka, kb in zip(ks, ks[1:]):
                for (ya, za) in rows_ab[ka]:
                    for (yb, zb) in rows_ab[kb]:
                        if abs(abs(yb - ya) - DY / 2) < 0.01 and \
                                abs(zb - za - DZ) < 0.01:
                            xs.append((ya + yb) / 2)
                            zs_.append((za + zb) / 2)
            if xs:
                est, _ = estado(m, xs, zs_, side, xlim)
                ruins = int((est == "aberto").sum())
                if ruins:
                    falhas.append(f"{nome} {side}: {ruins} teias "
                                  f"({len(xs)} testadas) abertas")

    # 2. geometria de um hexágono aberto (lado L, corpo, linha 0)
    r0 = sorted([(y, z) for (y, z, k) in hc if k == 0])
    y0, z0 = r0[0]
    ys = np.round(np.arange(y0 - 4, y0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, ys, np.full(len(ys), z0), "L", X_CORPO)
    op = ys[est == "aberto"]
    w_y = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    zs_ = np.round(np.arange(z0 - 4, z0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, np.full(len(zs_), y0), zs_, "L", X_CORPO)
    op = zs_[est == "aberto"]
    h_z = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    par = next(((a, b) for (a, _), (b, _) in zip(r0, r0[1:])
                if abs(b - a - DY) < 0.01), None)
    w_web = float("nan")
    if par:
        misf = (par[0] + par[1]) / 2
        ys = np.round(np.arange(misf - 2.0, misf + 2.001, 0.01), 3)
        est, _ = estado(corpo, ys, np.full(len(ys), z0), "L", X_CORPO)
        sol = ys[est == "parede"]
        w_web = float(sol.max() - sol.min()) + 0.01 if len(sol) else float("nan")
    if abs(w_y - AF) > 0.08:
        falhas.append(f"largura do hexágono em y {w_y:.2f} (nominal {AF})")
    if abs(h_z - 2 * R) > 0.08:
        falhas.append(f"altura do hexágono em z {h_z:.2f} (nominal {2*R:.2f})")
    if abs(w_web - WEB) > 0.08:
        falhas.append(f"teia em y {w_web:.2f} (nominal {WEB})")

    # 3. faixa em z (varredura em todas as colunas) e junta maciça
    cols = sorted({round(y, 3) for y in COLS_EVEN + COLS_ODD})

    def faixa(m, zlo, zhi, xlim):
        zs_all = np.round(np.arange(zlo, zhi + 0.001, 0.02), 3)
        lo, hi = np.inf, -np.inf
        for side in ("L", "R"):
            ys_c = np.concatenate([np.full(len(zs_all), y) for y in cols])
            zz = np.tile(zs_all, len(cols))
            est, _ = estado(m, ys_c, zz, side, xlim)
            op = zz[est == "aberto"]
            if len(op):
                lo, hi = min(lo, float(op.min())), max(hi, float(op.max()))
        return lo, hi

    cb0, cb1 = faixa(corpo, 6.4, 26.0, X_CORPO)
    ct0, ct1 = faixa(topo, 26.0, 34.0, X_TOPO)
    if abs(cb0 - (ZC[0] - R)) > 0.08 or abs(cb1 - (ZC[2] + R)) > 0.08:
        falhas.append(f"corpo: faixa z {cb0:.2f}..{cb1:.2f} "
                      f"(nominal {ZC[0]-R:.2f}..{ZC[2]+R:.2f})")
    if abs(ct0 - (ZT - R)) > 0.08 or abs(ct1 - (ZT + R)) > 0.08:
        falhas.append(f"tampa_topo: faixa z {ct0:.2f}..{ct1:.2f} "
                      f"(nominal {ZT-R:.2f}..{ZT+R:.2f})")
    ygg = np.round(np.arange(Y0, Y1 + 0.001, 0.25), 3)
    for z in (25.2, 25.9):
        est, _ = estado(corpo, ygg, np.full(len(ygg), z), "L", X_CORPO)
        if (est == "aberto").any():
            falhas.append(f"junta: corpo aberto em z={z}")
    for z in (26.1, 26.5, 27.0, 27.1):
        est, _ = estado(topo, ygg, np.full(len(ygg), z), "L", X_TOPO)
        if (est == "aberto").any():
            falhas.append(f"junta: tampa de cima aberta em z={z}")

    # 4. omitidos nas faixas das cunhas: centro = parede
    for side in ("L", "R"):
        est, _ = estado(corpo, [p[0] for p in h_omit], [p[1] for p in h_omit],
                        side, X_CORPO)
        ruins = int((est == "aberto").sum())
        if ruins:
            falhas.append(f"corpo {side}: {ruins} centros de hexágonos "
                          "omitidos abertos (deviam ser parede)")
    n_ab, n_fe, n_om = len(hc), len(hfe), len(h_omit)
    area_aberta = n_ab * AREA_HEX

    # 5. volumes (com e sem colmeia)
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        cp._rodar_openscad([
            ("corpo_none", cp.SCAD / "case-v2.scad",
             ["-D", '_parte="corpo"', "-D", "COLMEIA=false"],
             SCRATCH / "corpo.stl"),
            ("topo_none", cp.SCAD / "case-v2.scad",
             ["-D", '_parte="tampa_topo"', "-D", "COLMEIA=false"],
             SCRATCH / "tampa_topo.stl"),
        ])
        v_sem = {"corpo": float(cp.carregar(SCRATCH / "corpo.stl").volume),
                 "tampa_topo": float(cp.carregar(SCRATCH / "tampa_topo.stl").volume)}
    except SystemExit as e:
        print("AVISO:", e)
        v_sem = {}
    vols = {"corpo": float(corpo.volume), "tampa_topo": float(topo.volume),
            "traseira": float(cp.carregar(MODELS / "traseira.stl").volume),
            "tampa": float(cp.carregar(MODELS / "tampa.stl").volume)}

    now = time.strftime("%d/%m/%Y %H:%M")
    n = cp.n
    w = []
    A = w.append
    A("# Conferência da colmeia lateral — medidas")
    A("")
    A(f"Gerado por `tools/conferir_colmeia.py` em {now} (relógio da máquina).")
    A("")
    A("Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares "
      f"ponta para cima, **{n(AF)} mm entre faces planas**, teia "
      f"**{n(WEB)} mm**, passo y {n(DY)} e z {n(DZ, 2)}, y {n(Y0, 0)}.."
      f"{n(Y1, 0)}. Padrão aberto/fechado sorteado em "
      f"`openscad/colmeia_padrao.scad` (semente {seed}). Medido por raio, não "
      "copiado do `.scad`.")
    A("")
    A("## 0. Padrão aberto × fechado")
    A("")
    n_ab_c = len([h for h in hc if h[2] < 3])
    n_ab_t = len([h for h in hc if h[2] == 3])
    n_fe_c = len([h for h in hfe if h[2] < 3])
    n_fe_t = len([h for h in hfe if h[2] == 3])
    A(f"- **{n_fe} fechados** e **{n_ab} abertos** por lateral "
      f"(corpo: {n_ab_c} abertos + {n_fe_c} fechados; tampa de cima: "
      f"{n_ab_t} abertos + {n_fe_t} fechados); {n_om} omitidos nas faixas "
      "das cunhas (sempre maciços)")
    A(f"- fração fechada: {100 * n_fe / (n_fe + n_ab):.0f}% dos "
      f"{n_fe + n_ab} hexágonos cortáveis (sorteio com semente {seed})")
    A("")
    A("```")
    for k, z in ((3, ZT), (2, ZC[2]), (1, ZC[1]), (0, ZC[0])):
        cols_k = COLS_EVEN if k in (0, 2, 3) else COLS_ODD
        s = ""
        for y in cols_k:
            if k < 3 and toca_cunha(y, z):
                s += ". "
            elif _fechado(y, z, fech):
                s += "X "
            else:
                s += "o "
        A(f"z={z:6.3f}: {s}")
    A("```")
    A("")
    A("`o` aberto · `X` fechado · `.` omitido (cunha do M3 do topo), "
      "visto da frente (y cresce para a direita)")
    A("")
    A("## 1. Geometria (lado L, corpo, hexágono aberto)")
    A("")
    A(f"- largura do hexágono em y: **{n(w_y, 2)} mm** (nominal {n(AF)})")
    A(f"- altura do hexágono em z: **{n(h_z, 2)} mm** (nominal {n(2*R, 2)})")
    A(f"- teia entre dois hexágonos abertos da mesma linha: **{n(w_web, 2)} "
      f"mm** (nominal {n(WEB)})")
    A("")
    A("## 2. Faixa em z e junta")
    A("")
    A(f"- corpo: 3 linhas, z **{n(cb0, 2)}..{n(cb1, 2)}** "
      f"({n_ab_c} abertos por lado) — nominal {n(ZC[0]-R, 2)}..{n(ZC[2]+R, 2)}")
    A(f"- tampa de cima: 1 linha, z **{n(ct0, 2)}..{n(ct1, 2)}** "
      f"({n_ab_t} abertos por lado) — nominal {n(ZT-R, 2)}..{n(ZT+R, 2)}")
    A(f"- junta maciça entre as duas peças: z {n(cb1, 2)}..{n(ct0, 2)} "
      f"({n(ct0 - cb1, 2)} mm, em volta de z=26); varredura em y a cada "
      "0,25 mm em z 25,2 / 25,9 (corpo) e 26,1 / 26,5 / 27,0 / 27,1 (tampa): "
      "sem abertura")
    A("")
    A("## 3. Pontos medidos")
    A("")
    A(f"- abertos ({n_ab}/lado): centros e 18 pontos internos vazados em "
      "todos; teias entre abertos vizinhos (mesma linha e entre linhas) "
      "maciças")
    A(f"- fechados ({n_fe}/lado): todos os pontos de cada hexágono fechado "
      "medidos como parede (lados L e R)")
    A(f"- omitidos nas cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, "
      f"z ≥ 18,0): {n_om} por lado, parede")
    A(f"- área aberta por lado: **{n(area_aberta, 0)} mm²** ({n_ab} hexágonos "
      f"de {n(AREA_HEX, 2)} mm²); nas 6 fendas anteriores era 1 152 mm²")
    A("")
    A("## 4. Volumes")
    A("")
    A("| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |")
    A("|---|---|---|---|")
    for p in ("corpo", "tampa_topo"):
        if p in v_sem:
            A(f"| {p} | {n(vols[p])} | {n(v_sem[p])} | "
              f"{n(vols[p] - v_sem[p])} |")
        else:
            A(f"| {p} | {n(vols[p])} | — | — |")
    A(f"| traseira | {n(vols['traseira'])} | — | — |")
    A(f"| tampa | {n(vols['tampa'])} | — | — |")
    A("")
    A("## 5. Estado")
    A("")
    if falhas:
        for f in falhas:
            A(f"- **FALHA** — {f}")
    else:
        A("- **OK** — abertos vazados, fechados e omitidos maciços, teias "
          "maciças, geometria 5,0 × 5,77, teia 1,5, faixas em z e junta "
          "maciça dentro da tolerância.")
    A("")
    RELATORIO.write_text("\n".join(w), encoding="utf-8")
    print("\n".join(w))
    print("relatório:", RELATORIO)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
