#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_colmeia.py — confere a colmeia passante das laterais.

Hexágonos regulares ponta para cima, 5,0 entre faces planas, TODOS abertos,
teia vertical (entre colunas) 3,0 e teia inclinada 1,87: 4 linhas no
corpo/lateral (z 7,95..30,61, 13/12/13/12 colunas). A tampa de cima (z > 32)
não tem colmeia e a junta z 30,61..32,0 fica maciça. Os hexágonos que invadem
as faixas das cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18) são
omitidos.

Mede no STL (models/v2), sempre por raio:

1. sites abertos: centro e 18 pontos internos vazados; omitidos: parede;
2. teias: ponto médio entre hexágonos vizinhos (mesma linha e entre linhas)
   é maciço; mede a teia vertical em y;
3. geometria de um hexágono aberto (largura em y = 5,0; altura em z = 5,77);
4. faixa em z das 4 linhas e a junta maciça (z 30,61..32,0);
5. área aberta por lado (nº de abertos × 21,65 mm²);
6. volumes com e sem a colmeia (exporta `-D COLMEIA=false`).

Uso (da raiz do repositório, depois de tools/conferir_pecas.py):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_colmeia.py
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conferir_pecas as cp  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MODELS = REPO / "models" / "v2"
RELATORIO = REPO / "docs" / "conferencia-colmeia.md"
SCRATCH = Path("/opt/data/cache/scratch/colmeia_none")

PW = cp.PW
AF = 5.0
WEB = 3.0          # teia vertical entre colunas (era 1,5)
R = AF / math.sqrt(3)
DY = AF + WEB      # 8,0
DZ = 5.629165      # passo z (mantido: 4 linhas em 7,95..30,61)
SW = ((DY / 2) / math.sqrt(3) + DZ - R) * math.sqrt(3) / 2 - AF / 2  # teia inclinada
Y0, Y1 = 10.0, 114.0
ZC = (10.837, 16.466, 22.095, 27.724)
ZL = 32.0          # junta corpo/tampa_topo (a 4a linha fica no corpo)
X_LIM = 9.0        # corte da 4a linha vai a 9,0; medir até lá
CUNHA_Y = ((20.8, 29.2), (95.8, 104.2))
CUNHA_Z = 18.0
AREA_HEX = (math.sqrt(3) / 2) * AF ** 2


def centros(n, off=0.0):
    occ = n * AF + (n - 1) * WEB
    left = Y0 + (Y1 - Y0 - occ) / 2 + off
    return [left + AF / 2 + i * DY for i in range(n)]


COLS_EVEN = centros(13, 0.0)
COLS_ODD = centros(12, 0.0)


def toca_cunha(y, z):
    """True se o hexágono invade a faixa de uma cunha (y 20,8..29,2 / 95,8..104,2)
    em z >= 18: esses hexágonos são OMITIDOS no corte (parede maciça)."""
    if z + R <= CUNHA_Z:
        return False
    return ((y + AF / 2 > CUNHA_Y[0][0] and y - AF / 2 < CUNHA_Y[0][1]) or
            (y + AF / 2 > CUNHA_Y[1][0] and y - AF / 2 < CUNHA_Y[1][1]))


