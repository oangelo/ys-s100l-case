#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_pes.py — renders dos pés/assentos v2 (pe-v1.scad + case-v2.scad).

Duas paletas:

    --paleta tecnico (padrão) — peças em grafite e pés em laranja (conferência):
        renders/pes-montado.png, pes-montado-baixo.png, pes-assentos.png,
        pes-4x.png, pes-colmeia.png, pes-corte.png (corte 2D cotado em y=15)

    --paleta cor — cores de material pedidas em 16/12/2026 (caixa cinza claro,
        frente bege, pés pretos):
        renders/cor-montado.png, cor-montado-baixo.png, cor-frente.png,
        cor-frente-reto.png, cor-4x.png, cor-colmeia.png

Usa o renderizador z-buffer de `tools/render_pecas.py` (sem OpenGL) e os STLs
de `models/v2/`. As vistas de baixo levam uma luz extra de baixo (LUZ_BAIXO)
para a superfície inferior não ficar preta.

Uso (da raiz do repositório):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/render_pes.py
    ... tools/render_pes.py --paleta cor
    ... tools/render_pes.py --paleta cor --so cor-frente
"""
from __future__ import annotations

import argparse
import os
import sys
import time

import numpy as np
import trimesh

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_pecas as rp  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STL = os.path.join(RAIZ, "models", "v2")
OUT = os.path.join(RAIZ, "renders")

COR_PE = (0.82, 0.44, 0.12)       # laranja/âmbar (paleta técnico)
COR_ASSENTO = (0.95, 0.55, 0.12)  # destaque do assento na vista de baixo
LUZ_BAIXO = [((0.35, -0.55, 0.75), 0.52),
             ((-0.50, -0.40, 0.60), 0.18),
             ((0.25, -0.35, -0.90), 0.45)]

# paletas: "cor" = decisão de 16/12/2026 (caixa cinza claro, frente bege, pés
# pretos). Os valores são albedo do renderizador (luz multiplica por 0,3..0,9);
# a cor real é a do filamento (ABS cinza claro / ABS bege / TPU preto).
PALETAS = {
    "tecnico": dict(corpo=rp.COR_PECA, frente=rp.COR_TAMPA, pe=COR_PE),
    "cor": dict(corpo=(0.75, 0.76, 0.75), frente=(0.93, 0.83, 0.64),
                pe=(0.035, 0.035, 0.035)),
}
PAL = PALETAS["tecnico"]

PES_X = (22.0, 145.0 - 22.0)   # 22,0 e 123,0 (PW 145,0 desde 19/12/2026, 2a)
PES_Y = (15.0, 103.1 - 15.0)
PES_Z = -3.5   # topo do pé em z=0 (plano do assento); contato em z=-3,5


def carrega(nome, cor=None, t=None):
    V, F = rp.carrega(os.path.join(STL, nome + ".stl"))
    if t is not None:
        V = V @ t[:3, :3].T + t[:3, 3]
    if cor is None:
        cor = PAL["corpo"]
    return (V, F, cor)


def montado(com_pes=True):
    objs = [carrega("corpo", PAL["corpo"]), carrega("traseira", PAL["corpo"]),
            carrega("tampa_topo", PAL["corpo"]), carrega("tampa", PAL["frente"])]
    if com_pes:
        for x in PES_X:
            for y in PES_Y:
                T = np.eye(4)
                T[0, 3], T[1, 3], T[2, 3] = x, y, PES_Z
                objs.append(carrega("pe", PAL["pe"], T))
    return objs


def assentos_destacados():
    """Corpo partido em 2 objetos: faces dos 4 assentos (laranja) e o resto."""
    V, F = rp.carrega(os.path.join(STL, "corpo.stl"))
    m = trimesh.load(os.path.join(STL, "corpo.stl"), force="mesh")
    n, T = m.face_normals, V[F]
    sel = (n[:, 2] < -0.9999) & (T[:, :, 2].max(1) < 1e-4) & (T[:, :, 2].min(1) > -1e-4)
    return [(V, F[~sel], PAL["corpo"]), (V, F[sel], COR_ASSENTO)]


def figura_corte(saida, y=15.0, x0=22.0):
    """Corte x-z em y=15: seção real do corpo no STL + pé Ø10 × 3,5 cotado."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection

    m = trimesh.load(os.path.join(STL, "corpo.stl"), force="mesh")
    seg = trimesh.intersections.mesh_plane(m, plane_normal=[0, 1, 0],
                                           plane_origin=[0, y, 0])
    fig, ax = plt.subplots(figsize=(8.2, 4.1), dpi=200)
    ax.add_collection(LineCollection(
        [[(a[0], a[2]), (b[0], b[2])] for a, b in seg],
        colors="#222222", linewidths=1.1))

    r, ch, ch2, H = 5.0, 0.4, 0.2, 3.5
    pts = [(x0 - r + ch, -H), (x0 + r - ch, -H), (x0 + r, -H + ch),
           (x0 + r, -ch2), (x0 + r - ch2, 0), (x0 - r + ch2, 0),
           (x0 - r, -ch2), (x0 - r, -H + ch)]
    ax.fill([p[0] for p in pts], [p[1] for p in pts], color="#d98b3a",
            ec="#7a4a17", lw=0.9, zorder=4)
    ax.plot([x0 - 6, x0 + 6], [0, 0], color="#1f6f8b", lw=2.4,
            solid_capstyle="butt", zorder=5)

    for xe in (x0 - 6, x0 + 6):
        ax.plot([xe, xe], [0, 2.05], color="#777", lw=0.5, ls=":")
    ax.annotate("", xy=(x0 - 6, 2.0), xytext=(x0 + 6, 2.0),
                arrowprops=dict(arrowstyle="<->", lw=0.7, color="#222"))
    ax.text(x0, 2.12, "assento Ø 12 — face plana em z = 0", ha="center",
            va="bottom", fontsize=7)

    ax.annotate("", xy=(x0 - 5, -2.95), xytext=(x0 + 5, -2.95),
                arrowprops=dict(arrowstyle="<->", lw=0.7, color="#3a2308"),
                zorder=6)
    ax.text(x0, -2.55, "pé Ø 10", ha="center", va="center", fontsize=7,
            color="#1a1005", zorder=7)
    for ze in (0, -3.5):
        ax.plot([x0 + 5, 29.4], [ze, ze], color="#777", lw=0.5, ls=":", zorder=1)
    ax.annotate("", xy=(29.4, 0), xytext=(29.4, -3.5),
                arrowprops=dict(arrowstyle="<->", lw=0.7, color="#222"))
    ax.text(29.8, -1.75, "3,5", va="center", fontsize=7)

    ax.set_xlim(12.5, 32.5)
    ax.set_ylim(-4.3, 3.0)
    ax.set_aspect("equal")
    ax.grid(alpha=0.25, lw=0.4)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("z (mm)")
    ax.set_title("Corte em y = 15 mm — assento e pé (x = 22 mm)", fontsize=8.5)
    fig.text(0.5, 0.012,
             "cinza: seção do corpo ABS no STL (y=15) · azul: assento do corpo "
             "(z=0) · laranja: pé TPU 95A (ou bumper de borracha)",
             ha="center", fontsize=6.5)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(saida)
    plt.close(fig)


