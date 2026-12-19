#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gerar_padrao_colmeia.py — sorteia quais hexágonos da lateral ficam FECHADOS.

Gera `openscad/colmeia_padrao.scad` com a lista `COLMEIA_FECHADOS` (pares y,z).
Sites candidatos = os mesmos do corte em case-v2.scad: 3 linhas no corpo (16/15
colunas alternadas, menos os que invadem as faixas das cunhas dos M3 do topo) e
1 linha na tampa de cima (16). Sorteio reprodutível: `random.Random(semente)`.

Uso:
    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/gerar_padrao_colmeia.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SAIDA = REPO / "openscad" / "colmeia_padrao.scad"

AF = 5.0
WEB = 1.5
R = AF / math.sqrt(3)
DY = AF + WEB
DZ = DY * math.sqrt(3) / 2
Y0, Y1 = 10.0, 114.0
ZC = (10.837, 16.466, 22.095)
ZT = 30.087
CUNHA_Y = ((20.8, 29.2), (95.8, 104.2))
CUNHA_Z = 18.0
SEMENTE = 20261219
PCT_FECHADO = 0.25


def centros(n, off=0.0):
    occ = n * AF + (n - 1) * WEB
    left = Y0 + (Y1 - Y0 - occ) / 2 + off
    return [round(left + AF / 2 + i * DY, 3) for i in range(n)]


COLS_EVEN = centros(16, 0.0)
COLS_ODD = centros(15, DY / 2)


def toca_cunha(y, z):
    if z + R <= CUNHA_Z:
        return False
    return ((y + AF / 2 > CUNHA_Y[0][0] and y - AF / 2 < CUNHA_Y[0][1]) or
            (y + AF / 2 > CUNHA_Y[1][0] and y - AF / 2 < CUNHA_Y[1][1]))


def sites():
    out = []
    for k, z in enumerate(ZC):
        for y in (COLS_EVEN if k % 2 == 0 else COLS_ODD):
            if not toca_cunha(y, z):
                out.append((y, z, k))
    out += [(y, ZT, 3) for y in COLS_EVEN]
    return out


def main():
    st = sites()
    rng = random.Random(SEMENTE)
    n_fech = int(round(PCT_FECHADO * len(st)))
    # sorteia sem reposicao, mas garante pelo menos 1 aberto por linha e
    # nunca fecha os dois vizinhos laterais de uma mesma celula aberta (teia
    # sempre encosta em parede de um lado; visual mais "vazado")
    for _ in range(1000):
        idx = set(rng.sample(range(len(st)), n_fech))
        abertos_por_linha = {k: 0 for k in range(4)}
        for i, (y, z, k) in enumerate(st):
            if i not in idx:
                abertos_por_linha[k] += 1
        if all(v >= 4 for v in abertos_por_linha.values()):
            break
    fech = [st[i] for i in sorted(idx)]
    fech.sort(key=lambda t: (t[1], t[0]))

    linhas = [
        "// colmeia_padrao.scad — GERADO por tools/gerar_padrao_colmeia.py",
        f"// semente {SEMENTE} · {PCT_FECHADO:.0%} fechados · {len(fech)} de "
        f"{len(st)} hexágonos fechados (parede maciça, sem corte)",
        "// pares [y, z] dos hexágonos que NÃO são cortados.",
        "COLMEIA_FECHADOS = [",
    ]
    for i, (y, z, k) in enumerate(fech):
        linhas.append(f"    [{y:.3f}, {z:.3f}]{',' if i < len(fech) - 1 else ''}"
                      f"   // linha {k}")
    linhas.append("];")
    SAIDA.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{len(fech)} fechados de {len(st)} ({100*len(fech)/len(st):.0f}%), "
          f"{len(st)-len(fech)} abertos → {SAIDA}")

    # mapa ASCII para conferência rápida: linhas de cima para baixo
    print("\nmapa (X = fechado; espaço = aberto; '.' = omitido/cunha):")
    for k in (3, 2, 1, 0):
        z = ZT if k == 3 else ZC[k]
        cols = COLS_EVEN if k in (0, 2, 3) else COLS_ODD
        s = ""
        for y in cols:
            if k < 3 and toca_cunha(y, z):
                s += ". "
            elif any(abs(f[0] - y) < 0.01 and abs(f[1] - z) < 0.01 for f in fech):
                s += "X "
            else:
                s += "o "
        print(f"z={z:6.3f}: {s}")


if __name__ == "__main__":
    main()
