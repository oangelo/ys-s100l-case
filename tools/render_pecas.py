"""Renderizador das peças do gabinete YS-S100L (z-buffer próprio, sem OpenGL).

Uso (a partir da raiz do repositório):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/render_pecas.py

    # opcional
    ... tools/render_pecas.py --stl-dir /caminho/dos/stls --out-dir renders --ss 2
    ... tools/render_pecas.py --so final-lateral     # uma vista só

Os STLs por peça saem do OpenSCAD (openscad/case-v2.scad, `_parte="..."`):

    base.stl  lado_esq.stl  lado_dir.stl  traseira.stl  tampa_topo.stl  tampa.stl

`tampa.stl` é modelada no plano x-y com espessura em z 0..2,4 e é montada
como (x, y_t, z_t) -> (x, z_t, y_t) com faces invertidas.

Diferente do renderizador antigo, o enquadramento usa o bbox dos vértices
projetados nos eixos da câmera (margem de 8% em cada lado), não o raio da
esfera envolvente; assim a peça ocupa o quadro e sobram poucos raios fora
dela. A rasterização é feita com um z-buffer em numpy (um triângulo por vez,
fatiado pelo bbox projetado), com supersampling 2x e redução Lanczos.
"""
import argparse
import os
import sys
import time

import numpy as np
import trimesh
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STL_DIR_PADRAO = os.environ.get("YS100_STL_DIR", "/opt/data/cache/scratch/ys100")

COR_PECA = (0.20, 0.21, 0.23)
COR_TAMPA = (0.11, 0.115, 0.125)   # painel frontal, mais escuro
FUNDO = 0.93
LUZ = (0.35, -0.55, 0.75)
# luz suave: principal + preenchimento, como nas imagens antigas
LUZES = [((0.35, -0.55, 0.75), 0.58), ((-0.50, -0.40, 0.60), 0.20)]
AMBIENTE = 0.30

W_PADRAO, H_PADRAO = 1400, 1000


def carrega(caminho):
    """Lê um STL sem processar (mantém as faces como estão no arquivo)."""
    m = trimesh.load(caminho, process=False)
    return (np.asarray(m.vertices, dtype=np.float64),
            np.asarray(m.faces, dtype=np.int64))


def tampa_montada(caminho):
    """STL da tampa frontal (x-y, espessura em z) -> posição de montagem."""
    V, F = carrega(caminho)
    return np.column_stack([V[:, 0], V[:, 2], V[:, 1]]), F[:, ::-1].copy()


def _luzes(luz):
    """Normaliza as direções de luz [(dir, peso)]."""
    if luz is None:
        luz = LUZES
    out = []
    for v, peso in luz:
        v = np.asarray(v, dtype=np.float64)
        out.append((v / np.linalg.norm(v), float(peso)))
    return out


def _rot(az, el):
    a, e = np.radians(az), np.radians(el)
    d = -np.array([np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), np.sin(e)])
    d /= np.linalg.norm(d)
    up = np.array([0.0, 0.0, 1.0])
    right = np.cross(up, d)
    if np.linalg.norm(right) < 1e-6:
        right = np.array([1.0, 0.0, 0.0])
    right /= np.linalg.norm(right)
    upv = np.cross(d, right)
    return d, right, upv


def _enquadramento(verts, right, upv, W, H, margem):
    """Bbox projetado nos eixos da câmera; devolve (uc, vc, esc)."""
    u = verts @ right
    v = verts @ upv
    umin, umax = u.min(), u.max()
    vmin, vmax = v.min(), v.max()
    eu, ev = umax - umin, vmax - vmin
    util = 1.0 - 2.0 * margem
    esc = max(eu / (W * util), ev / (H * util))
    return (umin + umax) / 2.0, (vmin + vmax) / 2.0, esc


