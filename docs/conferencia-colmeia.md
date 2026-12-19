# Conferência da colmeia lateral — medidas

Gerado por `tools/conferir_colmeia.py` em 19/12/2026 13:00 (relógio da máquina).

Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares ponta para cima, **5,00 mm entre faces planas**, teia **1,50 mm**, passo y 6,50 e z 5,63, y 10..114. Padrão aberto/fechado sorteado em `openscad/colmeia_padrao.scad` (semente 20261219). Medido por raio, não copiado do `.scad`.

## 0. Padrão aberto × fechado

- **14 fechados** e **41 abertos** por lateral (corpo: 28 abertos + 11 fechados; tampa de cima: 13 abertos + 3 fechados); 8 omitidos nas faixas das cunhas (sempre maciços)
- fração fechada: 25% dos 55 hexágonos cortáveis (sorteio com semente 20261219)

```
z=30.087: X o o o X o X o o o o o o o o o 
z=22.095: o . . o o o o X X X o o X . . X 
z=16.466: . . o o o o X o X X o o . . o 
z=10.837: o o o o o o o o o o X X o X o o 
```

`o` aberto · `X` fechado · `.` omitido (cunha do M3 do topo), visto da frente (y cresce para a direita)

## 1. Geometria (lado L, corpo, hexágono aberto)

- largura do hexágono em y: **4,99 mm** (nominal 5,00)
- altura do hexágono em z: **5,77 mm** (nominal 5,77)
- teia entre dois hexágonos abertos da mesma linha: **1,51 mm** (nominal 1,50)

## 2. Faixa em z e junta

- corpo: 3 linhas, z **7,96..24,98** (28 abertos por lado) — nominal 7,95..24,98
- tampa de cima: 1 linha, z **27,22..32,96** (13 abertos por lado) — nominal 27,20..32,97
- junta maciça entre as duas peças: z 24,98..27,22 (2,24 mm, em volta de z=26); varredura em y a cada 0,25 mm em z 25,2 / 25,9 (corpo) e 26,1 / 26,5 / 27,0 / 27,1 (tampa): sem abertura

## 3. Pontos medidos

- abertos (41/lado): centros e 18 pontos internos vazados em todos; teias entre abertos vizinhos (mesma linha e entre linhas) maciças
- fechados (14/lado): todos os pontos de cada hexágono fechado medidos como parede (lados L e R)
- omitidos nas cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18,0): 8 por lado, parede
- área aberta por lado: **888 mm²** (41 hexágonos de 21,65 mm²); nas 6 fendas anteriores era 1 152 mm²

## 4. Volumes

| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |
|---|---|---|---|
| corpo | 65.912,96 | 68.874,32 | -2.961,36 |
| tampa_topo | 25.302,92 | 26.014,20 | -711,28 |
| traseira | 7.720,41 | — | — |
| tampa | 9.785,59 | — | — |

## 5. Estado

- **OK** — abertos vazados, fechados e omitidos maciços, teias maciças, geometria 5,0 × 5,77, teia 1,5, faixas em z e junta maciça dentro da tolerância.
