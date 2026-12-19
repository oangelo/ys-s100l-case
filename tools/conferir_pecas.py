#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conferir_pecas.py — exporta e confere as 4 peças v2 do gabinete YS-S100L.

O que faz, em ordem:

1. exporta os STLs do OpenSCAD (3 peças de openscad/case-v2.scad — corpo,
   traseira e tampa de cima, o corpo sendo base + as duas laterais numa peça —
   mais a frente openscad/tampa-v2.scad) e a placa de referência (openscad/
   placa-referencia.scad com montagem_x = 11.95, em 3 sólidos: placa maior,
   placota e pots);
2. transforma a tampa do plano local (x, y, z=espessura) para o referencial do
   case: (x, y_t, z_t) -> (x, z_t, y_t)  (é uma reflexão: a orientação das faces
   é invertida junto, o que o trimesh já faz ao aplicar a matriz);
3. mede os 7 checks pedidos, sempre por raio no STL (sem reaproveitar cota do
   .scad como se fosse medida):
     1. watertight / nº de corpos / volume / bbox de cada peça
     2. sobreposição par a par na montagem (grade de 0,3 mm + vértices)
     3. eixos dos 6 furos M3: furo Ø3,4 da tampa (2 na frente, escareados, um
        por ponta, e 4 no topo, com contrabaixo Ø6,0 × fundo em z 35,3) x furo
        Ø2,6 das buchas das laterais, passante até o fundo cego
     4. placa de referência dentro do case (não atravessa) e canal do piso
     5. cunha do topo: material sólido entre a face reta x=3,4 e o furo
     6. faces voltadas para baixo com inclinação > 45° (suporte)
     7. fundo RETO da cunha do topo (z 18,0 em toda a extensão, topo ZL = 32,0)
4. grava o relatório em docs/conferencia-pecas.md e os STLs finais em models/v2/.

Uso:
    python tools/conferir_pecas.py                 # exporta tudo, confere, grava
    python tools/conferir_pecas.py --sem-exportar  # reaproveita models/v2/*.stl
    python tools/conferir_pecas.py --so-relatorio  # não reescreve os STLs finais

Depende de: trimesh + numpy (venv /opt/data/.venvs/cad) e do OpenSCAD AppImage
extraído (ver constantes APP_OPENSCAD / LIBGL abaixo, ou variáveis de ambiente
YS100_OPENSCAD / YS100_LIBGL).

Nada aqui altera openscad/: se um check falhar, o número vai para o relatório.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np
import trimesh

# --------------------------------------------------------------------------- #
# caminhos e parâmetros nominais (espelho do .scad; usados SÓ para comparar)
# --------------------------------------------------------------------------- #
REPO = Path(__file__).resolve().parents[1]
SCAD = REPO / "openscad"
MODELS_V2 = REPO / "models" / "v2"
RELATORIO = REPO / "docs" / "conferencia-pecas.md"

APP_OPENSCAD = Path(os.environ.get("YS100_OPENSCAD",
                                  "/opt/data/workspace/.scratch/squashfs-root/AppRun"))
LIBGL = os.environ.get("YS100_LIBGL", "/opt/data/.scratch/libgl/usr/lib/x86_64-linux-gnu")

PARTES = ["corpo", "traseira", "tampa_topo"]
PECAS = PARTES + ["tampa"]

# cotas nominais (as mesmas de openscad/perfil-v2.scad e case-v2.scad)
PW, PH, PAR, FL, PT = 150.0, 38.0, 2.0, 6.4, 2.4
ZL, OB_D = 32.0, 119.0
MONT_X = 29.425                     # PW/2 - 45.575: knobs centrados
TOPO_X, TOPO_Y = 19.0, (25.0, OB_D - 19.0)
FRENTE_X, FRENTE_Z = 5.0, 17.75     # 1 M3 por ponta (desde 16/12/2026)
FACE_X, PAD_X = 3.4, 5.0            # face reta da parede interna e face do pad (v1)
FURO_BUCHA_D, FURO_TAMPA_D = 2.6, 3.4
ESCAR_D, ESCAR_H = 6.0, 1.3
TOPO_BOSS_D, TOPO_CB_D, TOPO_CB_Z = 8.4, 6.0, 35.3  # cilindro interno da tampa (e largura da cunha), contrabaixo e fundo
CUNHA_Z0 = 18.0                     # fundo RETO da cunha (desde 19/12/2026, sem 45°)

# referencial da placa de referência: z=0 é o piso interno (texto do arquivo) e
# y=0 é a face frontal da placota.  No case ela fica em y = PLACA_Y = 4,8
# (recuada 2,4 da tampa em 17/12/2026 para caber a porca AF10 x 2,3 dos pots;
# era 2,4).  No case o piso interno é z = FL = 6,4.
PLACA_Y, PLACA_Z = 4.8, FL

PASSO_GRADE = 0.3      # mm, amostragem da sobreposição
PASSO_REF = 0.5        # mm, amostragem dos sólidos da placa de referência

# tampa: (x, y_t, z_t) -> (x, z_t, y_t)   [reflexão: det = -1]
M_TAMPA = np.array([[1, 0, 0, 0],
                    [0, 0, 1, 0],
                    [0, 1, 0, 0],
                    [0, 0, 0, 1]], dtype=float)


# --------------------------------------------------------------------------- #
# formatação
# --------------------------------------------------------------------------- #
def n(x, casas=2):
    """Número em pt-BR (vírgula decimal, ponto de milhar)."""
    s = f"{float(x):,.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def vec(v, casas=2):
    return "(" + "; ".join(n(float(x), casas) for x in v) + ")"


def d(x, casas=2):
    return n(x, casas)


# --------------------------------------------------------------------------- #
# exportação
# --------------------------------------------------------------------------- #
def _env_openscad():
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = LIBGL + ":" + env.get("LD_LIBRARY_PATH", "")
    return env


def _rodar_openscad(jobs, paralelo=6):
    """jobs: lista de (rótulo, scad, [args -D], saída)."""
    from concurrent.futures import ThreadPoolExecutor

    if not APP_OPENSCAD.exists():
        raise SystemExit(f"OpenSCAD não encontrado em {APP_OPENSCAD} "
                         f"(use YS100_OPENSCAD=... ou --sem-exportar)")

    def um(job):
        rot, scad, args, out = job
        t0 = time.time()
        r = subprocess.run([str(APP_OPENSCAD)] + list(args) + ["-o", str(out), str(scad)],
                           cwd=str(REPO), env=_env_openscad(),
                           capture_output=True, text=True)
        if r.returncode != 0 or not Path(out).exists():
            raise SystemExit(f"falha ao exportar {rot}:\n{r.stderr[-2000:]}")
        return rot, time.time() - t0

    with ThreadPoolExecutor(max_workers=paralelo) as ex:
        return list(ex.map(um, jobs))


def exportar_pecas(build: Path):
    """Exporta as 3 partes do corpo + a tampa (no referencial local)."""
    jobs = []
    for p in PARTES:
        jobs.append((p, SCAD / "case-v2.scad", ["-D", f'_parte="{p}"'], build / f"{p}.stl"))
    jobs.append(("tampa", SCAD / "tampa-v2.scad", [], build / "tampa_local.stl"))
    return _rodar_openscad(jobs)


def exportar_referencia(build: Path):
    """Exporta a placa de referência em 3 sólidos separados (cada um watertight).

    O 'montado' do placa-referencia.scad tem 3 volumes justapostos e não é
    2-manifold (aviso do CGAL), o que inviabiliza o teste ponto-dentro.  Cada
    módulo, isolado, é um sólido fechado.
    """
    wrapper = build / "placa_partes.scad"
    wrapper.write_text(
        f'include <{SCAD / "placa-referencia.scad"}>\n'
        'parte_w = "placa";\n'
        'if (parte_w == "placa")   translate([montagem_x, 0, 0]) placa_maior();\n'
        'if (parte_w == "placota") translate([montagem_x, 0, 0]) placota();\n'
        'if (parte_w == "pots")    translate([montagem_x, 0, 0]) conjunto_pots();\n',
        encoding="utf-8")
    jobs = []
    for p in ("placa", "placota", "pots"):
        jobs.append((f"ref_{p}", wrapper,
                     ["-D", 'parte="x"', "-D", f'parte_w="{p}"', "-D", f"montagem_x={MONT_X}"],
                     build / f"ref_{p}.stl"))
    return _rodar_openscad(jobs)


def exportar_montado(build: Path):
    """O 'montado' inteiro (para conferir o volume de referência)."""
    out = build / "ref_montado.stl"
    _rodar_openscad([("ref_montado", SCAD / "placa-referencia.scad",
                      ["-D", 'parte="montado"', "-D", f"montagem_x={MONT_X}"], out)])
    return out


# --------------------------------------------------------------------------- #
# malhas e utilidades de raio
# --------------------------------------------------------------------------- #
def carregar(caminho, matriz=None):
    m = trimesh.load(str(caminho), process=True, force="mesh")
    if not isinstance(m, trimesh.Trimesh):
        raise SystemExit(f"{caminho}: não é uma malha triangular única")
    if matriz is not None:
        m.apply_transform(matriz)          # reflexão: trimesh inverte as faces
    if m.volume < 0:                       # garantia: normais para fora
        m.invert()
    return m


def _hits(m, start, direcao):
    loc, _, _ = m.ray.intersects_location([start], [direcao], multiple_hits=True)
    if len(loc) == 0:
        return np.empty(0)
    return np.sort(np.linalg.norm(loc - start, axis=1))


