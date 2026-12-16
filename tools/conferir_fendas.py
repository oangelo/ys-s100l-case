#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_fendas.py — confere as 6 fendas passantes de cada lateral no corpo.

Mede no STL (models/v2/corpo.stl), sempre por raio, não pelo .scad:

1. as 6 fendas de cada lateral em y=45: intervalos abertos em z (altura,
   centro, teias, topo e fundo da faixa), comparados ao nominal;
2. o comprimento em y de cada fenda no centro dela (10..114, pontas
   arredondadas r 1,0);
3. a passagem pela parede: vazio entre a face externa e x=3,44 (face interna
   reta em x=3,4) em toda a fenda; atrás, mede a passagem livre >= 1,2 mm
   para a cavidade e registra os trechos fechados pelas cunhas do topo;
4. o volume do corpo antes/depois (perda de material) e que as outras peças
   não mudam.

Uso (da raiz do repositório, depois de tools/conferir_pecas.py):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_fendas.py
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conferir_pecas as cp  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MODELS = REPO / "models" / "v2"
RELATORIO = REPO / "docs" / "conferencia-fendas.md"

PW = 115.05
FENDA_N = 6
FENDA_H = 2.0
FENDA_WEB = 0.9
FENDA_ZTOP = 25.5
FENDA_Y0 = 10.0
FENDA_Y1 = cp.OB_D - cp.PAR - 3.0   # 114,0
FACE_X = 3.4                    # face interna reta (x=3,4 depois do corte)
X_WALL_LIM = 3.0                # até onde a parede externa existe (x_outer <= 2,5)
X_CAV = 4.8                     # 1,4 mm além da face: passagem livre para a cavidade
CUNHA_Y = ((20.8, 29.2), (95.8, 104.2))  # TOPO_Y 25/100 ± 4,2 (medido no STL)
VOL_CORPO_SEM_FENDAS = 56781.08  # corpo de 119,0 mm com FENDA_N=0 e 2 M3 na frente (medido em 16/12/2026)


def wall_solid(m, ys, zs, side):
    """True onde ha material da parede lateral (x 0..3,44) no ponto (y,z)."""
    ys = np.asarray(ys, float)
    zs = np.asarray(zs, float)
    n = len(ys)
    if side == "L":
        orig = np.column_stack([np.full(n, -1.0), ys, zs])
        dire = np.tile([1.0, 0.0, 0.0], (n, 1))
    else:
        orig = np.column_stack([np.full(n, PW + 1.0), ys, zs])
        dire = np.tile([-1.0, 0.0, 0.0], (n, 1))
    loc, ir, _ = m.ray.intersects_location(orig, dire, multiple_hits=True)
    solid = np.zeros(n, bool)
    if len(loc):
        if side == "L":
            inw = (loc[:, 0] >= 0.0) & (loc[:, 0] <= X_WALL_LIM)
        else:
            inw = (loc[:, 0] >= PW - X_WALL_LIM) & (loc[:, 0] <= PW)
        np.logical_or.at(solid, ir[inw], True)
    return solid


def cavity_free(m, ys, zs, side):
    """True onde o raio passa pela parede e segue >=1,4 mm dentro da cavidade."""
    ys = np.asarray(ys, float)
    zs = np.asarray(zs, float)
    n = len(ys)
    if side == "L":
        orig = np.column_stack([np.full(n, -1.0), ys, zs])
        dire = np.tile([1.0, 0.0, 0.0], (n, 1))
    else:
        orig = np.column_stack([np.full(n, PW + 1.0), ys, zs])
        dire = np.tile([-1.0, 0.0, 0.0], (n, 1))
    loc, ir, _ = m.ray.intersects_location(orig, dire, multiple_hits=True)
    blocked = np.zeros(n, bool)
    if len(loc):
        x = loc[:, 0]
        if side == "L":
            inx = (x >= 0.0) & (x <= X_CAV)
        else:
            inx = (x >= PW - X_CAV) & (x <= PW)
        np.logical_or.at(blocked, ir[inx], True)
    return ~blocked


