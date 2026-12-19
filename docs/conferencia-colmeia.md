# Conferência da colmeia lateral — medidas

Gerado por `tools/conferir_colmeia.py` em 19/12/2026 12:38 (relógio da máquina).

Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Substitui as 6 fendas de 2,0 × 0,9 (19/12/2026): hexágonos regulares ponta para cima, **5,00 mm entre faces planas**, teia **1,50 mm**, passo y 6,50 e z 5,63, y 10..114. Medido por raio, não copiado do `.scad`.

## 1. Geometria (lado L, corpo)

- largura do hexágono em y: **4,99 mm** (nominal 5,00)
- altura do hexágono em z: **5,77 mm** (nominal 5,77)
- teia entre dois hexágonos da mesma linha: **1,51 mm** (nominal 1,50)

## 2. Faixa em z e junta

- corpo: 3 linhas, z **7,96..24,98** (39 hexágonos por lado; 8 omitidos nas faixas das cunhas) — nominal 7,95..24,98
- tampa de cima: 1 linha, z **27,21..32,97** (16 hexágonos por lado) — nominal 27,20..32,97
- junta maciça entre as duas peças: z 24,98..27,21 (2,23 mm, em volta de z=26); varredura em y a cada 0,25 mm em z 25,2 / 25,9 (corpo) e 26,1 / 26,5 / 27,0 / 27,1 (tampa): sem abertura

## 3. Hexágonos e teias (todos)

- corpo: 39 hexágonos/lado × 2 lados; tampa: 16/lado × 2; todos os centros e 18 pontos internos por hexágono vazados; todos os pontos médios entre vizinhos (mesma linha e entre linhas) maciços
- sem célula parcial ou cega: os **8** hexágonos/lado que invadiam as faixas das cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18,0) foram omitidos do corte — a parede fica maciça em volta de cada bloco (os centros medidos desses pontos são parede)
- área aberta por lado: **1.191 mm²** (39 + 16 hexágonos de 21,65 mm²); nas 6 fendas anteriores era 1 152 mm²

## 4. Volumes

| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |
|---|---|---|---|
| corpo | 64.617,45 | 68.874,32 | -4.256,87 |
| tampa_topo | 25.138,77 | 26.014,20 | -875,43 |
| traseira | 7.720,41 | — | — |
| tampa | 9.785,59 | — | — |

## 5. Estado

- **OK** — hexágonos vazados, teias maciças, geometria 5,0 × 5,77, teia 1,5, faixas em z e junta maciça dentro da tolerância.