def main(argv=None):
    global PAL
    ap = argparse.ArgumentParser(description="renders dos pés/assentos/cores v2")
    ap.add_argument("--ss", type=int, default=2, help="supersampling (2 = AA)")
    ap.add_argument("--paleta", choices=("tecnico", "cor"), default="tecnico")
    ap.add_argument("--so", default=None,
                    help="técnico: pes-montado, pes-montado-baixo, pes-assentos, "
                         "pes-4x, pes-colmeia, pes-corte; cor: cor-montado, "
                         "cor-montado-baixo, cor-frente, cor-frente-reto, "
                         "cor-4x, cor-colmeia")
    args = ap.parse_args(argv)
    PAL = PALETAS[args.paleta]
    os.makedirs(OUT, exist_ok=True)
    if args.paleta == "tecnico":
        vistas = [v for v in ("pes-montado", "pes-montado-baixo",
                              "pes-assentos", "pes-4x", "pes-colmeia",
                              "pes-corte")
                  if args.so is None or args.so == v]
    else:
        vistas = [v for v in ("cor-montado", "cor-montado-baixo",
                              "cor-frente", "cor-frente-reto",
                              "cor-4x", "cor-colmeia")
                  if args.so is None or args.so == v]
    if not vistas:
        ap.error("vista desconhecida: %s" % args.so)

    t_all = time.time()
    for v in vistas:
        t0 = time.time()
        saida = os.path.join(OUT, v + ".png")
        if v == "pes-corte":
            figura_corte(saida)
            info = "figura 2D"
        else:
            if v in ("pes-montado", "cor-montado"):
                rp.render(montado(), -38, 8, saida, ss=args.ss)
            elif v in ("pes-montado-baixo", "cor-montado-baixo"):
                rp.render(montado(), -60, -24, saida, ss=args.ss, luz=LUZ_BAIXO)
            elif v == "pes-assentos":
                rp.render(assentos_destacados(), -30, -40, saida, ss=args.ss,
                          luz=LUZ_BAIXO)
            elif v == "cor-frente":
                rp.render(montado(), -22, 10, saida, ss=args.ss)
            elif v == "cor-frente-reto":
                rp.render(montado(), 0, 0, saida, ss=args.ss)
            elif v in ("pes-4x", "cor-4x"):
                rp.render([carrega("pes-4x", PAL["pe"])], -40, 28, saida,
                          ss=args.ss)
            elif v in ("pes-colmeia", "cor-colmeia"):
                rp.render(montado(), -90, 0, saida, ss=args.ss)
            info = "ocupação %.1f%%" % (100 * rp.ocupacao(saida))
        print("%-24s %7d B  %-14s %5.1f s" %
              (v + ".png", os.path.getsize(saida), info, time.time() - t0))
    print("total %.1f s" % (time.time() - t_all))
    return 0


if __name__ == "__main__":
    sys.exit(main())