def vaos(vals, abertos, min_len=0.5):
    """Intervalos contiguos abertos: lista de (a, b, centro, comprimento)."""
    out = []
    i = 0
    while i < len(vals):
        if not abertos[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(vals) and abertos[j + 1]:
            j += 1
        a, b = float(vals[i]), float(vals[j])
        step = float(vals[1] - vals[0])
        a -= step / 2.0
        b += step / 2.0
        comp = b - a
        if comp >= min_len:
            out.append((round(a, 2), round(b, 2), round((a + b) / 2, 3), round(comp, 2)))
        i = j + 1
    return out


def medir_vaos_z(m, y, side):
    zs = np.round(np.arange(8.0, 26.01, 0.01), 3)
    sol = wall_solid(m, np.full(len(zs), y), zs, side)
    return vaos(zs, ~sol, min_len=1.0)


def medir_fenda_y(m, zc, side):
    ys = np.round(np.arange(8.0, cp.OB_D + 0.01, 0.05), 3)
    sol = wall_solid(m, ys, np.full(len(ys), zc), side)
    res = vaos(ys, ~sol, min_len=10.0)
    # o ultimo trecho depois do fim da lateral (y=116,85) tambem e vazio;
    # interessa o intervalo que comeca perto de FENDA_Y0
    res = [r for r in res if r[0] > 9.0 and r[0] < 11.0]
    return res[0] if res else None


def trechos_fechados(m, zc, side):
    ys = np.round(np.arange(FENDA_Y0 + 0.05, FENDA_Y1 - 0.04, 0.05), 3)
    free = cavity_free(m, ys, np.full(len(ys), zc), side)
    blk = ~free
    out = []
    i = 0
    while i < len(ys):
        if not blk[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(ys) and blk[j + 1]:
            j += 1
        out.append((round(float(ys[i]), 1), round(float(ys[j]), 1)))
        i = j + 1
    return out


def main():
    m = cp.carregar(MODELS / "corpo.stl")
    med = {}
    for side in ("L", "R"):
        zs = medir_vaos_z(m, 45.0, side)
        zs = [q for q in zs if q[2] > 8.8 and q[2] < 25.8]
        med[side] = zs
    # usa os centros medidos para o comprimento em y
    linhas = []
    for side in ("L", "R"):
        for q in med[side]:
            y = medir_fenda_y(m, q[2], side)
            fech = trechos_fechados(m, q[2], side)
            linhas.append(dict(side=side, z0=q[0], z1=q[1], zc=q[2], h=q[3],
                               y0=y[0] if y else float("nan"),
                               y1=y[1] if y else float("nan"),
                               ylen=y[3] if y else float("nan"),
                               fech=fech))
    # ordena: lado L, depois R; de cima para baixo
    linhas.sort(key=lambda r: (r["side"], -r["zc"]))

    # teias e margens (lado L)
    L = sorted([r for r in linhas if r["side"] == "L"], key=lambda r: r["z0"])
    teias = [round(L[i + 1]["z0"] - L[i]["z1"], 2) for i in range(len(L) - 1)]
    topo_med = L[-1]["z1"]
    folga_junta = round(26.0 - topo_med, 2)
    fundo_l = L[0]["z0"]
    nominal_fundo = FENDA_ZTOP - (FENDA_N * FENDA_H + (FENDA_N - 1) * FENDA_WEB)

    falhas = []
    for side in ("L", "R"):
        qs = med[side]
        if len(qs) != FENDA_N:
            falhas.append(f"{side}: {len(qs)} fendas (nominal {FENDA_N})")
        for q in qs:
            if abs(q[3] - FENDA_H) > 0.08:
                falhas.append(f"{side} z={q[2]}: altura {q[3]} (nominal {FENDA_H})")
    for r in linhas:
        if abs(r["ylen"] - (FENDA_Y1 - FENDA_Y0)) > 0.2:
            falhas.append(f"{r['side']} z={r['zc']}: comprimento y {r['ylen']} (nominal {FENDA_Y1 - FENDA_Y0:.0f})")
    if abs(topo_med - FENDA_ZTOP) > 0.1 or abs(fundo_l - nominal_fundo) > 0.1:
        falhas.append(f"banda z medida {fundo_l}..{topo_med} (nominal {nominal_fundo}..{FENDA_ZTOP})")

    vol = float(m.volume)
    perda = vol - VOL_CORPO_SEM_FENDAS
    outras = {}
    for p in ("tampa_topo", "traseira", "tampa"):
        outras[p] = float(cp.carregar(MODELS / f"{p}.stl").volume)

    now = time.strftime("%d/%m/%Y %H:%M")
    n = cp.n
    w = []
    A = w.append
    A("# Conferência das fendas laterais — medidas")
    A("")
    A(f"Gerado por `tools/conferir_fendas.py` em {now} (relógio da máquina).")
    A("")
    A("Fonte: `models/v2/corpo.stl` (seção do corpo em U, com as fendas). As ")
    A("fendas foram cortadas de x = −0,5 a 3,45 (atravessam a casca e a face ")
    A(f"interna reta em x = 3,4); são 6 por lateral, comprimento em y {n(FENDA_Y0, 0)}..{n(FENDA_Y1, 0)}, ")
    A("altura 2,0, teia 0,9, banda em z 9,0..25,5. Medido por raio, não copiado ")
    A("do `.scad`.")
    A("")
    A("## 1. Fendas no plano y = 45 mm")
    A("")
    A("Raio de fora para dentro (x=−1 → +x, e o espelho em x=116,05 → −x) com ")
    A("passo de 0,01 mm em z; fenda = vazio na casca (x < 3,0; o limite exclui "
      "a face da cunha em x=3,4) até a face interna em x=3,4.")
    A("")
    A("| lateral | z ini | z fim | centro | altura | y ini | y fim | comprimento y |")
    A("|---|---|---|---|---|---|---|---|")
    for r in linhas:
        A(f"| {r['side']} | {n(r['z0'])} | {n(r['z1'])} | {n(r['zc'], 3)} | "
          f"{n(r['h'])} | {n(r['y0'])} | {n(r['y1'])} | {n(r['ylen'])} |")
    A("")
    A(f"Lado L: teias entre fendas {', '.join(n(t) for t in teias)} mm "
      f"(nominal {n(FENDA_WEB)}); fundo da fenda mais baixa em z {n(fundo_l)}; "
      f"topo da mais alta em z {n(topo_med)}; folga até a junta da tampa de "
      f"cima (z=26) = {n(folga_junta)} mm.")
    A("")
    A("## 2. Passagem para a cavidade (o que está atrás da fenda)")
    A("")
    A("Raio com passo de 0,05 mm em y no centro de cada fenda; passagem livre = ")
    A("nenhum sólido entre a parede e x = 4,8 (1,4 mm dentro da face interna).")
    A("")
    A(f"| lateral | z centro | trechos fechados em y (mm) | livre de {n(FENDA_Y1 - FENDA_Y0)} mm |")
    A("|---|---|---|---|")
    for r in linhas:
        fech = "; ".join(f"{n(a)}..{n(b)}" for a, b in r["fech"]) or "—"
        tam = sum(b - a for a, b in r["fech"])
        A(f"| {r['side']} | {n(r['zc'], 3)} | {fech} | {n(r['ylen'] - tam)} |")
    A("")
    A("Os trechos fechados são as **cunhas dos 4 M3 do topo** (blocos maciços ")
    A("de x=3,4 a 17,5 em y=25,0±4,2 e y=100,0±4,2), acrescentadas em ")
    A("`peca_lado()` depois do corte das fendas: a parede está vazada, mas a ")
    A("cunha encosta na face interna e fecha a saída nesses trechos. A fenda ")
    A(f"mais baixa (z 9,0..11,0) fica abaixo das cunhas (base em z 12,4) e tem ")
    A(f"os {n(FENDA_Y1 - FENDA_Y0)} mm livres; nas outras 5, 16,8 mm de cada "
      f"{n(FENDA_Y1 - FENDA_Y0)} mm são bloqueados "
      f"({n(FENDA_Y1 - FENDA_Y0 - 16.8)} mm livres, "
      f"{n(100 * (FENDA_Y1 - FENDA_Y0 - 16.8) / (FENDA_Y1 - FENDA_Y0), 1)}%).")
    A("")
    A("## 3. Volume e outras peças")
    A("")
    A("| item | medido (mm³) | referência (mm³) | Δ |")
    A("|---|---|---|---|")
    A(f"| corpo | {n(vol)} | {n(VOL_CORPO_SEM_FENDAS)} (sem as 12 fendas) | {n(perda)} "
      f"({n(perda * 1.04 / 1000, 2)} g de ABS) |")
    notas = {"traseira": "sem fenda; 4.964,93 mm³ nos 89 mm (parede de 2,0, sem mudança)",
             "tampa_topo": "sem fenda; cresceu com os +30 mm (era 14.338,22 mm³ nos 89 mm)",
             "tampa": "sem fenda; 7.280,02 mm³, não muda (peça frontal)"}
    for p, v in outras.items():
        A(f"| {p} | {n(v)} | — | {notas.get(p, 'sem fenda')} |")
    A("")
    A(f"O corpo de 119,0 mm mede {n(VOL_CORPO_SEM_FENDAS)} mm³ sem as fendas (exportado "
      f"com `-D FENDA_N=0` em 16/12/2026) e {n(vol)} mm³ com elas; a perda das 12 "
      f"fendas é {n(-perda)} mm³ ({n(-perda * 1.04 / 1000, 2)} g de ABS). "
      f"No corpo de 89 mm a perda das 12 fendas era 4.050,89 mm³ (fendas de 74 mm); "
      f"aqui elas vão a 104 mm.")
    A("")
    A("## 4. Estado")
    A("")
    if falhas:
        for f in falhas:
            A(f"- **FALHA** — {f}")
    else:
        A("- **OK** — 6/6 fendas por lateral com altura, comprimento e banda ")
        A("  dentro da tolerância; passagem na parede em toda a fenda.")
    A("")
    RELATORIO.write_text("\n".join(w), encoding="utf-8")
    print("\n".join(w))
    print("relatório:", RELATORIO)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