def render(objetos, az, el, caminho, W=W_PADRAO, H=H_PADRAO, luz=None,
           fundo=FUNDO, margem=0.08, ss=2):
    """Renderiza `objetos` = [(V, F, cor)] e salva em `caminho`.

    az/el em graus (mesma convenção do render_case.py): az=0 olha de -y para +y,
    az>0 gira a câmera para +x; el>0 sobe a câmera.
    """
    d, right, upv = _rot(az, el)
    Ls = _luzes(luz)

    pecas = []
    for V, F, cor in objetos:
        u = V @ right
        v = V @ upv
        w = V @ d                     # profundidade (menor = mais perto)
        tri = V[F]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ln = np.linalg.norm(n, axis=1)
        ln[ln == 0] = 1.0
        n /= ln[:, None]
        sinal = np.sign(n @ (-d))     # normal voltada para a câmera
        sinal[sinal == 0] = 1.0
        n *= sinal[:, None]
        brilho = np.full(len(F), AMBIENTE)
        for L, peso in Ls:
            brilho += peso * np.clip(n @ L, 0.0, 1.0)
        brilho = np.clip(brilho, 0.0, 1.0)
        pecas.append((u, v, w, F, np.asarray(cor, dtype=np.float64), brilho))

    todos = np.vstack([V for V, _, _ in objetos])
    uc, vc, esc = _enquadramento(todos, right, upv, W, H, margem)

    Ws, Hs = W * ss, H * ss
    esc_s = esc / ss
    zbuf = np.full((Hs, Ws), np.inf, dtype=np.float32)
    fid = np.full((Hs, Ws), -1, dtype=np.int32)

    cores = []
    brilhos = []
    offset = 0
    for u, v, w, F, cor, brilho in pecas:
        sx = ((u - uc) / esc_s + Ws / 2.0).tolist()
        sy = (Hs / 2.0 - (v - vc) / esc_s).tolist()
        wl = w.tolist()
        tsx = [[sx[i] for i in f] for f in F.tolist()]
        tsy = [[sy[i] for i in f] for f in F.tolist()]
        tw = [[wl[i] for i in f] for f in F.tolist()]
        for fi in range(len(F)):
            (xa, xb, xc), (ya, yb, yc), (wa, wb, wc) = tsx[fi], tsy[fi], tw[fi]
            x0 = int(np.floor(min(xa, xb, xc)))
            x1 = int(np.ceil(max(xa, xb, xc))) + 1
            y0 = int(np.floor(min(ya, yb, yc)))
            y1 = int(np.ceil(max(ya, yb, yc))) + 1
            if x0 < 0:
                x0 = 0
            if y0 < 0:
                y0 = 0
            if x1 > Ws:
                x1 = Ws
            if y1 > Hs:
                y1 = Hs
            if x0 >= x1 or y0 >= y1:
                continue
            den = (yb - yc) * (xa - xc) + (xc - xb) * (ya - yc)
            if abs(den) < 1e-12:
                continue
            inv = 1.0 / den
            px = np.arange(x0, x1, dtype=np.float64) + 0.5 - xc
            py = np.arange(y0, y1, dtype=np.float64) + 0.5 - yc
            aa = ((yb - yc) * px[None, :] + (xc - xb) * py[:, None]) * inv
            bb = ((yc - ya) * px[None, :] + (xa - xc) * py[:, None]) * inv
            dentro = (aa >= -1e-7) & (bb >= -1e-7) & ((aa + bb) <= 1.0 + 1e-7)
            if not dentro.any():
                continue
            z = wc + aa * (wa - wc) + bb * (wb - wc)
            zsub = zbuf[y0:y1, x0:x1]
            m2 = dentro & (z < zsub)
            if m2.any():
                zsub[m2] = z[m2]
                fid[y0:y1, x0:x1][m2] = offset + fi
        cores.append(np.tile(cor, (len(F), 1)))
        brilhos.append(brilho)
        offset += len(F)

    cor_faces = np.vstack(cores)
    brilho_faces = np.concatenate(brilhos)

    img = np.full((Hs, Ws, 3), fundo, dtype=np.float64)
    m = fid >= 0
    if m.any():
        idx = fid[m]
        img[m] = cor_faces[idx] * brilho_faces[idx][:, None]

    out = Image.fromarray((np.clip(img, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8))
    if ss > 1:
        out = out.resize((W, H), Image.Resampling.LANCZOS)
    out.save(caminho)
    return caminho


def ocupacao(caminho, fundo=FUNDO, tol=0.02):
    """Fração de pixels que não são fundo (largura x altura informados)."""
    a = np.asarray(Image.open(caminho).convert("RGB"), dtype=np.float64) / 255.0
    bg = np.full(3, fundo) * 255.0 / 255.0
    dif = np.abs(a - bg).max(axis=2)
    return float((dif > tol).mean())


def figura_corte(caminho, stl_lado):
    """Cortes em y=5 (buchas da frente) e y=25 (bucha de topo)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    m = trimesh.load(stl_lado)
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 6.2), dpi=140)
    for ax, (yv, tit) in zip(axs, [
            (5.0, "corte em y = 5 mm — buchas da frente (z 12 e 23, Ø5)"),
            (25.0, "corte em y = 25 mm — bucha de topo (z 14,5..26)")]):
        seg = trimesh.intersections.mesh_plane(
            m, plane_normal=[0, 1, 0], plane_origin=[0, yv, 0])
        for s in seg:
            ax.plot([s[0][0], s[1][0]], [s[0][2], s[1][2]],
                    color="#1b1d22", lw=1.3)
        ax.axvline(3.4, color="#c0392b", ls="--", lw=0.8)
        ax.axvline(5.0, color="#148f77", ls="--", lw=0.8)
        ax.text(3.45, 6.0, "face reta x=3,4", color="#c0392b", fontsize=7,
                rotation=90, va="bottom")
        ax.text(5.05, 6.0, "pad x=5,0", color="#148f77", fontsize=7,
                rotation=90, va="bottom")
        ax.set_aspect("equal")
        ax.set_xlim(-0.3, 10.8)
        ax.set_ylim(5.5, 27.0)
        ax.grid(alpha=0.3, lw=0.4)
        ax.set_xlabel("x (mm)")
        ax.set_ylabel("z (mm)")
        ax.set_title(tit, fontsize=9)
    fig.tight_layout()
    fig.savefig(caminho)
    plt.close(fig)
    return caminho


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--stl-dir", default=STL_DIR_PADRAO,
                    help="diretório com os STLs por peça (padrão: %(default)s)")
    ap.add_argument("--out-dir", default=os.path.join(RAIZ, "renders"))
    ap.add_argument("--ss", type=int, default=2, help="supersampling (1 = sem AA)")
    ap.add_argument("--so", default=None,
                    help="renderiza só esta vista (final-lateral, final-montado, "
                         "final-montado-exterior, bucha-pad-corte)")
    ap.add_argument("--sem-figura", action="store_true",
                    help="não refaz bucha-pad-corte.png")
    args = ap.parse_args(argv)

    D = args.stl_dir
    OUT = args.out_dir
    os.makedirs(OUT, exist_ok=True)
    vistas = [v for v in ("final-lateral", "final-montado",
                          "final-montado-exterior", "final-tampa-frente",
                          "bucha-pad-corte")
              if args.so is None or args.so == v]
    if not vistas:
        ap.error("vista desconhecida: %s" % args.so)
    if args.so == "bucha-pad-corte":
        args.sem_figura = False

    def peca(nome, cor=COR_PECA):
        V, F = carrega(os.path.join(D, nome + ".stl"))
        return (V, F, cor)

    feitas = []
    t_total = time.time()
    if "final-lateral" in vistas:
        t0 = time.time()
        saida = os.path.join(OUT, "final-lateral.png")
        render([peca("lado_esq")], 68, 20, saida, ss=args.ss)
        feitas.append((saida, time.time() - t0))
    if ("final-montado" in vistas or "final-montado-exterior" in vistas
            or "final-tampa-frente" in vistas):
        base = peca("base")
        le = peca("lado_esq")
        ld = peca("lado_dir")
        tr = peca("traseira")
        tp = peca("tampa_topo")
        Vt, Ft = tampa_montada(os.path.join(D, "tampa.stl"))
        tf = (Vt, Ft, COR_TAMPA)
        if "final-montado" in vistas:
            t0 = time.time()
            saida = os.path.join(OUT, "final-montado.png")
            render([base, le, ld, tr, tp], -55, 22, saida, ss=args.ss)
            feitas.append((saida, time.time() - t0))
        if "final-montado-exterior" in vistas:
            t0 = time.time()
            saida = os.path.join(OUT, "final-montado-exterior.png")
            render([base, le, ld, tr, tp, tf], -55, 22, saida, ss=args.ss)
            feitas.append((saida, time.time() - t0))
        if "final-tampa-frente" in vistas:
            t0 = time.time()
            saida = os.path.join(OUT, "final-tampa-frente.png")
            render([tf], 0, 0, saida, ss=args.ss)
            feitas.append((saida, time.time() - t0))
    if "bucha-pad-corte" in vistas and not args.sem_figura:
        t0 = time.time()
        saida = os.path.join(OUT, "bucha-pad-corte.png")
        figura_corte(saida, os.path.join(D, "lado_esq.stl"))
        feitas.append((saida, time.time() - t0))

    for caminho, dt in feitas:
        sz = os.path.getsize(caminho)
        if caminho.endswith("bucha-pad-corte.png"):
            print("%-32s %8d B  %5.1f s" % (os.path.basename(caminho), sz, dt))
        else:
            print("%-32s %8d B  ocupacao %.1f%%  %5.1f s" % (
                os.path.basename(caminho), sz, 100 * ocupacao(caminho), dt))
    print("total %.1f s" % (time.time() - t_total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
