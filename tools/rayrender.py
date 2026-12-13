"""Render por ray-cast (z-buffer de verdade) para conferir silhueta e encaixe.

Uso:
    from rayrender import render_rc
    render_rc([(Vt,Ft,(0.80,0.79,0.76)), (Vb,Fb,(0.27,0.29,0.32))], az, el, saida, N=420)
"""
import numpy as np
import trimesh


def _rot(az, el):
    a, e = np.radians(az), np.radians(el)
    # direção de visão (da câmera para o objeto)
    d = -np.array([np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), np.sin(e)])
    d /= np.linalg.norm(d)
    up = np.array([0.0, 0.0, 1.0])
    right = np.cross(up, d)
    if np.linalg.norm(right) < 1e-6:
        right = np.array([1.0, 0.0, 0.0])
    right /= np.linalg.norm(right)
    upv = np.cross(d, right)
    return d, right, upv


def render_rc(objetos, az, el, caminho, N=420, luz=(0.4, -0.5, 0.75), fundo=1.0):
    from PIL import Image

    malhas = [trimesh.Trimesh(vertices=v, faces=f, process=False) for v, f, _ in objetos]
    cores = [np.array(c, float) for _, _, c in objetos]

    todos = np.vstack([m.vertices for m in malhas])
    centro = (todos.min(0) + todos.max(0)) / 2
    raio = np.linalg.norm(todos.max(0) - todos.min(0)) / 2

    d, right, upv = _rot(az, el)
    L = np.array(luz, float)
    L /= np.linalg.norm(L)

    # plano da imagem: cobre a peça
    tam = raio * 1.05
    xs = np.linspace(-tam, tam, N)
    ys = np.linspace(-tam, tam, N)
    gx, gy = np.meshgrid(xs, ys)
    origens = (centro[None, None, :]
               + gx[..., None] * right
               + gy[..., None] * upv
               - d[None, None, :] * (raio * 3))
    origens = origens.reshape(-1, 3)
    dirs = np.tile(d, (len(origens), 1))

    img = np.full((len(origens), 3), fundo, float)
    dist = np.full(len(origens), np.inf)

    for m, cor in zip(malhas, cores):
        for ini in range(0, len(origens), 20000):
            fatia = slice(ini, ini + 20000)
            loc, idx_ray, idx_tri = m.ray.intersects_location(
                origens[fatia], dirs[fatia], multiple_hits=False)
            if len(loc) == 0:
                continue
            idx_ray = idx_ray + ini
            t = np.linalg.norm(loc - origens[idx_ray], axis=1)
            melhor = t < dist[idx_ray]
            r = idx_ray[melhor]
            if len(r) == 0:
                continue
            dist[r] = t[melhor]
            n = m.face_normals[idx_tri[melhor]]
            sinal = np.sign(np.einsum("ij,ij->i", n, -dirs[r]))
            sinal[sinal == 0] = 1
            n = n * sinal[:, None]
            dif = np.clip(n @ L, 0, 1)
            luz_final = 0.42 + 0.58 * dif
            img[r] = np.clip(cor[None, :] * luz_final[:, None], 0, 1)

    img = img.reshape(N, N, 3)[::-1]
    Image.fromarray((img * 255).astype(np.uint8)).save(caminho)
    return caminho