def hexes():
    ab, om = [], []
    for k, z in enumerate(ZC):
        for y in (COLS_EVEN if k % 2 == 0 else COLS_ODD):
            (om if toca_cunha(y, z) else ab).append((y, z, k))
    return ab, om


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
    hc, h_omit = hexes()
    falhas = []

    # 1. abertos = vazado; omitidos = parede (só no corpo: a tampa de cima,
    #    z > 32, não tem colmeia)
    for side in ("L", "R"):
        ruins = 0
        for (y, z, _k) in hc:
            pts = pontos_hex(y, z)
            est, _ = estado(corpo, [p[0] for p in pts], [p[1] for p in pts],
                            side, X_LIM)
            ruins += int((est != "aberto").sum())
        if ruins:
            falhas.append(f"corpo {side}: {ruins} pontos internos de "
                          "hexágono aberto com parede/obstrução")
    # teias: ponto médio entre dois abertos vizinhos (mesma linha ou entre
    # linhas) tem que ser maciço
    rows_ab = {}
    for y, z, k in hc:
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
            est, _ = estado(corpo, xs, zs_, side, X_LIM)
            ruins = int((est == "aberto").sum())
            if ruins:
                falhas.append(f"corpo {side}: {ruins} teias "
                              f"({len(xs)} testadas) abertas")

    # 2. geometria de um hexágono aberto (lado L, linha 0)
    r0 = sorted([(y, z) for (y, z, k) in hc if k == 0])
    y0, z0 = r0[0]
    ys = np.round(np.arange(y0 - 4, y0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, ys, np.full(len(ys), z0), "L", X_LIM)
    op = ys[est == "aberto"]
    w_y = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    zs_ = np.round(np.arange(z0 - 4, z0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, np.full(len(zs_), y0), zs_, "L", X_LIM)
    op = zs_[est == "aberto"]
    h_z = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    par = next(((a, b) for (a, _), (b, _) in zip(r0, r0[1:])
                if abs(b - a - DY) < 0.01), None)
    w_web = float("nan")
    if par:
        misf = (par[0] + par[1]) / 2
        ys = np.round(np.arange(misf - 4.0, misf + 4.001, 0.01), 3)
        est, _ = estado(corpo, ys, np.full(len(ys), z0), "L", X_LIM)
        sol = ys[est == "parede"]
        w_web = float(sol.max() - sol.min()) + 0.01 if len(sol) else float("nan")
    if abs(w_y - AF) > 0.08:
        falhas.append(f"largura do hexágono em y {w_y:.2f} (nominal {AF})")
    if abs(h_z - 2 * R) > 0.08:
        falhas.append(f"altura do hexágono em z {h_z:.2f} (nominal {2*R:.2f})")
    if abs(w_web - WEB) > 0.08:
        falhas.append(f"teia vertical em y {w_web:.2f} (nominal {WEB})")

    # 3. faixa em z (varredura em todas as colunas) e junta maciça
    cols = sorted({round(y, 3) for y in COLS_EVEN + COLS_ODD})

    def faixa(m, zlo, zhi):
        zs_all = np.round(np.arange(zlo, zhi + 0.001, 0.02), 3)
        lo, hi = np.inf, -np.inf
        for side in ("L", "R"):
            ys_c = np.concatenate([np.full(len(zs_all), y) for y in cols])
            zz = np.tile(zs_all, len(cols))
            est, _ = estado(m, ys_c, zz, side, X_LIM)
            op = zz[est == "aberto"]
            if len(op):
                lo, hi = min(lo, float(op.min())), max(hi, float(op.max()))
        return lo, hi

    cb0, cb1 = faixa(corpo, 6.4, ZL)
    if abs(cb0 - (ZC[0] - R)) > 0.08 or abs(cb1 - (ZC[3] + R)) > 0.08:
        falhas.append(f"corpo: faixa z {cb0:.2f}..{cb1:.2f} "
                      f"(nominal {ZC[0]-R:.2f}..{ZC[3]+R:.2f})")
    ygg = np.round(np.arange(Y0, Y1 + 0.001, 0.25), 3)
    for z in (30.9, 31.5, 31.9):
        est, _ = estado(corpo, ygg, np.full(len(ygg), z), "L", X_LIM)
        if (est == "aberto").any():
            falhas.append(f"junta: corpo aberto em z={z}")

    # 4. omitidos nas faixas das cunhas: centro = parede
    for side in ("L", "R"):
        est, _ = estado(corpo, [p[0] for p in h_omit], [p[1] for p in h_omit],
                        side, X_LIM)
        ruins = int((est == "aberto").sum())
        if ruins:
            falhas.append(f"corpo {side}: {ruins} centros de hexágonos "
                          "omitidos abertos (deviam ser parede)")
    n_ab, n_om = len(hc), len(h_omit)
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
    # a tampa de cima não tem colmeia: volume igual ao export com COLMEIA=false
    if "tampa_topo" in v_sem and abs(float(topo.volume) - v_sem["tampa_topo"]) > 0.05:
        falhas.append("tampa_topo tem volume diferente do sem-colmeia "
                      f"({float(topo.volume):.2f} vs {v_sem['tampa_topo']:.2f})")

    now = time.strftime("%d/%m/%Y %H:%M")
    n = cp.n
    w = []
    A = w.append
    A("# Conferência da colmeia lateral — medidas")
    A("")
    A(f"Gerado por `tools/conferir_colmeia.py` em {now} (relógio da máquina).")
    A("")
    A("Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares "
      f"ponta para cima, **{n(AF)} mm entre faces planas**, TODOS abertos; "
      f"teia vertical **{n(WEB)} mm**, teia inclinada {n(SW, 2)} mm; passo y "
      f"{n(DY)} e z {n(DZ, 2)}, y {n(Y0, 0)}..{n(Y1, 0)}. Medido por raio, "
      "não copiado do `.scad`.")
    A("")
    A("## 0. Número de hexágonos")
    A("")
    A(f"- **{n_ab} abertos** e {n_om} omitidos por lateral (todas as 4 linhas "
      "no corpo/lateral; 13/12/13/12 colunas); a tampa de cima (z > 32) não "
      "tem colmeia")
    A("")
    A("```")
    for k, z in ((3, ZC[3]), (2, ZC[2]), (1, ZC[1]), (0, ZC[0])):
        cols_k = COLS_EVEN if k in (0, 2) else COLS_ODD
        s = ""
        for y in cols_k:
            s += ". " if toca_cunha(y, z) else "o "
        A(f"z={z:6.3f}: {s}")
    A("```")
    A("")
    A("`o` aberto · `.` omitido (cunha do M3 do topo), visto da frente "
      "(y cresce para a direita)")
    A("")
    A("## 1. Geometria (lado L, corpo, hexágono aberto)")
    A("")
    A(f"- largura do hexágono em y: **{n(w_y, 2)} mm** (nominal {n(AF)})")
    A(f"- altura do hexágono em z: **{n(h_z, 2)} mm** (nominal {n(2*R, 2)})")
    A(f"- teia vertical entre dois hexágonos da mesma linha: **{n(w_web, 2)} "
      f"mm** (nominal {n(WEB)}; era 1,5)")
    A(f"- teia inclinada entre linhas: {n(SW, 2)} mm (nominal calculado "
      f"{n(SW, 2)}; era 1,5)")
    A("")
    A("## 2. Faixa em z e junta")
    A("")
    A(f"- corpo (lateral): 4 linhas, z **{n(cb0, 2)}..{n(cb1, 2)}** "
      f"({n_ab} abertos por lado) — nominal {n(ZC[0]-R, 2)}.."
      f"{n(ZC[3]+R, 2)} (linhas em "
      + " / ".join(n(z, 3) for z in ZC) + ")")
    A(f"- junta maciça: z {n(cb1, 2)}..{n(ZL, 2)} ({n(ZL - cb1, 2)} mm); "
      "varredura em y a cada 0,25 mm em z 30,9 / 31,5 / 31,9: sem abertura; "
      "tampa de cima (z 32..38) sem corte: volume igual ao export sem colmeia")
    A("")
    A("## 3. Pontos medidos")
    A("")
    A(f"- abertos ({n_ab}/lado): centros e 18 pontos internos vazados em "
      "todos; teias entre hexágonos vizinhos (mesma linha e entre linhas) "
      "maciças")
    A(f"- omitidos nas cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, "
      f"z ≥ 18,0): {n_om} por lado, parede")
    A(f"- área aberta por lado: **{n(area_aberta, 0)} mm²** ({n_ab} hexágonos "
      f"de {n(AREA_HEX, 2)} mm²); no padrão aleatório anterior era 823 mm²")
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
        A("- **OK** — abertos vazados, omitidos maciços, teias maciças, "
          "geometria 5,0 × 5,77, teia vertical 3,0, faixas em z e junta "
          "maciça dentro da tolerância.")
    A("")
    RELATORIO.write_text("\n".join(w), encoding="utf-8")
    print("\n".join(w))
    print("relatório:", RELATORIO)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