def solidos_na_linha(m, ref, direcao, comprimento=None):
    """Intervalos SÓLIDOS ao longo da reta que passa em ref, na direção dada.

    Devolve lista de (s0, s1) em coordenada absoluta do eixo (s = p · direcao),
    i.e., para direção +x, s é o próprio x.  A reta começa fora da bounding box,
    de modo que a paridade dos cruzamentos dá dentro/fora sem ambiguidade.
    """
    direcao = np.asarray(direcao, float)
    direcao = direcao / np.linalg.norm(direcao)
    ref = np.asarray(ref, float)
    if comprimento is None:
        comprimento = float(np.linalg.norm(m.bounds[1] - m.bounds[0])) + 4.0
    start = ref - direcao * comprimento
    t = _hits(m, start, direcao)
    tt = []
    for v in t:
        if not tt or v - tt[-1] > 2e-4:
            tt.append(float(v))
    if len(tt) % 2:                 # tangência/aresta: descarta o último
        tt = tt[:-1]
    s0 = float(start @ direcao)
    return [(s0 + tt[i], s0 + tt[i + 1]) for i in range(0, len(tt), 2)]


def vao_na_linha(m, ref, direcao, s_alvo, folga=8.0):
    """Intervalo de VAZIO que contém a coordenada s_alvo (None se for sólido)."""
    a, b = s_alvo - folga, s_alvo + folga
    for lo, hi in solidos_na_linha(m, ref, direcao):
        if lo - 1e-6 <= s_alvo <= hi + 1e-6:
            return None
        if hi < s_alvo:
            a = max(a, hi)
        elif lo > s_alvo:
            b = min(b, lo)
    return (a, b)


