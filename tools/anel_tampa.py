"""Gera openscad/tampa-anel.inc: posicoes do anel de furos da tampa v2.

O contorno e o mesmo do openscad/tampa-v2.scad (mesmas formulas, mesma amostragem):
  h(x) = H/2 - (H/2 - Hc/2)*(1+cos(pi*u))/2 ,  u = |x-W/2|/(W/2-R)
Furos a 3,6 mm da borda, passo 7 mm, Ø3,2 — gerados por arc length no contorno
e deslocados pela normal interna.  Saem os que encostam nos furos das buchas
(Ø8,4) ou ficam a menos de 3 mm de outro furo.
"""
import numpy as np

W, H, Hc, R = 107.9, 25.4, 20.4, 12.7
KN = [16.53, 34.43, 52.33, 70.23, 91.38]
KZ, RB = 13.75, 8.4 / 2
INSET, PITCH, R_H = 3.6, 7.0, 1.6
N, M = 1200, 600

def meia(x):
    u = np.clip(np.abs(x - W / 2) / (W / 2 - R), 0, 1)
    return H / 2 - (H / 2 - Hc / 2) * (1 + np.cos(np.pi * u)) / 2

xs = np.linspace(R, W - R, N)
top = np.column_stack([xs, H / 2 + meia(xs)])
a = np.radians(np.linspace(90, -90, M))
capR = np.column_stack([(W - R) + R * np.cos(a), H / 2 + R * np.sin(a)])
bot = np.column_stack([xs[::-1], H / 2 - meia(xs[::-1])])
a2 = np.radians(np.linspace(-90, -270, M))
capL = np.column_stack([R + R * np.cos(a2), H / 2 + R * np.sin(a2)])
poly = np.vstack([top, capR, bot, capL])
centro = np.array([W / 2, H / 2])

# normais internas
seg = np.diff(np.vstack([poly, poly[:1]]), axis=0)
seg_l = np.hypot(seg[:, 0], seg[:, 1])
seg_l[seg_l == 0] = 1e-9
acc = np.concatenate([[0], np.cumsum(seg_l)])
p0 = poly
p1 = np.roll(poly, -1, axis=0)
t = (p1 - p0) / seg_l[:, None]
n = np.column_stack([-t[:, 1], t[:, 0]])          # normal CCW -> aponta para fora
if np.dot(n[0], centro - p0[0]) < 0:
    n = -n                                          # inverte para dentro

# amostra por arc length
L = acc[-1]
s_alvo = np.arange(PITCH * 0.5, L, PITCH)
pts = []
for s in s_alvo:
    i = min(np.searchsorted(acc, s) - 1, len(p0) - 1)
    i = max(i, 0)
    frac = (s - acc[i]) / seg_l[i]
    p = p0[i] + (p1[i] - p0[i]) * frac
    q = p + INSET * n[i]
    pts.append(q)

def ok(q):
    for xk in KN:
        if np.hypot(q[0] - xk, q[1] - KZ) < RB + R_H + 1.0:
            return False
    return True

filt = [q for q in pts if ok(q)]
# sem furos colados
final = []
for q in filt:
    if all(np.hypot(*(q - f)) > 2 * R_H + 1.0 for f in final):
        final.append(q)

with open("/opt/data/workspace/amp-case-2.1/openscad/tampa-anel.inc", "w") as fh:
    fh.write("// GERADO por tools/anel_tampa.py — não editar à mão\n")
    fh.write("anel_pts = [\n")
    for q in final:
        fh.write(f"  [{q[0]:.2f}, {q[1]:.2f}],\n")
    fh.write("];\n")
print("furos gerados:", len(final), "de", len(pts))
print("primeiro/ultimo:", final[0].round(2), final[-1].round(2))
