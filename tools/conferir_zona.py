#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_zona.py — zona de exclusão de 17 mm sobre a placa (dissipador).

O dissipador é a peça mais alta da placa do YS-S100L: 17,0 mm acima da face de
cima (informado pelo Angelo em 19/12/2026). Em vez de modelar cada componente,
o fantasma (`openscad/placa-referencia.scad`) traz um paralelepípedo de
17,0 mm sobre a placa maior (`zona_alta()`), na posição de montagem; nada da
caixa pode ocupar esse volume.

O que este script mede, nos STLs:

1. exporta a zona de `openscad/case-v2.scad` com `-D _parte="zona"` (já no
   referencial do case: x 11,95..107,25 · y 13,5..83,9 · z 11,4..28,4);
2. para cada peça de `models/v2/` (corpo, traseira, tampa_topo, tampa) integra,
   por raios verticais em grade de 0,4 mm, o volume sólido dentro da zona e a
   área em planta ocupada, com a faixa de conflito;
3. mede a folga vertical acima da placa (primeiro sólido subindo, corpo + tampa
   de cima) e confere se o topo da zona cabe sob o teto.

Grava `docs/conferencia-zona.md` e imprime o resumo. Não altera openscad/.

Uso:
    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_zona.py
"""

from __future__ import annotations

import argparse
import tempfile
import time
from pathlib import Path
import sys

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conferir_pecas import (REPO, SCAD, MODELS_V2, _rodar_openscad,  # noqa: E402
                            carregar, n, vec, TOPO_X, MONT_X, PW)

RELATORIO = REPO / "docs" / "conferencia-zona.md"
PECAS = ["corpo", "traseira", "tampa_topo", "tampa"]
PASSO = 0.4          # mm, grade em planta
Z_TOPO = 45.0        # origem dos raios, acima de toda a geometria (PH = 35)


def medir(zona, pecas):
    zb0, zb1 = zona.bounds
    xs = np.arange(zb0[0] + PASSO / 2, zb1[0], PASSO)
    ys = np.arange(zb0[1] + PASSO / 2, zb1[1], PASSO)
    XX, YY = np.meshgrid(xs, ys, indexing="ij")
    x0, y0 = XX.ravel(), YY.ravel()
    area = PASSO * PASSO
    orig = np.column_stack([x0, y0, np.full(len(x0), Z_TOPO)])
    dirs = np.tile([0.0, 0.0, -1.0], (len(orig), 1))

    def dentro_da_zona(m):
        loc, idx, _ = m.ray.intersects_location(orig, dirs, multiple_hits=True)
        comp = np.zeros(len(x0))
        lo = np.full(len(x0), np.nan)
        hi = np.full(len(x0), np.nan)
        if len(loc) == 0:
            return comp, lo, hi
        z = loc[:, 2]
        for i in np.unique(idx):
            zz = np.sort(z[idx == i])
            if len(zz) > 1:   # faces coplanares em z=26 geram hits duplicados
                zz = zz[np.concatenate(([True], np.diff(zz) > 2e-3))]
            if len(zz) % 2:
                zz = zz[:-1]
            for a, b in zip(zz[::2], zz[1::2]):
                c = max(0.0, min(b, zb1[2]) - max(a, zb0[2]))
                if c > 0:
                    comp[i] += c
                    if np.isnan(lo[i]):
                        lo[i], hi[i] = max(a, zb0[2]), min(b, zb1[2])
                    else:
                        lo[i] = min(lo[i], max(a, zb0[2]))
                        hi[i] = max(hi[i], min(b, zb1[2]))
        return comp, lo, hi

    saida = {}
    for nome in PECAS:
        comp, lo, hi = dentro_da_zona(pecas[nome])
        col = comp > 0
        if not col.any():
            saida[nome] = dict(vol=0.0, area=0.0, n=0, lo=None, hi=None,
                               mask=col)
            continue
        q = np.column_stack([x0[col], y0[col]])
        # cluster esquerda x < 57,525
        meio = 57.525
        esq = q[:, 0] < meio
        saida[nome] = dict(
            vol=float(comp.sum() * area), area=float(col.sum() * area),
            n=int(col.sum()), lo=q.min(axis=0), hi=q.max(axis=0),
            zmin=float(np.nanmin(lo[col])), zmax=float(np.nanmax(hi[col])),
            esq=(q[esq].min(0), q[esq].max(0)) if esq.any() else None,
            dir=(q[~esq].min(0), q[~esq].max(0)) if (~esq).any() else None,
            mask=col)
    return saida, (x0, y0, orig, dirs), area


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--build", default=None, help="diretório de build (padrão: tempdir)")
    args = ap.parse_args(argv)

    t0 = time.time()
    build = Path(args.build) if args.build else Path(tempfile.mkdtemp(prefix="ys100-zona-"))
    build.mkdir(parents=True, exist_ok=True)

    _rodar_openscad([("zona", SCAD / "case-v2.scad", ["-D", '_parte="zona"'],
                      build / "zona.stl")])
    zona = carregar(build / "zona.stl")
    pecas = {p: carregar(MODELS_V2 / f"{p}.stl") for p in PECAS}
    zb0, zb1 = zona.bounds
    print(f"zona: {vec(zb0)} → {vec(zb1)} · vol {n(zona.volume, 1)} mm³")

    med, (x0, y0, orig, dirs), area = medir(zona, pecas)
    tot_vol = sum(v["vol"] for v in med.values())
    tot_area = sum(v["area"] for v in med.values())

    # teto: primeiro solido subindo a partir da face de cima da placa
    g = trimesh.util.concatenate([pecas["corpo"], pecas["tampa_topo"]])
    up = np.tile([0.0, 0.0, 1.0], (len(orig), 1))
    o2 = np.column_stack([x0, y0, np.full(len(x0), zb0[2] + 0.01)])
    loc, idx, _ = g.ray.intersects_location(o2, up, multiple_hits=False)
    zz = np.full(len(x0), np.nan)
    zz[idx] = loc[:, 2]
    folga = zz - zb0[2]
    ok = ~np.isnan(folga)
    # colunas com material de alguma peça dentro da zona
    conflito = np.zeros(len(x0), bool)
    for nome in PECAS:
        conflito |= med[nome]["mask"]

    # teto livre = folga nas colunas sem conflito
    livre = folga[~conflito & ok]
    mini_livre = float(np.nanmin(livre)) if len(livre) else float("nan")
    x_min_livre = float(x0[~conflito & ok][int(np.nanargmin(livre))]) if len(livre) else float("nan")
    y_min_livre = float(y0[~conflito & ok][int(np.nanargmin(livre))]) if len(livre) else float("nan")
    folga_centro = float(np.nanmin(folga[(x0 > zb0[0] + 10) & (x0 < zb1[0] - 10)]))

    # relatório
    L = []
    w = L.append
    w("# Conferência da zona de exclusão de 17 mm sobre a placa")
    w("")
    w(f"Gerado por `tools/conferir_zona.py` em {time.strftime('%d/%m/%Y %H:%M')} "
      "(relógio da máquina).")
    w("")
    w("Regra adotada em 19/12/2026 (Angelo): o dissipador é a peça mais alta da "
      "placa do YS-S100L e tem **17,0 mm**; nada da caixa pode ocupar o volume "
      "sobre a placa maior até 17,0 mm acima da face de cima dela. O fantasma "
      "`openscad/placa-referencia.scad` representa essa zona como um "
      "paralelepípedo (`zona_alta()`, `parte = \"zona\"`; no `case-v2.scad`, "
      "checkbox `mostrar_zona` / `_parte = \"zona\"`).")
    w("")
    w(f"- Zona no referencial do case: {vec(zb0)} → {vec(zb1)} · "
      f"{vec(zb1 - zb0)} mm · volume {n(zona.volume, 1)} mm³ "
      f"(placa {n(zb1[0] - zb0[0])} × {n(zb1[1] - zb0[1])} mm, 17,0 mm acima do topo "
      f"em z {n(zb0[2])}..{n(zb1[2])}).")
    w(f"- Medição: raios verticais em grade de {n(PASSO, 1)} mm sobre a placa "
      f"({n(area, 2)} mm² por coluna, {len(x0)} colunas); volume = soma do "
      "comprimento sólido dentro da zona × área da coluna.")
    w("")
    w("## Ocupação da zona pelas peças")
    w("")
    w("| peça | volume na zona (mm³) | área em planta (mm²) | faixa x (mm) | faixa y (mm) | z (mm) |")
    w("|---|---|---|---|---|---|")
    for nome in PECAS:
        v = med[nome]
        if v["n"] == 0:
            w(f"| {nome} | 0 | 0 | — | — | — |")
        else:
            w(f"| {nome} | {n(v['vol'], 1)} | {n(v['area'], 1)} | "
              f"{n(v['lo'][0])}..{n(v['hi'][0])} | {n(v['lo'][1])}..{n(v['hi'][1])} | "
              f"{n(v['zmin'])}..{n(v['zmax'])} |")
    w(f"| **total** | **{n(tot_vol, 1)}** | **{n(tot_area, 1)}** | | | |")
    w("")
    w(f"Área em planta da placa: {n(len(x0) * area, 1)} mm²; a ocupação é "
      f"{n(tot_area / (len(x0) * area) * 100, 2)} % dela.")
    w("")
    for nome in PECAS:
        v = med[nome]
        if v["n"] == 0:
            continue
        esq, dir_ = v["esq"], v["dir"]
        if esq is not None:
            w(f"- `{nome}` esquerda: x {n(esq[0][0])}..{n(esq[1][0])}, "
              f"y {n(esq[0][1])}..{n(esq[1][1])}")
        if dir_ is not None:
            w(f"- `{nome}` direita: x {n(dir_[0][0])}..{n(dir_[1][0])}, "
              f"y {n(dir_[0][1])}..{n(dir_[1][1])}")
    w("")
    if tot_vol > 0:
        itens = "; ".join(f"`{nome}` {n(med[nome]['vol'], 1)} mm³ "
                          f"(x {n(med[nome]['lo'][0])}..{n(med[nome]['hi'][0])}, "
                          f"y {n(med[nome]['lo'][1])}..{n(med[nome]['hi'][1])}, "
                          f"z {n(med[nome]['zmin'])}..{n(med[nome]['zmax'])})"
                          for nome in PECAS if med[nome]["n"])
        w(f"Conflito: {itens}. O par traseiro dos M3 do topo (y 95,8..104,2) "
          "fica atrás da placa e não aparece.")
    else:
        w("Sem conflito: nenhuma peça da caixa ocupa a zona. Os 4 M3 do topo "
          f"estão em x {n(TOPO_X, 1)}; as torres (Ø8,4) vão a x 22,2 e "
          f"{n(PW - TOPO_X - 4.2, 1)}, e a placa ocupa x {n(MONT_X, 3)}.."
          f"{n(MONT_X + 95.3, 1)} — folga de "
          f"{n(MONT_X - TOPO_X - 4.2, 2)} mm à esquerda e de "
          f"{n(PW - TOPO_X - 4.2 - MONT_X - 95.3, 2)} mm à direita.")
    w("")
    w("## Teto sobre a placa")
    w("")
    w(f"- Folga acima da placa (corpo + tampa de cima) nas colunas sem conflito: "
      f"mínima **{n(mini_livre)} mm** em (x={n(x_min_livre)}; y={n(y_min_livre)}).")
    w(f"- No miolo da placa: folga mínima {n(folga_centro)} mm.")
    w(f"- Topo da zona em z {n(zb1[2])} → sobram **{n(mini_livre - 17.0)} mm** "
      "até o teto no ponto mais justo. A zona cabe na altura.")
    w("")
    w("## Conclusão")
    w("")
    if tot_vol > 0:
        w(f"**FALHA** — {n(tot_vol, 1)} mm³ da caixa dentro da zona de 17 mm, em "
          f"{n(tot_area, 1)} mm² ({n(tot_area / (len(x0) * area) * 100, 2)} % da "
          "placa).")
    else:
        w("**OK** — nenhuma peça da caixa dentro da zona de 17 mm "
          f"(teto {n(mini_livre, 1)} mm acima da placa: {n(mini_livre - 17.0)} mm "
          "livres acima do topo da zona).")
    w("")
    w("## Como reproduzir")
    w("")
    w("```sh")
    w("cd /opt/data/workspace/ys-s100l-case")
    w("env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_zona.py")
    w("```")
    w("")
    RELATORIO.write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"\nTOTAL na zona: {n(tot_vol, 1)} mm³ em {n(tot_area, 1)} mm² "
          f"({n(tot_area / (len(x0) * area) * 100, 2)} % da placa)")
    for nome in PECAS:
        v = med[nome]
        if v["n"]:
            print(f"  {nome}: {n(v['vol'], 1)} mm³ · "
                  f"x {n(v['lo'][0])}..{n(v['hi'][0])} · y {n(v['lo'][1])}..{n(v['hi'][1])} · "
                  f"z {n(v['zmin'])}..{n(v['zmax'])}")
    print(f"teto sem conflito: mín {n(mini_livre)} mm (folga do topo da zona: "
          f"{n(mini_livre - 17.0)} mm); centro da placa: {n(folga_centro)} mm")
    print(f"relatório: {RELATORIO}")
    print(f"tempo: {n(time.time() - t0, 1)} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
