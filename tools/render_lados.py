#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_lados.py — vistas laterais v2 (paleta cor), para conferir a colmeia.

Gera 6 PNGs em renders/ (câmera em volta do eixo x, só o lado externo):

    cor-lado-esq.png         az=-90°  el=0°   lado esquerdo, perfil reto
    cor-lado-dir.png         az=+90°  el=0°   lado direito, perfil reto
    cor-lado-esq-frente.png  az=-66°  el=8°   lado esquerdo + frente
    cor-lado-dir-frente.png  az=+66°  el=8°   lado direito + frente
    cor-lado-esq-tras.png    az=-114° el=8°   lado esquerdo + traseira
    cor-lado-dir-tras.png    az=+114° el=8°   lado direito + traseira

Usa o montado() de tools/render_pes.py (paleta cor) e o render z-buffer de
tools/render_pecas.py; não mexe nos demais renders.

Uso (da raiz do repositório):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/render_lados.py
"""
from __future__ import annotations

import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_pecas as rp  # noqa: E402
import render_pes as rpz  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RAIZ, "renders")

VISTAS = (
    ("cor-lado-esq", -90, 0),
    ("cor-lado-dir", 90, 0),
    ("cor-lado-esq-frente", -66, 8),
    ("cor-lado-dir-frente", 66, 8),
    ("cor-lado-esq-tras", -114, 8),
    ("cor-lado-dir-tras", 114, 8),
)


def main(argv=None):
    ap = argparse.ArgumentParser(description="vistas laterais da v2 (paleta cor)")
    ap.add_argument("--ss", type=int, default=2, help="supersampling (2 = AA)")
    ap.add_argument("--so", default=None, help="uma vista pelo nome (sem .png)")
    args = ap.parse_args(argv)

    rpz.PAL = rpz.PALETAS["cor"]
    os.makedirs(OUT, exist_ok=True)
    vistas = [v for v in VISTAS if args.so is None or v[0] == args.so]
    if not vistas:
        ap.error("vista desconhecida: %s" % args.so)

    t_all = time.time()
    for nome, az, el in vistas:
        t0 = time.time()
        saida = os.path.join(OUT, nome + ".png")
        rp.render(rpz.montado(), az, el, saida, ss=args.ss)
        print("%-24s %7d B  ocupação %5.1f%%  %5.1f s" % (
            nome + ".png", os.path.getsize(saida),
            100 * rp.ocupacao(saida), time.time() - t0))
    print("total %.1f s" % (time.time() - t_all))
    return 0


if __name__ == "__main__":
    sys.exit(main())
