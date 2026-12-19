# Conferência da colmeia lateral — medidas

Gerado por `tools/conferir_colmeia.py` em 19/12/2026 13:20 (relógio da máquina).

Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares ponta para cima, **5,00 mm entre faces planas**, teia **1,50 mm**, passo y 6,50 e z 5,63, y 10..114. Padrão aberto/fechado sorteado em `openscad/colmeia_padrao.scad` (semente 20261219). Medido por raio, não copiado do `.scad`.

## 0. Padrão aberto × fechado

- **12 fechados** e **38 abertos** por lateral (todas as 4 linhas no corpo/lateral); 12 omitidos nas faixas das cunhas (sempre maciços); a tampa de cima (z > 32) não tem colmeia
- fração fechada: 24% dos 50 hexágonos cortáveis (sorteio com semente 20261219)

```
z=27.724: . . X o o o o o X o o o . . o 
z=22.095: o . . o o o o X X X o o X . . X 
z=16.466: . . o o o o X o X o o o . . o 
z=10.837: o o o o o o o o o o X X o X o o 
```

`o` aberto · `X` fechado · `.` omitido (cunha do M3 do topo), visto da frente (y cresce para a direita)

## 1. Geometria (lado L, corpo, hexágono aberto)

- largura do hexágono em y: **4,99 mm** (nominal 5,00)
- altura do hexágono em z: **5,77 mm** (nominal 5,77)
- teia entre dois hexágonos abertos da mesma linha: **1,51 mm** (nominal 1,50)

## 2. Faixa em z e junta

- corpo (lateral): 4 linhas, z **7,96..30,60** (38 abertos por lado) — nominal 7,95..30,61 (linhas em 10,837 / 16,466 / 22,095 / 27,724)
- junta maciça: z 30,60..32,00 (1,40 mm); varredura em y a cada 0,25 mm em z 30,9 / 31,5 / 31,9: sem abertura; tampa de cima (z 32..38) sem corte: volume igual ao export sem colmeia

## 3. Pontos medidos

- abertos (38/lado): centros e 18 pontos internos vazados em todos; teias entre abertos vizinhos (mesma linha e entre linhas) maciças
- fechados (12/lado): todos os pontos de cada hexágono fechado medidos como parede (lados L e R)
- omitidos nas cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18,0): 12 por lado, parede
- área aberta por lado: **823 mm²** (38 hexágonos de 21,65 mm²); nas 6 fendas anteriores era 1 152 mm²

## 4. Volumes

| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |
|---|---|---|---|
| corpo | 70.644,30 | 74.325,16 | -3.680,86 |
| tampa_topo | 23.248,51 | 23.248,52 | -0,00 |
| traseira | 7.720,41 | — | — |
| tampa | 9.785,59 | — | — |

## 5. Estado

- **OK** — abertos vazados, fechados e omitidos maciços, teias maciças, geometria 5,0 × 5,77, teia 1,5, faixas em z e junta maciça dentro da tolerância.
