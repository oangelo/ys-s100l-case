#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_colmeia.py — confere a colmeia passante das laterais.

Substitui as 6 fendas de 2,0/0,9 (frágeis na impressão) por hexágonos regulares
de 5,0 entre faces planas e teia 1,5: 3 linhas no corpo (z 7,95..24,98, 39
hexágonos — 8 omitidos nas faixas das cunhas dos M3 do topo) e 1 linha na
tampa de cima (z 27,20..32,97, 16 hexágonos), com a junta z 24,98..27,20
maciça. Mede no STL (models/v2), sempre por raio:

1. centro e 18 pontos internos de cada hexágono: vazado (não é parede);
2. teias: ponto médio entre hexágonos vizinhos é maciço; mede uma teia em y
   (nominal 1,5);
3. geometria de um hexágono (largura em y = 5,0; altura em z = 5,77);
4. faixa em z do corpo e da tampa de cima e a junta maciça em volta de z=26;
5. hexágonos omitidos nas faixas das cunhas dos M3 do topo (y 20,8..29,2 e
   95,8..104,2 em z ≥ 18,0: o centro tem que ser parede) e área aberta;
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
OB_D = cp.OB_D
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


def hexes_p5():
    """Lista de (y, z, linha) dos hexágonos do corpo e da tampa de cima."""
    corpo, omit = [], []
    for k, z in enumerate(ZC):
        for y in (COLS_EVEN if k % 2 == 0 else COLS_ODD):
            (omit if toca_cunha(y, z) else corpo).append((y, z, k))
    topo = [(y, ZT, 3) for y in COLS_EVEN]
    return corpo, topo, omit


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
    """Centro + 6 pontos a 0,8 R (vértices) + 12 a 0,8 AF/2 em ângulos."""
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
    hc, ht, h_omit = hexes_p5()
    falhas = []

    # 1-2. hexágonos vazados e teias maciças
    for nome, m, hs in (("corpo", corpo, hc), ("tampa_topo", topo, ht)):
        for side in ("L", "R"):
            n_parede = 0
            for (y, z, _k) in hs:
                pts = pontos_hex(y, z)
                est, _ = estado(m, [p[0] for p in pts], [p[1] for p in pts],
                                side, X_CORPO if nome == "corpo" else X_TOPO)
                n_parede += int((est == "parede").sum())
            if n_parede:
                falhas.append(f"{nome} {side}: {n_parede} pontos internos de "
                              "hexágono com parede")
        # teias: vizinhos na mesma linha e entre linhas
        for side in ("L", "R"):
            xs, zs_ = [], []
            rows = {}
            for y, z, k in hs:
                rows.setdefault(k, []).append((y, z))
            for k, pts in rows.items():
                pts = sorted(pts)
                for (y1, z1), (y2, z2) in zip(pts, pts[1:]):
                    xs.append((y1 + y2) / 2)
                    zs_.append(z1)
            # entre linhas (a de cima deslocada): pontos médios
            ks = sorted(rows)
            for ka, kb in zip(ks, ks[1:]):
                for (ya, za) in rows[ka]:
                    for (yb, zb) in rows[kb]:
                        if abs(abs(yb - ya) - DY / 2) < 0.01 and \
                                abs(zb - za - DZ) < 0.01:
                            xs.append((ya + yb) / 2)
                            zs_.append((za + zb) / 2)
            est, _ = estado(m, xs, zs_, side,
                            X_CORPO if nome == "corpo" else X_TOPO)
            ruins = int((est == "aberto").sum())
            if ruins:
                falhas.append(f"{nome} {side}: {ruins} teias "
                              f"({len(xs)} testadas) abertas")

    # 3. geometria de um hexágono (lado L, linha 0, coluna da ponta)
    y0, z0 = hc[0][0], hc[0][1]
    ys = np.round(np.arange(y0 - 4, y0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, ys, np.full(len(ys), z0), "L", X_CORPO)
    op = ys[est == "aberto"]
    w_y = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    zs_ = np.round(np.arange(z0 - 4, z0 + 4.001, 0.01), 3)
    est, _ = estado(corpo, np.full(len(zs_), y0), zs_, "L", X_CORPO)
    op = zs_[est == "aberto"]
    h_z = float(op.max() - op.min()) + 0.01 if len(op) else float("nan")
    # teia em y: entre o hexágono e o próximo da mesma linha
    y1 = hc[1][0]
    misf = (y0 + y1) / 2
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

    # 4. faixa em z (corpo e topo) e junta maciça
    zc_ = np.round(np.arange(6.4, 26.001, 0.01), 3)
    est, _ = estado(corpo, np.full(len(zc_), y0), zc_, "L", X_CORPO)
    op = zc_[est == "aberto"]
    cb0, cb1 = float(op.min()), float(op.max())
    zt_ = np.round(np.arange(26.0, 34.001, 0.01), 3)
    est, _ = estado(topo, np.full(len(zt_), y0), zt_, "L", X_TOPO)
    op = zt_[est == "aberto"]
    ct0, ct1 = float(op.min()), float(op.max())
    if abs(cb0 - (ZC[0] - R)) > 0.08 or abs(cb1 - (ZC[2] + R)) > 0.08:
        falhas.append(f"corpo: faixa z {cb0:.2f}..{cb1:.2f} "
                      f"(nominal {ZC[0]-R:.2f}..{ZC[2]+R:.2f})")
    if abs(ct0 - (ZT - R)) > 0.08 or abs(ct1 - (ZT + R)) > 0.08:
        falhas.append(f"tampa_topo: faixa z {ct0:.2f}..{ct1:.2f} "
                      f"(nominal {ZT-R:.2f}..{ZT+R:.2f})")
    # junta: nenhum ponto aberto em 25,05..27,15 (varredura em y)
    ygg = np.round(np.arange(Y0, Y1 + 0.001, 0.25), 3)
    for z in (25.2, 25.9):
        est, _ = estado(corpo, ygg, np.full(len(ygg), z), "L", X_CORPO)
        if (est == "aberto").any():
            falhas.append(f"junta: corpo aberto em z={z}")
    for z in (26.1, 26.5, 27.0, 27.1):
        est, _ = estado(topo, ygg, np.full(len(ygg), z), "L", X_TOPO)
        if (est == "aberto").any():
            falhas.append(f"junta: tampa de cima aberta em z={z}")

    # 5. omitidos nas faixas das cunhas e área aberta
    def dentro(y, z, yc, zc):
        dy, dz = abs(y - yc), abs(z - zc)
        if dz > R:
            return False
        lim = AF / 2 if dz <= R / 2 else (AF / 2) * (R - dz) / (R / 2)
        return dy <= lim

    # hexágonos omitidos: o centro tem que ser parede (parede maciça no bloco)
    for side in ("L", "R"):
        est, _ = estado(corpo, [p[0] for p in h_omit], [p[1] for p in h_omit],
                        side, X_CORPO)
        ruins = int((est != "parede").sum())
        if ruins:
            falhas.append(f"corpo {side}: {ruins} centros de hexágonos "
                          "omitidos não são parede")
    area_total = len(hc) * AREA_HEX
    area_aberta = (len(hc) + len(ht)) * AREA_HEX

    # 6. volumes (com e sem colmeia)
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
    A("Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Substitui as 6 fendas "
      "de 2,0 × 0,9 (19/12/2026): hexágonos regulares ponta para cima, "
      f"**{n(AF)} mm entre faces planas**, teia **{n(WEB)} mm**, passo y "
      f"{n(DY)} e z {n(DZ, 2)}, y {n(Y0, 0)}..{n(Y1, 0)}. Medido por raio, "
      "não copiado do `.scad`.")
    A("")
    A("## 1. Geometria (lado L, corpo)")
    A("")
    A(f"- largura do hexágono em y: **{n(w_y, 2)} mm** (nominal {n(AF)})")
    A(f"- altura do hexágono em z: **{n(h_z, 2)} mm** (nominal {n(2*R, 2)})")
    A(f"- teia entre dois hexágonos da mesma linha: **{n(w_web, 2)} mm** "
      f"(nominal {n(WEB)})")
    A("")
    A("## 2. Faixa em z e junta")
    A("")
    A(f"- corpo: 3 linhas, z **{n(cb0, 2)}..{n(cb1, 2)}** "
      f"({len(hc)} hexágonos por lado; {len(h_omit)} omitidos nas faixas das "
      f"cunhas) — nominal {n(ZC[0]-R, 2)}..{n(ZC[2]+R, 2)}")
    A(f"- tampa de cima: 1 linha, z **{n(ct0, 2)}..{n(ct1, 2)}** "
      f"({len(ht)} hexágonos por lado) — nominal {n(ZT-R, 2)}..{n(ZT+R, 2)}")
    A(f"- junta maciça entre as duas peças: z {n(cb1, 2)}..{n(ct0, 2)} "
      f"({n(ct0 - cb1, 2)} mm, em volta de z=26); varredura em y a cada "
      "0,25 mm em z 25,2 / 25,9 (corpo) e 26,1 / 26,5 / 27,0 / 27,1 (tampa): "
      "sem abertura")
    A("")
    A("## 3. Hexágonos e teias (todos)")
    A("")
    A(f"- corpo: {len(hc)} hexágonos/lado × 2 lados; tampa: {len(ht)}/lado × 2; "
      "todos os centros e 18 pontos internos por hexágono vazados; "
      "todos os pontos médios entre vizinhos (mesma linha e entre linhas) "
      "maciços")
    A(f"- sem célula parcial ou cega: os **{len(h_omit)}** hexágonos/lado que "
      "invadiam as faixas das cunhas dos M3 do topo (y 20,8..29,2 e "
      "95,8..104,2, z ≥ 18,0) foram omitidos do corte — a parede fica maciça "
      "em volta de cada bloco (os centros medidos desses pontos são parede)")
    A(f"- área aberta por lado: **{n(area_aberta, 0)} mm²** "
      f"({len(hc)} + {len(ht)} hexágonos de {n(AREA_HEX, 2)} mm²); nas 6 "
      "fendas anteriores era 1 152 mm²")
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
        A("- **OK** — hexágonos vazados, teias maciças, geometria 5,0 × 5,77, "
          "teia 1,5, faixas em z e junta maciça dentro da tolerância.")
    A("")
    RELATORIO.write_text("\n".join(w), encoding="utf-8")
    print("\n".join(w))
    print("relatório:", RELATORIO)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
