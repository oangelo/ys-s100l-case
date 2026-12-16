# Conferência dos pés e assentos — medidas

Gerado por `tools/conferir_pes.py` em 16/12/2026 15:36 (relógio da máquina).

Objetos medidos: `models/v2/corpo.stl` (assentos), `models/v2/pe.stl` (1 pé) e `models/v2/pes-4x.stl` (placa 2×2). Tudo abaixo é medido no STL; as cotas nominais aparecem só para comparar.

Critério dos assentos: faces horizontais com normal −z e os três vértices em z = 0 (tolerância 1e-4), agrupadas por quadrante; centro = centroide ponderado pela área; Ø externo = 2 × maior raio dos vértices ao centro.

## 1. Assentos no corpo (`corpo.stl`)

| nominal (x ; y) | centro medido (x ; y) | δx | δy | Ø externo | Ø inscrito | face z | área | tri. |
|---|---|---|---|---|---|---|---|---|
| (22,00 ; 15,00) | (22,000 ; 15,000) | -0,000 | 0,000 | 12,00 | 11,97 | 0,0000 | 112,78 | 48 |
| (22,00 ; 74,00) | (22,000 ; 74,000) | -0,000 | 0,000 | 12,00 | 11,97 | 0,0000 | 112,78 | 48 |
| (93,05 ; 15,00) | (93,050 ; 15,000) | 0,000 | 0,000 | 12,00 | 11,97 | 0,0000 | 112,78 | 48 |
| (93,05 ; 74,00) | (93,050 ; 74,000) | 0,000 | 0,000 | 12,00 | 11,97 | 0,0000 | 112,78 | 48 |

Soma: **192 triângulos / 451,10 mm²** em 4 discos de 48 lados (polígono: Ø externo 12,00, inscrito 11,97). Nominal Ø 12,00 com face em z=0.

- Volume do corpo com assentos: **39.933,83 mm³**. Linha do tempo medida em 16/12/2026: sem assentos, 44.115,13; com os 4 assentos, 44.162,93 (+47,80 mm³ ≈ 0,050 g de ABS); com as 6 fendas por lateral, 40.112,04 (-4.050,89 mm³); com a frente de 2 M3 (1 por ponta, em z 17,75), **39.933,83 mm³** (-178,21 mm³, remoção de 2 buchas/pilotos).
- O cilindro do assento tem Ø 12,00 × 0,60 e termina dentro da casca do corpo; a face plana fica no plano z=0 (a peça não ganha ressalto para baixo).

## 2. Pé (`pe.stl`)

| watertight | corpos | faces | volume (mm³) | bbox (mm) |
|---|---|---|---|---|
| sim | 1 | 512 | 271,39 | (-5,00; -5,00; 0,00) → (5,00; 5,00; 3,50) |

| medida | medido | nominal |
|---|---|---|
| altura | 3,50 | 3,50 |
| Ø externo máximo | 10,00 | 10,00 |
| Ø face de contato (z=0) | 9,20 | 9,20 |
| Ø face de cola (topo) | 9,60 | 9,60 |
| área da face de contato | 66,37 mm² | — |
| área da face de cola | 72,27 mm² | — |

Chanfros: 0,40 na borda de contato e 0,20 no topo (medidos pelo Ø das faces).

## 3. Placa de 4 pés (`pes-4x.stl`)

| watertight | corpos | volume total (mm³) | bbox (mm) | passo (mm) |
|---|---|---|---|---|
| sim | 4 | 1.085,55 | (-12,50; -12,50; 0,00) → (12,50; 12,50; 3,50) | 15,00 × 15,00 |

Os 4 corpos têm volume idêntico ao pé isolado: sim (271,39 mm³ cada; 1.085,55 mm³ no total). Massa em TPU 95A: 1,31 g (1,086 cm³ a 1,21 g/cm³).

## 4. Interface assento × pé

| item | medido |
|---|---|
| assento Ø / face z | 12,00 / 0,00 |
| margem radial no Ø máximo do pé | 1,00 |
| margem radial na face de cola (Ø 9,60) | 1,20 |
| plano de cola | assento z=0,00 = topo do pé z=0,00 |
| pegada dos centros | x 22,00 / 93,05 · y 15,00 / 74,00 → 71,05 × 59,00 mm |
| altura total montada | 35,00 + 3,50 = 38,50 mm |

## 5. STLs finais em `models/v2/`

| arquivo | faces | bytes | md5 |
|---|---|---|---|
| `corpo.stl` | 9750 | 487584 | `7e15870b10a6aaad1a051c8973a5b28d` |
| `pe.stl` | 512 | 25684 | `145efbd4ef63ab98c73f1bd9dec55a25` |
| `pes-4x.stl` | 2032 | 101684 | `e570a9ea0bd853a175eac6be463faba7` |

## 6. Estado

- **OK** — assentos (4/4, centro e Ø nominais, face z=0), pé (watertight, 1 corpo, medidas nominais) e placa 4× (4 corpos, volume 4×).