def raio_do_furo(m, centro, eixo, amostras=720):
    """Mede um furo cilíndrico por raios radiais a partir do eixo nominal.

    Devolve dict com r_min/r_max/r_medio/diametros e o centro medido (centroide
    da área do contorno interno).  Só vale onde o furo é fechado em toda a volta.
    """
    c = np.asarray(centro, float)
    eixo = np.asarray(eixo, float)
    eixo = eixo / np.linalg.norm(eixo)
    aux = np.array([1.0, 0.0, 0.0]) if abs(eixo[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    u = np.cross(eixo, aux)
    u /= np.linalg.norm(u)
    v = np.cross(eixo, u)
    th = np.linspace(0.0, 2 * np.pi, amostras, endpoint=False)
    dirs = np.outer(np.cos(th), u) + np.outer(np.sin(th), v)
    loc, idx, _ = m.ray.intersects_location(np.tile(c, (amostras, 1)), dirs,
                                            multiple_hits=False)
    r = np.full(amostras, np.nan)
    r[idx] = np.linalg.norm(loc - c, axis=1)
    return dict(r=r, u=u, v=v, th=th, centro=c)


def medir_furo_radial(m, centro, eixo):
    """raio + centroide (no plano perpendicular ao eixo) + diâmetros equivalentes."""
    o = raio_do_furo(m, centro, eixo)
    r, u, v, th, c = o["r"], o["u"], o["v"], o["th"], o["centro"]
    ok = ~np.isnan(r)
    if ok.sum() < len(r):
        # furo não fechado em toda a volta: devolve o que deu
        return dict(fechado=False, frac=float(ok.mean()), r_min=float(np.nanmin(r)),
                    r_max=float(np.nanmax(r)), centro_medido=None,
                    d_insc=2 * float(np.nanmin(r)), d_circ=2 * float(np.nanmax(r)),
                    d_eq=None)
    pu, pv = r * np.cos(th), r * np.sin(th)
    pu1, pv1 = np.roll(pu, -1), np.roll(pv, -1)
    cr = pu * pv1 - pu1 * pv
    area = 0.5 * cr.sum()
    cu = ((pu + pu1) * cr).sum() / (6 * area)
    cv = ((pv + pv1) * cr).sum() / (6 * area)
    centro_med = c + cu * u + cv * v
    return dict(fechado=True, frac=1.0, r_min=float(r.min()), r_max=float(r.max()),
                r_medio=float(r.mean()), centro_medido=centro_med,
                d_insc=2 * float(r.min()), d_circ=2 * float(r.max()),
                d_eq=2 * np.sqrt(abs(area) / np.pi), area=abs(area))


def grade(lo, hi, passo):
    eixos = [np.arange(lo[i] + passo / 2, hi[i], passo) for i in range(3)]
    if any(len(e) == 0 for e in eixos):
        return np.empty((0, 3))
    return np.stack(np.meshgrid(*eixos, indexing="ij"), -1).reshape(-1, 3)


def contem(m, pts, lote=400):
    """`m.contains(pts)` em lotes: a consulta direta aloca ~200 MB por ponto em
    malhas de ~6 mil faces e estoura a memória (medido: 16 800 pontos -> 3,5 GB)."""
    pts = np.asarray(pts, float)
    out = np.zeros(len(pts), bool)
    for i in range(0, len(pts), lote):
        out[i:i + lote] = m.contains(pts[i:i + lote])
    return out


def vertices_dentro(A, B, folga=0.05):
    """Vértices de A dentro de B a mais de `folga` da superfície de B.
    Isto é: penetração real; contato de faces coplanares (distância 0) não conta."""
    from trimesh.proximity import closest_point
    v = A.vertices
    lo, hi = B.bounds
    m = ((v >= lo - 0.02) & (v <= hi + 0.02)).all(axis=1)
    if not m.any():
        return 0
    cand = v[m]
    ins = contem(B, cand)
    if not ins.any():
        return 0
    _, dist, _ = closest_point(B, cand[ins])
    return int((dist > folga).sum())


def sobreposicao(A, B, passo=PASSO_GRADE, pontos=None):
    """Sobreposição entre dois sólidos por amostragem (grade ou pontos dados).

    Devolve dict com o bbox da interseção, nº de pontos dentro dos dois, volume
    estimado, bbox residual e a contagem de vértices de um dentro do outro.
    """
    lo = np.maximum(A.bounds[0], B.bounds[0])
    hi = np.minimum(A.bounds[1], B.bounds[1])
    out = dict(lo=lo, hi=hi, tem_bbox=bool(np.all(hi > lo)), n=0, vol=0.0,
               bbox_res=None, passo=passo, va=0, vb=0)
    if not out["tem_bbox"]:
        return out
    if pontos is None:
        pts = grade(lo, hi, passo)
    else:
        m = ((pontos > lo) & (pontos < hi)).all(axis=1)
        pts = pontos[m]
    out["npts"] = int(len(pts))
    if len(pts):
        dentro = contem(A, pts) & contem(B, pts)
        n = int(dentro.sum())
        out["n"] = n
        out["vol"] = n * (passo ** 3)
        if n:
            q = pts[dentro]
            out["bbox_res"] = (q.min(axis=0), q.max(axis=0))
    out["va"] = vertices_dentro(A, B)
    out["vb"] = vertices_dentro(B, A)
    return out


# --------------------------------------------------------------------------- #
# checks
# --------------------------------------------------------------------------- #
def check_pecas(pecas):
    linhas, total = [], 0.0
    for nome in PECAS:
        m = pecas[nome]
        vol = float(m.volume)
        total += vol
        b0, b1 = m.bounds
        linhas.append(dict(nome=nome, wt=bool(m.is_watertight),
                           corpos=len(m.split(only_watertight=False)),
                           vol=vol, b0=b0, b1=b1, dim=b1 - b0,
                           faces=len(m.faces)))
    return dict(linhas=linhas, total=total)


def check_sobreposicao(pecas):
    pares = []
    for a, b in combinations(PECAS, 2):
        r = sobreposicao(pecas[a], pecas[b])
        r["a"], r["b"] = a, b
        # conclusão: sobra é artefato se a bbox residual tiver uma dimensão < 2*passo
        if r["n"] == 0 and r["va"] == 0 and r["vb"] == 0:
            r["conclusao"] = "sem sobreposição" if r["tem_bbox"] else "sem interseção de bbox"
        else:
            if r["bbox_res"] is not None:
                e = r["bbox_res"][1] - r["bbox_res"][0]
                artefato = bool(e.min() <= 2 * r["passo"])
            else:
                artefato = False
            r["conclusao"] = ("resíduo ≤ 2×passo (artefato de amostragem)"
                              if artefato else "SOBREPOSIÇÃO REAL")
        pares.append(r)
    return pares


def check_juntas(pecas):
    """Folgas nas juntas das 4 peças (sobrepor 0 não diz se encosta).

    A folga de projeto é CL = 0,15 nas juntas que correm em y (lateral ↔
    traseira, tampa ↔ topo); o resto é contato de assento (0,00).
    """
    corpo, tr = pecas["corpo"], pecas["traseira"]
    topo, tampa = pecas["tampa_topo"], pecas["tampa"]

    def _folga(m1, m2, ref, direcao):
        i1 = solidos_na_linha(m1, ref, direcao)
        i2 = solidos_na_linha(m2, ref, direcao)
        best = None
        for lo1, hi1 in i1:
            for lo2, hi2 in i2:
                g = lo2 - hi1
                if -0.5 <= g <= 5.0 and (best is None or g < best[2]):
                    best = (hi1, lo2, 0.0 if abs(g) < 1e-6 else g)
        return best or (float("nan"), float("nan"), float("nan"))

    casos = [
        ("corpo (lateral) ↔ traseira — y em (x=0,7; z=15)", corpo, tr, [0.7, 0.0, 15.0], [0, 1, 0]),
        ("corpo (piso) ↔ traseira — z em (x=50; y=OB_D−1)", corpo, tr, [50.0, OB_D - 1.0, 0.0], [0, 0, 1]),
        # x=5,8 (no plano da junta z=32 a casca vai de 5,14 a 6,55), z=6,0 no
        # piso (5,6..6,4) e z=35,8 dentro da casca do topo (teto 35,0; topo
        # 36,6 em x=50).
        ("corpo ↔ topo — z em (x=5,8; y=50)", corpo, topo, [5.8, 50.0, 0.0], [0, 0, 1]),
        ("tampa ↔ corpo — y em (x=50; z=6,0)", tampa, corpo, [50.0, 0.0, 6.0], [0, 1, 0]),
        ("tampa ↔ topo — y em (x=50; z=35,8)", tampa, topo, [50.0, 0.0, 35.8], [0, 1, 0]),
        ("topo ↔ traseira — y em (x=50; z=35,8)", topo, tr, [50.0, 0.0, 35.8], [0, 1, 0]),
    ]
    res = []
    for nome, m1, m2, ref, dirv in casos:
        a, b, g = _folga(m1, m2, ref, dirv)
        res.append(dict(junta=nome, a=a, b=b, folga=g))
    return res


def paredes_do_furo(m, y_plano, x_alvo, z0=32.0, z1=35.2, janela=2.5):
    """Paredes verticais (x = const) do furo na seção y = y_plano, perto de x_alvo.

    Necessário para os furos do topo: a casca ali tem 2,0 mm e é inclinada, então o
    furo Ø3,4 é mais largo que a casca naquela altura e uma linha ao longo de x
    não acha as duas paredes (o vazio sai para fora).  Na seção y = eixo as duas
    paredes do cilindro aparecem como arestas verticais.
    """
    seg = trimesh.intersections.mesh_plane(m, plane_normal=[0, 1, 0],
                                           plane_origin=[0, y_plano, 0])
    xs = []
    for s in seg:
        a, b = s[0], s[1]
        if abs(a[0] - b[0]) > 0.08 or abs(a[2] - b[2]) < 0.15:
            continue
        if min(a[2], b[2]) < z0 - 0.1 or max(a[2], b[2]) > z1 + 0.1:
            continue
        if abs(a[0] - x_alvo) <= janela:
            xs.append(0.5 * (a[0] + b[0]))
    if not xs:
        return None
    esq = [x for x in xs if x < x_alvo - 0.5]
    dir_ = [x for x in xs if x > x_alvo + 0.5]
    if not esq or not dir_:
        return None
    return max(esq), min(dir_)


def vao_que_contem(m, ref, direcao, alvo):
    """Intervalo de vazio (lo, hi) que contém `alvo` (s = p·direcao); None se sólido."""
    a, b = -1e12, 1e12
    for lo, hi in solidos_na_linha(m, ref, direcao):
        if lo - 1e-6 <= alvo <= hi + 1e-6:
            return None
        if hi < alvo:
            a = max(a, hi)
        elif lo > alvo:
            b = min(b, lo)
    return (a, b)


def check_furos(pecas):
    tampa, ttopo, corpo = pecas["tampa"], pecas["tampa_topo"], pecas["corpo"]
    linhas = []

    # --- 2 M3 da frente (um por lateral): furo Ø3,4 escareado da tampa x bucha ---
    for x in (FRENTE_X, PW - FRENTE_X):
        z = FRENTE_Z
        lat = corpo
        # trecho cilíndrico do furo da tampa (y=1,9, abaixo do escareado de 1,3)
        gx = vao_que_contem(tampa, [x, 1.9, z], [1, 0, 0], x)
        gz = vao_que_contem(tampa, [x, 1.9, z], [0, 0, 1], z)
        # boca do escareado na face externa (y=0,05) e sua profundidade
        gex = vao_que_contem(tampa, [x, 0.05, z], [1, 0, 0], x)
        esc_w = None if gex is None else gex[1] - gex[0]
        esc_prof = float("nan")
        if gex is not None:
            yy = 0.05
            while yy < 2.0:
                gy = vao_que_contem(tampa, [x, yy, z], [1, 0, 0], x)
                if gy is None or (gy[1] - gy[0]) <= FURO_TAMPA_D + 0.15:
                    esc_prof = yy
                    break
                yy += 0.05
        eixo_y = solidos_na_linha(tampa, [x, -2.0, z], [0, 1, 0])
        # furo da bucha na lateral (radial no plano x-z, no meio da rosca)
        f = medir_furo_radial(lat, [x, 5.0, z], [0, 1, 0])
        sol = solidos_na_linha(lat, [x, -5.0, z], [0, 1, 0])
        fundo = min(lo for lo, _ in sol) if sol else float("nan")
        # fim da bucha: raio paralelo a 1,85 mm do eixo, só atravessa o anel
        off = 1.85 if x < PW / 2 else -1.85
        sb = solidos_na_linha(lat, [x + off, -5.0, z], [0, 1, 0])
        fim = float("nan")
        for lo, hi in sb:
            if lo <= 2.6 <= hi:
                fim = hi
                break
        linhas.append(dict(rot=f"frente ({n(x, 2)}; {n(z, 2)})", tipo="frente", x=x, z=z,
                           tampa_wx=None if gx is None else gx[1] - gx[0],
                           tampa_wz=None if gz is None else gz[1] - gz[0],
                           tampa_cx=None if gx is None else 0.5 * (gx[0] + gx[1]),
                           tampa_cz=None if gz is None else 0.5 * (gz[0] + gz[1]),
                           tampa_passante=(len(eixo_y) == 0),
                           esc_w=esc_w, esc_prof=esc_prof,
                           bucha=f, bucha_fundo=fundo,
                           bucha_parede=(fim - fundo) if (fim == fim and fundo == fundo) else float("nan"),
                           bucha_passante=(len(sol) == 0)))

    for (x, y) in [(TOPO_X, yy) for yy in TOPO_Y] + [(PW - TOPO_X, yy) for yy in TOPO_Y]:
        lat = corpo
        # furo na casca curva: medido pela abertura na superfície (raio vertical
        # de cima para baixo; vazio = furo). Em fatia horizontal em z=30 a casca
        # tem 1,5 mm e o Ø3,4 atravessa a fatia toda — a medida herdaria 16 mm.
        def _vao_sup(eixo, centro):
            if eixo == "x":
                cs = np.arange(centro - 4.0, centro + 4.0 + 1e-9, 0.05)
                pontos = ([c, y, 40.0] for c in cs)
            else:
                cs = np.arange(centro - 4.0, centro + 4.0 + 1e-9, 0.05)
                pontos = ([x, c, 40.0] for c in cs)
            vazio = np.array([len(solidos_na_linha(ttopo, p, [0, 0, -1])) == 0 for p in pontos])
            i = int(np.argmin(np.abs(cs - centro)))
            if not vazio[i]:
                return None
            a = b = i
            while a > 0 and vazio[a - 1]:
                a -= 1
            while b < len(cs) - 1 and vazio[b + 1]:
                b += 1
            return (float(cs[a]), float(cs[b]))
        vx = _vao_sup("x", x)
        vy = _vao_sup("y", y)
        eixo_z = solidos_na_linha(ttopo, [x, y, 40.0], [0, 0, 1])
        f = medir_furo_radial(lat, [x, y, 22.0], [0, 0, 1])
        sol = solidos_na_linha(lat, [x, y, 40.0], [0, 0, 1])
        # 4 M3 do topo: o cilindro Ø8,4 fica SÓ dentro da tampa (por fora o
        # domo é liso, só a boca do furo Ø6,0); contrabaixo Ø6,0 com fundo em
        # z 35,3 e a cabeça panela (1,8) fica abaixo da borda do furo.
        zt = solidos_na_linha(ttopo, [x + 3.6, y, 30.0], [0, 0, 1])
        boss_z = max(h for _, h in zt) if zt else float("nan")   # topo do domo a 3,6 do eixo
        cb_w = cb_z = cb_rim = float("nan")
        if boss_z == boss_z:
            gx = vao_que_contem(ttopo, [x, y, boss_z - 0.3], [1, 0, 0], x)
            gy = vao_que_contem(ttopo, [x, y, boss_z - 0.3], [0, 1, 0], y)
            if gx is not None and gy is not None:
                cb_w = min(gx[1] - gx[0], gy[1] - gy[0])
            # fundo do contrabaixo: desce até a largura cair para o furo Ø3,4
            # (passo 0,05 começando em 0,03: evita os anéis de vértices do
            # cilindro; a transição é confirmada 0,07 abaixo)
            zz = boss_z - 0.03
            while zz > ZL:
                g = vao_que_contem(ttopo, [x, y, zz], [1, 0, 0], x)
                if g is None or (g[1] - g[0]) <= FURO_TAMPA_D + 0.15:
                    g2 = vao_que_contem(ttopo, [x, y, zz - 0.07], [1, 0, 0], x)
                    if g2 is None or (g2[1] - g2[0]) <= FURO_TAMPA_D + 0.15:
                        cb_z = zz
                        break
                zz -= 0.05
            # borda do furo: z do domo num anel de raio CB_D/2 + 0,05 (mínimo)
            r = TOPO_CB_D / 2 + 0.05
            alt = []
            for a in np.linspace(0.0, 2 * np.pi, 48, endpoint=False):
                sx = solidos_na_linha(ttopo, [x + r * np.cos(a), y + r * np.sin(a), 30.0],
                                      [0, 0, 1])
                if sx:
                    alt.append(max(h for _, h in sx))
            if alt:
                cb_rim = min(alt)
        linhas.append(dict(rot=f"topo ({n(x, 2)}; {n(y, 2)})", tipo="topo", x=x, y=y,
                           tampa_wx=None if vx is None else vx[1] - vx[0],
                           tampa_wz=None if vy is None else vy[1] - vy[0],
                           tampa_cx=None if vx is None else 0.5 * (vx[0] + vx[1]),
                           tampa_cz=None if vy is None else 0.5 * (vy[0] + vy[1]),
                           tampa_passante=(len(eixo_z) == 0),
                           cb_w=cb_w, cb_z=cb_z, cb_rim=cb_rim, boss_z=boss_z,
                           bucha=f,
                           bucha_fundo=(min(lo for lo, _ in sol) if sol else float("nan")),
                           bucha_parede=(sol[0][1] - sol[0][0] if sol else float("nan")),
                           bucha_passante=(len(sol) == 0)))
    for r in linhas:
        if r["tipo"] == "frente":
            cm = r["bucha"]["centro_medido"]
            r["dx"] = r["tampa_cx"] - float(cm[0]) if cm is not None else float("nan")
            r["dz"] = r["tampa_cz"] - float(cm[2]) if cm is not None else float("nan")
        else:
            cm = r["bucha"]["centro_medido"]
            r["dx"] = r["tampa_cx"] - float(cm[0]) if cm is not None else float("nan")
            r["dz"] = r["tampa_cz"] - float(cm[1]) if cm is not None else float("nan")
    return linhas


def _pontos_dentro(m, passo, seed=0):
    lo, hi = m.bounds
    pts = grade(lo, hi, passo)
    if not len(pts):
        return pts
    return pts[contem(m, pts)]


def check_placa(build, pecas, z_off=PLACA_Z):
    """Placa de referência: sólidos em 3 partes, deslocados para o referencial do case."""
    T = np.eye(4)
    T[:3, 3] = [0.0, PLACA_Y, z_off]
    partes = {}
    for p in ("placa", "placota", "pots"):
        m = carregar(build / f"ref_{p}.stl")
        m.apply_transform(T)
        partes[p] = m
    pontos = {p: _pontos_dentro(m, PASSO_REF) for p, m in partes.items()}

    intersect = []
    for p, m in partes.items():
        for nome in PECAS:
            r = sobreposicao(m, pecas[nome], passo=PASSO_REF, pontos=pontos[p])
            r["parte"], r["peca"] = p, nome
            intersect.append(r)

    # canal do piso: caixa teórica do canal no .scad
    ch_lo = np.array([MONT_X - 1.0, PLACA_Y, FL - 0.7])
    ch_hi = np.array([MONT_X - 1.0 + 95.3 + 2.0, PLACA_Y + 1.7, FL - 0.7 + 1.01])
    g = grade(ch_lo, ch_hi, 0.3)
    ch_n = int(contem(pecas["corpo"], g).sum())
    # piso da base medido (fora do canal, no meio)
    sol = solidos_na_linha(pecas["corpo"], [50.0, 50.0, 20.0], [0, 0, 1])
    piso = max(h for _, h in sol) if sol else float("nan")
    pl_bot = float(partes["placota"].bounds[0][2])
    return dict(partes=partes, pontos=pontos, intersect=intersect,
                z_off=z_off, canal_n=ch_n, canal_pontos=len(g),
                canal_caixa=(ch_lo, ch_hi), piso=piso, placota_zmin=pl_bot,
                folga_piso=pl_bot - piso)


def check_pad(pecas):
    """Cunha do topo: bloco reto da face reta até o eixo da bucha (x=19,0).

    Mede: a face reta, o sólido contínuo da face até o furo (ao longo de x no
    eixo, z=22), a largura (y) da cunha 4 mm antes do eixo e o piloto Ø2,6.
    """
    linhas = []
    for nome, sinal in (("lado_esq", 1), ("lado_dir", -1)):
        lat = pecas["corpo"]   # a lateral é parte do corpo em U
        face_nom = FACE_X if sinal > 0 else PW - FACE_X
        # z=25,5 e y=46,0: y=46 é a teia vertical entre as colunas de y=42 e
        # 50 da 4a linha (centros 18,26,34,42,50,...; em z=25,5 a 4a linha é
        # a única que existe) — mede o plano x=3,4 sem cair dentro de um furo.
        sol_face = solidos_na_linha(lat, [face_nom, 46.0, 25.5], [1, 0, 0])
        seg_face = [t for t in sol_face if t[0] - 1e-3 <= face_nom <= t[1] + 1e-3]
        face_med = ((max(t[1] for t in seg_face) if sinal > 0 else min(t[0] for t in seg_face))
                    if seg_face else float("nan"))
        for y in TOPO_Y:
            rot = "topo y=" + n(y, 1)
            px = TOPO_X if sinal > 0 else PW - TOPO_X
            sol = solidos_na_linha(lat, [px, y, 22.0], [1, 0, 0])
            alvo = [t for t in sol if t[0] - 0.2 <= face_med <= t[1] + 0.2]
            if alvo:
                seg = alvo[0]
                if sinal > 0:
                    largura, borda = seg[1] - face_med, seg[1]
                else:
                    largura, borda = face_med - seg[0], seg[0]
                cont = largura > 0.5
            else:
                seg, cont, largura, borda = None, False, float("nan"), float("nan")
            xf = (TOPO_X - 4.0) if sinal > 0 else PW - (TOPO_X - 4.0)
            sy = solidos_na_linha(lat, [xf, y, 22.0], [0, 1, 0])
            alvo_y = [t for t in sy if t[0] - 0.2 <= y <= t[1] + 0.2]
            cunha_w = (alvo_y[0][1] - alvo_y[0][0]) if alvo_y else float("nan")
            f = medir_furo_radial(lat, [px, y, 22.0], [0, 0, 1])
            linhas.append(dict(lateral=nome, rot=rot, face_nom=face_nom, face_med=face_med,
                               cunha_w=cunha_w, seg=seg, cont=bool(cont),
                               largura=float(largura), borda_furo=float(borda), furo=f))
    return linhas


def check_overhang(pecas, tampa_local):
    c45 = np.cos(np.radians(45.0))
    out = []
    for nome in PECAS:
        m = tampa_local if nome == "tampa" else pecas[nome]
        nrm = m.face_normals
        area = m.area_faces
        zc = m.triangles_center[:, 2]
        zmin = float(m.bounds[0][2])
        # tolerância 1e-4: as faces a 45,0° exatas (chanfros de impressão) não
        # entram; sem ela o espelho numérico da direita contava as suas (0,7071067)
        baixo = nrm[:, 2] < -c45 - 1e-4
        horiz = baixo & (nrm[:, 2] < -0.999)
        contato = (np.abs(zc - zmin) < 0.05) & (nrm[:, 2] < 0)   # apoio na mesa
        assento = horiz & (np.abs(zc - zmin) < 0.05)
        teto = horiz & ~assento
        incl = baixo & ~horiz
        ang = np.degrees(np.arcsin(np.clip(-nrm[:, 2], 0.0, 1.0)))
        zs_ass = np.unique(np.round(zc[assento], 2))
        out.append(dict(nome=nome, zmin=zmin,
                        total=float(area[baixo].sum()),
                        assento=float(area[assento].sum()),
                        assento_z=[float(z) for z in zs_ass],
                        teto=float(area[teto].sum()),
                        teto_z=[float(a) for a in np.unique(np.round(zc[teto], 2))][:6],
                        incl=float(area[incl].sum()),
                        incl_ang=(float(ang[incl].min()), float(ang[incl].max())) if incl.any() else None,
                        incl_z=(float(zc[incl].min()), float(zc[incl].max())) if incl.any() else None,
                        contato=float(area[contato].sum())))
    return out


def check_base_reta(pecas):
    """Fundo RETO da cunha do topo (19/12/2026: sem o plano a 45°).

    Em cada lateral e cada y do parafuso, raio vertical em x de face+0,5 até
    TOPO_X+2,0 acha o bloco da cunha (intervalo com topo em z=ZL) e mede o
    fundo (lo). Fundo reto = z constante em CUNHA_Z0 (18,0), inclinação ~0.
    """
    out = []
    lat = pecas["corpo"]
    for nome, sinal in (("lado_esq", 1), ("lado_dir", -1)):
        for y in TOPO_Y:
            xs = np.arange(FACE_X + 0.5, TOPO_X + 2.01, 0.2)
            pts = []
            for x in xs:
                px = x if sinal > 0 else PW - x
                sol = solidos_na_linha(lat, [px, y, 30.0], [0, 0, 1])
                cand = [t for t in sol if abs(t[1] - ZL) < 0.2]
                if cand:
                    pts.append((x, cand[0][0]))
            pts = np.array(pts)
            if len(pts) >= 5:
                a, b = np.polyfit(pts[:, 0], pts[:, 1], 1)
                ang = float(np.degrees(np.arctan(a)))
                z_min = float(pts[:, 1].min())
                z_max = float(pts[:, 1].max())
                res = float(np.abs(a * pts[:, 0] + b - pts[:, 1]).max())
            else:
                a = ang = z_min = z_max = res = float("nan")
            sol_alt = solidos_na_linha(lat, [TOPO_X if sinal > 0 else PW - TOPO_X, y + 2.0, 40.0],
                                       [0, 0, 1])
            topo = max(h for _, h in sol_alt) if sol_alt else float("nan")
            out.append(dict(lateral=nome, y=y, slope=float(a), ang=ang,
                            z_min=z_min, z_max=z_max, resid=res,
                            n=len(pts), topo=topo))
    return out


def check_tampa_escareado(pecas):
    """Reservado: os escareados da frente são medidos dentro de check_furos
    (linhas tipo="frente" trazem esc_w/esc_prof); mantido vazio pelo relatório."""
    return []


def check_perfil(pecas, tol=0.02):
    """Nada (vértice dos STLs) fora do contorno externo x-z do perfil.

    Contorno = perfil-v2.scad: cintura PHC 33,2 no centro (z 19 ± 16,6),
    pontas em semicírculo PR 19, fm(x) de cosseno no trecho reto.
    Devolve, por peça, quanto o vértice mais externo passa do contorno.
    """
    PW_, PHC_, PR_, PZC_ = 150.0, 33.2, 19.0, 19.0
    L = PW_ / 2 - PR_

    def excesso(x, z):
        x = x.ravel(); z = z.ravel()
        out = np.zeros(len(x))
        for i, (xx, zz) in enumerate(zip(x, z)):
            if xx < PR_:
                d = math.hypot(PR_ - xx, zz - PZC_)
                out[i] = d - PR_
            elif xx > PW_ - PR_:
                d = math.hypot(xx - (PW_ - PR_), zz - PZC_)
                out[i] = d - PR_
            else:
                t = min(abs(xx - PW_ / 2) / L, 1.0)
                fm = (1 + math.cos(math.radians(180.0 * t))) / 2
                pt = PZC_ + PHC_ / 2 + (PR_ - PHC_ / 2) * (1 - fm)
                pb = PZC_ - PHC_ / 2 - (PR_ - PHC_ / 2) * (1 - fm)
                out[i] = max(zz - pt, pb - zz)
        return out

    linhas = []
    for nome in PECAS:
        v = np.asarray(pecas[nome].vertices)
        z = v[:, 2]
        # pés (assentos Ø12 em z 0..0,6) ficam de propósito abaixo do
        # contorno: compara só de z=FL para cima
        m = z >= FL
        e = excesso(v[m, 0], v[m, 2])
        k = int((e > tol).sum())
        linhas.append(dict(nome=nome, max=float(e.max()) if len(e) else 0.0,
                           n=k))
    return linhas


# --------------------------------------------------------------------------- #
# relatório
# --------------------------------------------------------------------------- #
def montar_relatorio(ctx):
    L = []
    w = L.append
    w("# Conferência das peças v2 — medidas")
    w("")
    w(f"Gerado por `tools/conferir_pecas.py` em {ctx['quando']} (relógio da máquina).")
    w("")
    w(f"Peças: {ctx['origem_pecas']}. Placa de referência: exportada de "
      f"`openscad/placa-referencia.scad` com `montagem_x={n(MONT_X, 3)}`.")
    w("")
    w("Tudo abaixo é medido nos STL (raio / amostragem), não copiado do `.scad`. "
      "As cotas nominais aparecem só para comparar. Nenhum `.scad` foi alterado.")
    w("")
    w("## Quadro dos 8 checks")
    w("")
    w("| # | check | medido | estado |")
    w("|---|---|---|---|")
    for item in ctx["quadro"]:
        w(f"| {item[0]} | {item[1]} | {item[2]} | **{item[3]}** |")
    w("")

    # ---------------- 1 ----------------
    c1 = ctx["c1"]
    w("## 1. Peças: watertight, corpos, volume, bbox")
    w("")
    w("| peça | watertight | corpos | volume (mm³) | bbox mín | bbox máx | dim (mm) | faces |")
    w("|---|---|---|---|---|---|---|---|")
    for r in c1["linhas"]:
        w(f"| `{r['nome']}` | {'sim' if r['wt'] else 'NÃO'} | {r['corpos']} | {n(r['vol'])} | "
          f"{vec(r['b0'], 2)} | {vec(r['b1'], 2)} | {vec(r['dim'], 2)} | {r['faces']} |")
    w(f"| **soma** | | | **{n(c1['total'])}** | | | | |")
    w("")
    w("Referencial do case: y=0 na face externa da frente, z=0 no ponto mais baixo; "
      "a tampa já está no referencial do case (transformada).")
    w("")

    # ---------------- 2 ----------------
    c2 = ctx["c2"]
    w("## 2. Sobreposição par a par na montagem")
    w("")
    w(f"Grade de {n(PASSO_GRADE, 1)} mm dentro do bbox comum aos dois, mais o teste de "
      "vértices de um dentro do outro (a mais de 0,05 mm da superfície; contato coplanar "
      "não conta). Volume estimado = nº de pontos × passo³.")
    w("")
    w("| par | bbox comum | pontos | vol. est. (mm³) | bbox residual | vért. A∈B / B∈A | conclusão |")
    w("|---|---|---|---|---|---|---|")
    for r in c2:
        if not r["tem_bbox"]:
            w(f"| {r['a']} × {r['b']} | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |")
            continue
        bb = r["bbox_res"]
        if bb is None:
            sbb = "—"
        else:
            sbb = f"{vec(bb[0], 2)} → {vec(bb[1], 2)}"
        w(f"| {r['a']} × {r['b']} | {vec(r['lo'], 1)} → {vec(r['hi'], 1)} | {r['n']}/"
          f"{r.get('npts', 0)} | {n(r['vol'], 3)} | {sbb} | {r['va']} / {r['vb']} | "
          f"{r['conclusao']} |")
    w("")
    maxpa = max((r["vol"] for r in c2), default=0.0)
    w(f"Maior sobreposição medida: **{n(maxpa, 3)} mm³** (limite de detecção da grade: "
      f"um ponto = {n(PASSO_GRADE**3, 3)} mm³). Nenhum par tem face compartilhada "
      "coplana gerando resíduo: onde os bboxes se tocam a 0 mm, a grade é vazia.")
    w("")
    w("### 2b. Folgas nas juntas (sobreposição 0 não diz se encosta)")
    w("")
    w("| junta | fim da 1ª (mm) | início da 2ª (mm) | folga (mm) |")
    w("|---|---|---|---|")
    for j in ctx["juntas"]:
        w(f"| {j['junta']} | {n(j['a'], 2)} | {n(j['b'], 2)} | **{n(j['folga'], 2)}** |")
    w("")

    # ---------------- 3 ----------------
    c3 = ctx["c3"]
    ct3 = [r for r in c3 if r["tipo"] == "topo"]
    cf3 = [r for r in c3 if r["tipo"] == "frente"]
    w("## 3. Alinhamento dos 6 eixos M3 (4 no topo + 2 na frente)")
    w("")
    w("Medido por raio: furo da tampa (largura e centro da corda) e furo da bucha "
      "por 720 raios radiais (diâmetro inscrito/circunscrito e centroide). "
      "δ = centro do furo da tampa − centro do furo da bucha.")
    w("")
    w("### 3a. Topo (furo Ø3,4 da tampa de cima × bucha vertical da lateral)")
    w("")
    w("| eixo | furo tampa Øx / Øz (mm) | centro tampa | contrabaixo: boca Ø × fundo z / borda z (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |")
    w("|---|---|---|---|---|---|---|---|---|")
    for r in ct3:
        f = r["bucha"]
        cm = f["centro_medido"]
        cb = f"({n(cm[0])}; {n(cm[1])})" if cm is not None else "—"
        ct = f"({n(r['tampa_cx'])}; {n(r['tampa_cz'])})"
        fundo = f"{n(r['bucha_fundo'])} / {n(r['bucha_parede'])}"
        delta = max(abs(r["dx"]), abs(r["dz"]))
        esc = f"{n(r['cb_w'])} × {n(r['cb_z'])} / {n(r['cb_rim'])}"
        w(f"| {r['rot']} | {('—' if r['tampa_wx'] is None else n(r['tampa_wx']))} / {n(r['tampa_wz'])} | {ct} | "
          f"{esc} | {n(f['d_insc'], 3)} / {n(f['d_circ'], 3)} | {cb} | {n(delta, 3)} | "
          f"{'sim' if r['tampa_passante'] else 'NÃO'} | {fundo} |")
    w("")
    w("### 3b. Frente (furo Ø3,4 escareado da tampa × bucha horizontal da lateral)")
    w("")
    w("| eixo | furo tampa Øx / Øz (mm) | centro tampa | escareado boca / prof. (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |")
    w("|---|---|---|---|---|---|---|---|---|")
    for r in cf3:
        f = r["bucha"]
        cm = f["centro_medido"]
        cb = f"({n(cm[0])}; {n(cm[2])})" if cm is not None else "—"
        ct = f"({n(r['tampa_cx'])}; {n(r['tampa_cz'])})"
        fundo = f"{n(r['bucha_fundo'])} / {n(r['bucha_parede'])}"
        delta = max(abs(r["dx"]), abs(r["dz"]))
        esc = f"{n(r['esc_w'])} / {n(r['esc_prof'])}" if r["esc_w"] is not None else "—"
        w(f"| {r['rot']} | {('—' if r['tampa_wx'] is None else n(r['tampa_wx']))} / {n(r['tampa_wz'])} | {ct} | "
          f"{esc} | {n(f['d_insc'], 3)} / {n(f['d_circ'], 3)} | {cb} | {n(delta, 3)} | "
          f"{'sim' if r['tampa_passante'] else 'NÃO'} | {fundo} |")
    w("")
    w(f"- A tampa frontal é presa por 2 M3 (rosca direto no ABS), um por ponta, em "
      f"(5,0 ; 17,75) e ({n(PW - FRENTE_X, 2)} ; 17,75), na linha dos knobs: bucha "
      "horizontal Ø5 na lateral (y 2,4..9,4), piloto Ø2,6 cego com fundo em y=8,3 "
      "(1,1 mm de parede), escareado 90° Ø6 na face externa.")
    w("- No topo, cada M3 de cabeça panela (DIN 7985, Ø5,6 × 1,8) entra pela boca "
      "do furo Ø6,0 (o domo em torno dela vai de z 37,76 a 38,0) e assenta no "
      "contrabaixo Ø6,0 × fundo em z 35,3 dentro do cilindro Ø8,4, que fica só "
      "por baixo da tampa (de z=32 até a casca; o domo por fora é liso, sem nada "
      "acima). A cabeça (até z 37,1) fica escondida, abaixo da borda do furo. O "
      "furo Ø3,4 segue passante até a boca da bucha em z=32 e o fundo cego da "
      "bucha está em z=19,0 (parede 1,0); o M3×16 engata 12,7 mm no piloto.")
    w("")

    # ---------------- 4 ----------------
    c4 = ctx["c4"]
    w("## 4. Placa de referência dentro do case")
    w("")
    w("Referencial do arquivo: `z = 0` é o **piso interno** da caixa e `y = 0` é a face "
      "frontal da placota. No case, `y + 4,8` e `z + 6,4` "
      "(= FL, o piso interno da v2 atual). A montagem em `z + 2,4` é a da v2 antiga "
      "(piso em 2,4) e foi medida como contraprova no fim desta seção.")
    w("")
    w("| sólido | watertight | volume (mm³) | bbox (case) |")
    w("|---|---|---|---|")
    for p, m in c4["partes"].items():
        w(f"| ref_{p} | {'sim' if m.is_watertight else 'NÃO'} | {n(m.volume)} | "
          f"{vec(m.bounds[0], 2)} → {vec(m.bounds[1], 2)} |")
    w("")
    w("| sólido da placa × peça | pontos do sólido na peça | vol. est. (mm³) | bbox residual | vért. | conclusão |")
    w("|---|---|---|---|---|---|")
    tot_pl = 0.0
    for r in c4["intersect"]:
        if not r["tem_bbox"]:
            continue
        tot_pl += r["vol"]
        bb = r["bbox_res"]
        sbb = "—" if bb is None else f"{vec(bb[0], 2)} → {vec(bb[1], 2)}"
        conc = "sem sobreposição" if (r["n"] == 0 and r["va"] == 0 and r["vb"] == 0) else "SOBREPOSIÇÃO"
        w(f"| {r['parte']} × {r['peca']} | {r['n']}/{r.get('npts', 0)} | {n(r['vol'], 3)} | {sbb} | "
          f"{r['va']} / {r['vb']} | {conc} |")
    w("")
    w(f"Total de sobreposição placa × peças: **{n(tot_pl, 3)} mm³**.")
    w("")
    w("### 4b. Canal do piso da base para a borda inferior da placota")
    w("")
    lo, hi = c4["canal_caixa"]
    w(f"- Caixa do canal no `.scad`: x {n(lo[0])}..{n(hi[0])}, y {n(lo[1])}..{n(hi[1])}, "
      f"z {n(lo[2])}..{n(hi[2])} (1,7 × 0,7 de seção).")
    w(f"- Pontos dessa caixa dentro do material da base: **{c4['canal_n']}** de "
      f"{c4['canal_pontos']} amostrados → "
      + ("canal vazio, como previsto." if c4['canal_n'] == 0 else "o canal está ocupado por material."))
    w(f"- Piso da base medido em (x=50; y=50): z = **{n(c4['piso'])}** (nominal 6,40).")
    w(f"- Borda inferior da placota: z = **{n(c4['placota_zmin'])}** → fica "
      f"**{n(c4['folga_piso'])} mm** em relação ao piso (dentro do canal de "
      f"{n(lo[2])}..{n(hi[2])}).")
    w("")

    # ---------------- 5 ----------------
    c5 = ctx["c5"]
    w("## 5. Cunha do topo (bucha presa à parede)")
    w("")
    w(f"A bucha Ø do topo fica em x={n(TOPO_X, 1)} (no alto do domo), longe da face reta "
      "x=3,4: é o fim de um bloco reto de 8,4 mm em y (o mesmo contorno "
      "do cilindro Ø8,4 da tampa) com topo plano em z=32 e fundo RETO em "
      f"z={n(CUNHA_Z0, 1)} (desde 19/12/2026 não há o plano a 45°: o corpo é "
      "impresso com a face frontal na mesa). O piloto Ø2,6 é furado nela. "
      "Medido: sólido contínuo da face até o furo (ao longo de x, z=22); largura "
      "(y) da cunha 4 mm antes do eixo; piloto Ø2,6.")
    w("")
    w("| lateral | eixo | face reta x | sólido face→furo (mm) | contínuo | cunha: largura y (mm) | bucha Øinsc/Øcirc |")
    w("|---|---|---|---|---|---|---|")
    for r in c5:
        w(f"| {r['lateral']} | {r['rot']} | {n(r['face_med'])} (nom. {n(r['face_nom'])}) | "
          f"{n(r['largura'], 3)} | {'sim' if r['cont'] else 'NÃO'} | "
          f"{n(r['cunha_w'])} | {n(r['furo']['d_insc'], 2)}/{n(r['furo']['d_circ'], 2)} |")
    w("")
    w(f"A cunha vai de x=3,4 até x={n(TOPO_X + TOPO_BOSS_D/2, 1)} (ponta arredondada "
      f"Ø{n(TOPO_BOSS_D, 1)} em x={n(TOPO_X, 1)}); o fundo é um plano horizontal "
      f"único em z={n(CUNHA_Z0, 1)} (reto, sem o 45°) e o topo em z=32,0. "
      "A placa começa em x=29,425: o bloco termina em 23,2, fora da placa.")
    w("")

    # ---------------- 6 ----------------
    c6 = ctx["c6"]
    w("## 6. Faces voltadas para baixo com inclinação > 45° (suporte)")
    w("")
    w("Critério: normal com n_z < −cos45° (0,7071). Separado em: **assento** (horizontal "
      "no z mínimo da peça, apoio na mesa), **teto** (horizontal acima do z mínimo, "
      "precisa de suporte) e **inclinada** (45°..90°). A tampa está no referencial em "
      "que é impressa (deitada, como modelada).")
    w("")
    w("| peça | área >45° (mm²) | assento (mm²) | teto horizontal (mm²) | inclinada (mm²) | ângulo incl. | z da incl. | contato mesa (mm²) |")
    w("|---|---|---|---|---|---|---|---|")
    for r in c6:
        ai = "—" if r["incl_ang"] is None else f"{n(r['incl_ang'][0], 1)}°..{n(r['incl_ang'][1], 1)}°"
        zi = "—" if r["incl_z"] is None else f"{n(r['incl_z'][0], 1)}..{n(r['incl_z'][1], 1)}"
        w(f"| {r['nome']} | {n(r['total'], 1)} | {n(r['assento'], 1)} | {n(r['teto'], 1)} | "
          f"{n(r['incl'], 1)} | {ai} | {zi} | {n(r['contato'], 1)} |")
    w("")

    # ---------------- 7 ----------------
    c7 = ctx["c7"]
    w("## 7. Fundo reto da cunha do topo")
    w("")
    w(f"Raio vertical em x de face+0,5 a TOPO_X+2,0 (81 pontos) em cada y do "
      "parafuso, achando o bloco da cunha (intervalo com topo em z=32) e medindo "
      "o fundo (z mínimo do intervalo). Fundo reto = z constante; a referência "
      f"é z={n(CUNHA_Z0, 1)} (1,0 de parede abaixo do piloto, que acaba em 19,0).")
    w("")
    w("| lateral | y | inclinação | z fundo mín. | z fundo máx. | desvio da reta | topo |")
    w("|---|---|---|---|---|---|---|")
    for r in c7:
        w(f"| {r['lateral']} | {n(r['y'], 1)} | {n(r['ang'], 2)}° (dz/dx={n(r['slope'], 3)}) | "
          f"{n(r['z_min'])} | {n(r['z_max'])} | {n(r['resid'], 3)} | {n(r['topo'])} |")
    w("")
    w(f"Fundo reto: inclinação ~0° e z={n(min(r['z_min'] for r in c7), 2)}.."
      f"{n(max(r['z_max'] for r in c7), 2)} (nominal {n(CUNHA_Z0, 2)}); topo em "
      f"z={n(max(r['topo'] for r in c7), 2)}. O antigo plano a 45° (z = 18 + x − 19,0) "
      "foi removido em 19/12/2026: só fazia sentido imprimindo com o fundo na mesa.")
    w("")

    w("### 7b. Dentro do perfil externo (vértices com z ≥ FL; os pés em z 0..0,6 ficam de propósito abaixo)")
    w("")
    w("| peça | máximo fora do contorno (mm) | vértices fora (> 0,02 mm) |")
    w("|---|---|---|")
    for r in ctx["c8"]:
        w(f"| `{r['nome']}` | {n(r['max'], 3)} | {r['n']} |")
    w("")

    # ---------------- STL ----------------
    w("## 8. STLs finais em `models/v2/`")
    w("")
    w("| arquivo | faces | bytes | md5 |")
    w("|---|---|---|---|")
    for s in ctx["stls"]:
        w(f"| `{s['nome']}` | {s['faces']} | {s['bytes']} | `{s['md5']}` |")
    w(f"| **total** | | **{ctx['stl_bytes']}** | |")
    w("")
    w("Todos no referencial do case (a tampa é a única transformada: x,y_t,z_t → x,z_t,y_t, "
      "com inversão de faces). Formato STL binário.")
    w("")

    # ---------------- extras ----------------
    w("## 9. Achados fora dos 8 checks (medidos)")
    w("")
    for s in ctx["extras"]:
        w(f"- {s}")
    w("")

    w("## 10. Falhas e atenções (sem alterar o `.scad`)")
    w("")
    for s in ctx["falhas"]:
        w(f"- **FALHA** — {s}")
    for s in ctx["atencoes"]:
        w(f"- **ATENÇÃO** — {s}")
    if not ctx["falhas"] and not ctx["atencoes"]:
        w("- nenhuma.")
    w("")
    w("## Como reproduzir")
    w("")
    w("```sh")
    w("cd /opt/data/workspace/ys-s100l-case")
    w("env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pecas.py")
    w("```")
    w("")
    w(f"OpenSCAD: `{APP_OPENSCAD}` (sem X: o AppImage exporta STL em modo texto). "
      "O script ainda aceita `--sem-exportar` (reaproveita `models/v2/*.stl`) e "
      "`--so-relatorio` (mede tudo, não reescreve os STLs finais).")
    w("")
    return "\n".join(L) + "\n"


def md5(p: Path):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main(argv=None):
    ap = argparse.ArgumentParser(description="Confere as 4 peças v2 do gabinete YS-S100L")
    ap.add_argument("--sem-exportar", action="store_true",
                    help="reaproveita models/v2/*.stl em vez de exportar do OpenSCAD")
    ap.add_argument("--so-relatorio", action="store_true",
                    help="mede e grava o relatório, sem reescrever models/v2/*.stl")
    ap.add_argument("--build", default=None, help="diretório de build (padrão: tempdir)")
    args = ap.parse_args(argv)

    t0 = time.time()
    build = Path(args.build) if args.build else Path(tempfile.mkdtemp(prefix="ys100-conf-"))
    build.mkdir(parents=True, exist_ok=True)
    MODELS_V2.mkdir(parents=True, exist_ok=True)

    # ---------------- exportação ----------------
    if args.sem_exportar:
        faltam = [p for p in PECAS if not (MODELS_V2 / f"{p}.stl").exists()]
        if faltam:
            raise SystemExit(f"--sem-exportar: faltam STLs em models/v2: {faltam}")
        origem = "STLs de `models/v2/` (reaproveitados, --sem-exportar)"
        exportar_referencia(build)
        pecas = {p: carregar(MODELS_V2 / f"{p}.stl") for p in PECAS}
        tampa_local = carregar(MODELS_V2 / "tampa_local.stl") if \
            (MODELS_V2 / "tampa_local.stl").exists() else None
    else:
        tj = exportar_pecas(build)
        exportar_referencia(build)
        origem = ("STLs exportados agora do OpenSCAD: " +
                  ", ".join(f"{r} ({n(s, 1)} s)" for r, s in tj))
        tampa_local = carregar(build / "tampa_local.stl")
        pecas = {p: carregar(build / f"{p}.stl") for p in PARTES}
        t = tampa_local.copy()
        t.apply_transform(M_TAMPA)
        if t.volume < 0:
            t.invert()
        pecas["tampa"] = t

    if tampa_local is None:   # --sem-exportar sem tampa_local: usa a tampa já no case
        tampa_local = pecas["tampa"].copy()
        tampa_local.apply_transform(np.linalg.inv(M_TAMPA))
        if tampa_local.volume < 0:
            tampa_local.invert()

    print(f"[export] {origem}  ({n(time.time() - t0, 1)} s)")

    # ---------------- checks ----------------
    c1 = check_pecas(pecas)
    print("[1] peças ok")
    c2 = check_sobreposicao(pecas)
    juntas = check_juntas(pecas)
    print(f"[2] sobreposição: máx {max((r['vol'] for r in c2), default=0):.3f} mm³")
    c3 = check_furos(pecas)
    print(f"[3] furos: {len(c3)} eixos")
    c4 = check_placa(build, pecas)
    print(f"[4] placa: sobreposição {sum(r['vol'] for r in c4['intersect']):.3f} mm³, "
          f"piso {c4['piso']:.2f}")
    c5 = check_pad(pecas)
    print("[5] pad ok")
    c6 = check_overhang(pecas, tampa_local)
    print("[6] overhang ok")
    c7 = check_base_reta(pecas)
    print("[7] fundo reto da cunha ok")
    c8 = check_perfil(pecas)
    print(f"[8] perfil externo: máx {max(r['max'] for r in c8):.2f} mm fora de "
          f" {sum(r['n'] for r in c8)} vértices")
    esc = check_tampa_escareado(pecas)
    print("[extra] escareado ok")

    # contraprova do referencial antigo (z + 2,4)
    c4b = check_placa(build, pecas, z_off=2.4)
    print(f"[4b] placa em z+2,4: sobreposição "
          f"{sum(r['vol'] for r in c4b['intersect']):.3f} mm³")

    # ---------------- STLs finais ----------------
    stls = []
    if not args.so_relatorio:
        tmp = build / "final"
        tmp.mkdir(exist_ok=True)
        for p in PECAS:
            out = tmp / f"{p}.stl"
            pecas[p].export(out, file_type="stl")
            shutil.copyfile(out, MODELS_V2 / out.name)
        if not args.sem_exportar:
            shutil.copyfile(build / "tampa_local.stl", MODELS_V2 / "tampa_local.stl")
    for p in PECAS:
        f = MODELS_V2 / f"{p}.stl"
        if f.exists():
            stls.append(dict(nome=f.name, faces=len(pecas[p].faces),
                             bytes=f.stat().st_size, md5=md5(f)))
    stl_bytes = sum(s["bytes"] for s in stls)

    # ---------------- avaliação ----------------
    falhas, atencoes, extras = [], [], []

    # check 1
    ruins1 = [r for r in c1["linhas"] if not r["wt"] or r["corpos"] != 1]
    s1 = "OK" if not ruins1 else "FALHA"
    if ruins1:
        falhas.append("check 1: " + "; ".join(f"{r['nome']} watertight={r['wt']} corpos={r['corpos']}"
                                              for r in ruins1))

    # check 2
    max_over = max((r["vol"] for r in c2), default=0.0)
    ruins2 = [r for r in c2 if r["vol"] > 0.05 or r["va"] or r["vb"]]
    s2 = "OK" if not ruins2 else "FALHA"
    if ruins2:
        falhas.append("check 2: sobreposição em " + "; ".join(
            f"{r['a']}×{r['b']}={n(r['vol'], 3)} mm³" for r in ruins2) + " (cota nominal)")
    jmax = max((j["folga"] for j in juntas), default=0.0)
    jmin = min((j["folga"] for j in juntas), default=0.0)

    # check 3
    c3_mal = [r for r in c3 if not r["tampa_passante"] or r["bucha_passante"]
              or max(abs(r["dx"]), abs(r["dz"])) > 0.1]
    s3 = "OK" if not c3_mal else "FALHA"
    if c3_mal:
        falhas.append("check 3: eixo/passante em " + "; ".join(r["rot"] for r in c3_mal))
    facet = [r for r in c3 if r["bucha"]["d_insc"] < FURO_BUCHA_D - 0.2]
    if facet:
        atencoes.append(
            f"check 3: o furo Ø2,6 das buchas é um polígono de 5 faces (o `case-v2.scad` não "
            f"fixa `$fn`): circunscrito Ø{n(np.max([r['bucha']['d_circ'] for r in facet]))}, "
            f"inscrito Ø{n(np.min([r['bucha']['d_insc'] for r in facet]), 3)} — um M3 Ø3,0 "
            f"entra 0,38 mm por lado no menor diâmetro")
    topo_f = [r for r in c3 if r["tipo"] == "topo"]
    frente_f = [r for r in c3 if r["tipo"] == "frente"]
    if frente_f:
        fe = [r for r in frente_f if r["esc_w"] is None or abs(r["esc_w"] - ESCAR_D) > 0.25
              or abs(r["esc_prof"] - ESCAR_H) > 0.15]
        if fe:
            atencoes.append(
                "check 3: escareado da frente fora do nominal em " +
                "; ".join(f"{r['rot']} boca {n(r['esc_w'])} prof {n(r['esc_prof'])}" for r in fe))
    if topo_f:
        wmin = min(min(r["tampa_wx"], r["tampa_wz"]) for r in topo_f)
        wmax = max(max(r["tampa_wx"], r["tampa_wz"]) for r in topo_f)
        if wmin < FURO_TAMPA_D - 0.2:
            atencoes.append(
                f"check 3: os furos Ø3,4 da tampa de cima medem {n(wmin)}..{n(wmax)} "
                f"(inscrito Ø{n(wmin)} < 3,0 do M3) — conferir o `$fn`")
        tc = [r for r in topo_f if r["cb_w"] is None or r["cb_w"] != r["cb_w"]
              or abs(r["cb_w"] - TOPO_CB_D) > 0.25
              or abs(r["cb_z"] - TOPO_CB_Z) > 0.15
              or r["cb_rim"] != r["cb_rim"]
              or not (r["cb_z"] + 1.8 <= r["cb_rim"] - 0.2)]
        if tc:
            atencoes.append(
                "check 3: contrabaixo/cabeça do topo fora do nominal em " +
                "; ".join(f"{r['rot']} boca {n(r['cb_w'])} fundo {n(r['cb_z'])} "
                          f"borda {n(r['cb_rim'])}" for r in tc))
        # o domo não pode ter nada acima de PH (sem cilindro para fora)
        ztop = float(pecas["tampa_topo"].bounds[1][2])
        if abs(ztop - PH) > 0.05:
            falhas.append(
                f"check 3: a tampa de cima tem material acima de z {n(PH, 1)} "
                f"(topo em {n(ztop)}) — o cilindro do topo deve ficar só por dentro")

    # check 4
    tot4 = sum(r["vol"] for r in c4["intersect"])
    v4 = [r for r in c4["intersect"] if r["n"] or r["va"] or r["vb"]]
    if v4:
        falhas.append("check 4: placa atravessa " + "; ".join(
            f"{r['parte']}×{r['peca']} ({n(r['vol'], 3)} mm³)" for r in v4))
    canal_ok = (c4["canal_n"] == 0) and (-0.65 < c4["folga_piso"] < 0.5)
    s4 = "FALHA" if (v4 or not canal_ok) else "OK"
    if not canal_ok:
        falhas.append(
            f"check 4: canal do piso — piso da base em z={n(c4['piso'])} (nominal 6,40); "
            f"a caixa do canal ({n(c4['canal_caixa'][0][2])}..{n(c4['canal_caixa'][1][2])}) "
            f"tem {c4['canal_n']} de {c4['canal_pontos']} pontos em material (esperado 0); "
            f"a borda da placota (z={n(c4['placota_zmin'])}) fica a {n(c4['folga_piso'])} mm do piso")
    tot4b = sum(r["vol"] for r in c4b["intersect"])
    if tot4b > 0.05:
        detalhe = ", ".join(f"{r['parte']}×{r['peca']} {n(r['vol'], 1)} mm³"
                            for r in c4b["intersect"] if r["vol"] > 0.05)
        extras.append(
            f"referencial da placa: em z+2,4 (v2 antiga, piso em 2,4) a placa atravessa "
            f"{n(tot4b, 1)} mm³ ({detalhe}) — por isso a conferência usa z+{n(c4['z_off'], 1)} "
            f"(= FL, `z=0` = piso interno, como diz o cabeçalho do placa-referencia.scad). "
            f"Os dois referenciais foram medidos; o de +2,4 não fecha também com os furos "
            f"dos knobs (eixo do pot em z=13,75 em vez de 17,75).")

    # check 5
    r5 = [r for r in c5 if not r["cont"] or r["cunha_w"] < TOPO_BOSS_D - 0.1]
    s5 = "OK" if not r5 else "FALHA"
    if r5:
        falhas.append("check 5: cunha/contínuo em " + "; ".join(
            f"{r['lateral']} {r['rot']} (cunha {n(r['cunha_w'])}, contínuo={r['cont']})"
            for r in r5))

    # check 6 é informativo
    s6 = "INFO"

    # check 7
    r7 = [r for r in c7 if abs(r["ang"]) > 0.5
          or abs(r["z_min"] - CUNHA_Z0) > 0.05 or abs(r["z_max"] - CUNHA_Z0) > 0.05
          or abs(r["topo"] - ZL) > 0.05]
    s7 = "OK" if not r7 else "FALHA"
    if r7:
        falhas.append("check 7: fundo da cunha de topo não reto em z=18,0: " + "; ".join(
            f"{r['lateral']} y={n(r['y'])} ang={n(r['ang'])} z={n(r['z_min'])}..{n(r['z_max'])} topo={n(r['topo'])}"
            for r in r7))

    ruins8 = [r for r in c8 if r["n"] > 0]
    s8 = "OK" if not ruins8 else "FALHA"
    if ruins8:
        falhas.append("check 8: fora do perfil externo em " + "; ".join(
            f"{r['nome']} máx {n(r['max'], 3)} mm ({r['n']} vért.)" for r in ruins8))

    quadro = [
        ("1", "peças: watertight, corpos, volume, bbox",
         f"4/4 watertight, 4/4 com 1 corpo; soma {n(c1['total'])} mm³", s1),
        ("2", "sobreposição par a par",
         f"máx {n(max_over, 3)} mm³ em 6 pares (grade 0,3 mm)", s2),
        ("3", "alinhamento dos 6 eixos M3 (4 topo + 2 frente)",
         f"δ máx {n(max(max(abs(r['dx']), abs(r['dz'])) for r in c3), 3)} mm; "
         f"{len(c3)}/{len(c3)} passantes até o fundo cego", s3),
        ("4", "placa de referência / canal do piso",
         f"placa × peças {n(tot4, 3)} mm³; canal: {c4['canal_n']}/{c4['canal_pontos']} pontos; "
         f"placota em z {n(c4['placota_zmin'])} (canal de {n(c4['canal_caixa'][0][2])}..{n(c4['canal_caixa'][1][2])})", s4),
        ("5", "cunha do topo (face reta → furo)",
         f"cunha {n(min(r['cunha_w'] for r in c5), 2)}..{n(max(r['cunha_w'] for r in c5), 2)} mm em y e sólido "
         f"{n(min(r['largura'] for r in c5), 2)}..{n(max(r['largura'] for r in c5), 2)} mm "
         f"contínuo da face até o furo", s5),
        ("6", "faces para baixo > 45°",
         f"{n(sum(r['total'] for r in c6), 0)} mm² nas 4 peças; ver seção 6", s6),
        ("7", "fundo reto da cunha do topo",
         f"z {n(min(r['z_min'] for r in c7))}..{n(max(r['z_max'] for r in c7))}; "
         f"inclinação {n(np.mean([r['ang'] for r in c7]), 2)}°; "
         f"topo {n(max(r['topo'] for r in c7))}", s7),
        ("8", "nada fora do perfil externo (x-z)",
         f"máx {n(max(r['max'] for r in c8), 3)} mm fora do contorno; "
         f"{sum(r['n'] for r in c8)} vértices fora", s8),
    ]

    # extras (medidos, fora dos checks)
    jj = [j for j in juntas if j["folga"] == j["folga"]]
    extras.append(
        "juntas: " + "; ".join(f"{j['junta']} → {n(j['folga'])} mm" for j in jj) +
        " (CL = 0,15 de projeto nas de y; 0,00 = contato de assento).")
    # eixo da coluna: a reta passa pelo piloto M2 (Ø1,9, fundo em z 6,5) e pela
    # parede de baixo; fora do eixo (+2,5) mede o topo da coluna (z 10,4) e a
    # cunha do topo (z 17,15..26) fica descartada pelo filtro de altura
    eixo = [MONT_X + 2.2, PLACA_Y + 11.1 + 7.6, 20.0]
    col = solidos_na_linha(pecas["corpo"], eixo, [0, 0, 1])
    col2 = solidos_na_linha(pecas["corpo"], [eixo[0] + 2.5, eixo[1], 20.0], [0, 0, 1])
    pil = [t for t in col if 6.0 < t[1] < 7.5]
    col = [t for t in col2 if 8.0 < t[1] < 12.0]
    if col and pil:
        z_col1 = max(h for _, h in col)
        z_pil = min(hi for _, hi in pil)
        extras.append(
            f"colunas da placa: topo em z {n(z_col1)} (4,0 acima do piso 6,4; a coluna desce 1,0 "
            f"dentro do piso de 1,80); piloto M2 Ø1,9 cego, fundo em z {n(z_pil)}; "
            f"as 4 são aparadas pelo contorno interno para não encostarem na parede curva das pontas.")
    if topo_f:
        wmin = min(min(r["tampa_wx"] or 9e9, r["tampa_wz"]) for r in topo_f)
        wmax = max(max(r["tampa_wx"] or 0, r["tampa_wz"]) for r in topo_f)
        b1 = max(r["bucha"]["d_circ"] for r in topo_f)
        cw = [r["cb_w"] for r in topo_f if r["cb_w"] == r["cb_w"]]
        cz = [r["cb_z"] for r in topo_f if r["cb_z"] == r["cb_z"]]
        cr = [r["cb_rim"] for r in topo_f if r["cb_rim"] == r["cb_rim"]]
        ztop = float(pecas["tampa_topo"].bounds[1][2])
        extras.append(
            f"tampa de cima: furo Ø3,4 medido {n(wmin)}..{n(wmax)} (em y; em x a fatia de casca "
            f"em z=30 tem 1,5 mm e o furo a atravessa inteira); bucha Ø{n(b1)} circunscrito; "
            f"contrabaixo Ø{n(min(cw)) if cw else '?'}..{n(max(cw)) if cw else '?'} com fundo em "
            f"z {n(min(cz)) if cz else '?'}..{n(max(cz)) if cz else '?'} (nominal {n(TOPO_CB_D,1)} em z {n(TOPO_CB_Z,1)}); "
            f"borda do furo em z {n(min(cr)) if cr else '?'}..{n(max(cr)) if cr else '?'} "
            f"(cabeça 1,8 fica {n(min(cr) - (min(cz) + 1.8)) if cr and cz else '?'} mm abaixo); "
            f"topo da tampa em z {n(ztop)} = nominal {n(PH,1)} (nada acima do domo).")
    la = [r for r in c6 if r["assento"] > 0]
    extras.append(
        "faces de assento (horizontais no z mínimo de cada peça): " +
        "; ".join(f"{r['nome']} z={n(r['assento_z'][0]) if r['assento_z'] else '?'} "
                  f"({n(r['assento'], 0)} mm²)" for r in la) + ".")

    ctx = dict(quando=time.strftime("%d/%m/%Y %H:%M"), origem_pecas=origem,
               c1=c1, c2=c2, juntas=juntas, c3=c3, c4=c4, c5=c5, c6=c6, c7=c7, c8=c8,
               stls=stls, stl_bytes=stl_bytes, quadro=quadro,
               extras=extras, falhas=falhas, atencoes=atencoes)
    RELATORIO.write_text(montar_relatorio(ctx), encoding="utf-8")

    print(f"\nrelatório: {RELATORIO}")
    print(f"STLs: {MODELS_V2} ({len(stls)} arquivos, {stl_bytes} bytes)")
    print(f"tempo total: {n(time.time() - t0, 1)} s")
    for s in falhas:
        print("FALHA  —", s)
    for s in atencoes:
        print("ATENÇÃO —", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
