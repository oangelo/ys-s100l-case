# Conferência das fendas laterais — medidas

Gerado por `tools/conferir_fendas.py` em 16/12/2026 15:36 (relógio da máquina).

Fonte: `models/v2/corpo.stl` (seção do corpo em U, com as fendas). As 
fendas foram cortadas de x = −0,5 a 3,45 (atravessam a casca e a face 
interna reta em x = 3,4); são 6 por lateral, comprimento em y 10..84, 
altura 2,0, teia 0,9, banda em z 9,0..25,5. Medido por raio, não copiado 
do `.scad`.

## 1. Fendas no plano y = 45 mm

Raio de fora para dentro (x=−1 → +x, e o espelho em x=116,05 → −x) com 
passo de 0,01 mm em z; fenda = vazio na casca (x < 3,0; o limite exclui a face da cunha em x=3,4) até a face interna em x=3,4.

| lateral | z ini | z fim | centro | altura | y ini | y fim | comprimento y |
|---|---|---|---|---|---|---|---|
| L | 23,51 | 25,49 | 24,500 | 1,99 | 10,03 | 83,98 | 73,95 |
| L | 20,61 | 22,61 | 21,605 | 2,00 | 10,03 | 83,98 | 73,95 |
| L | 17,71 | 19,70 | 18,705 | 2,00 | 10,03 | 83,98 | 73,95 |
| L | 14,80 | 16,79 | 15,800 | 1,99 | 10,03 | 83,98 | 73,95 |
| L | 11,89 | 13,89 | 12,895 | 2,00 | 10,03 | 83,98 | 73,95 |
| L | 9,00 | 11,00 | 9,995 | 2,00 | 10,03 | 83,98 | 73,95 |
| R | 23,51 | 25,49 | 24,500 | 1,99 | 10,03 | 83,98 | 73,95 |
| R | 20,61 | 22,61 | 21,605 | 2,00 | 10,03 | 83,98 | 73,95 |
| R | 17,71 | 19,70 | 18,705 | 2,00 | 10,03 | 83,98 | 73,95 |
| R | 14,80 | 16,79 | 15,800 | 1,99 | 10,03 | 83,98 | 73,95 |
| R | 11,89 | 13,89 | 12,895 | 2,00 | 10,03 | 83,98 | 73,95 |
| R | 9,00 | 11,00 | 10,000 | 1,99 | 10,03 | 83,98 | 73,95 |

Lado L: teias entre fendas 0,89, 0,91, 0,92, 0,91, 0,90 mm (nominal 0,90); fundo da fenda mais baixa em z 9,00; topo da mais alta em z 25,49; folga até a junta da tampa de cima (z=26) = 0,51 mm.

## 2. Passagem para a cavidade (o que está atrás da fenda)

Raio com passo de 0,05 mm em y no centro de cada fenda; passagem livre = 
nenhum sólido entre a parede e x = 4,8 (1,4 mm dentro da face interna).

| lateral | z centro | trechos fechados em y (mm) | livre de 74 mm |
|---|---|---|---|
| L | 24,500 | 20,80..29,20; 65,80..74,20 | 57,15 |
| L | 21,605 | 20,80..29,20; 65,80..74,20 | 57,15 |
| L | 18,705 | 20,80..29,20; 65,80..74,20 | 57,15 |
| L | 15,800 | 20,80..29,20; 65,80..74,20 | 57,15 |
| L | 12,895 | 20,80..29,20; 65,80..74,20 | 57,15 |
| L | 9,995 | — | 73,95 |
| R | 24,500 | 20,80..29,20; 65,80..74,20 | 57,15 |
| R | 21,605 | 20,80..29,20; 65,80..74,20 | 57,15 |
| R | 18,705 | 20,80..29,20; 65,80..74,20 | 57,15 |
| R | 15,800 | 20,80..29,20; 65,80..74,20 | 57,15 |
| R | 12,895 | 20,80..29,20; 65,80..74,20 | 57,15 |
| R | 10,000 | — | 73,95 |

Os trechos fechados são as **cunhas dos 4 M3 do topo** (blocos maciços 
de x=3,4 a 17,5 em y=25,0±4,2 e y=70,0±4,2), acrescentadas em 
`peca_lado()` depois do corte das fendas: a parede está vazada, mas a 
cunha encosta na face interna e fecha a saída nesses trechos. A fenda 
mais baixa (z 9,0..11,0) fica abaixo das cunhas (base em z 12,4) e tem 
os 74 mm livres; nas outras 5, 16,8 mm de cada 74 mm são bloqueados 
(57,2 mm livres, 77,3%).

## 3. Volume e outras peças

| item | medido (mm³) | antes (mm³) | Δ |
|---|---|---|---|
| corpo | 39.933,83 | 44.162,93 | -4.229,10 (-4,40 g de ABS) |
| tampa_topo | 14.338,22 | — | sem alteração (não tem fenda; z < 26) |
| traseira | 4.964,93 | — | sem alteração (não tem fenda; z < 26) |
| tampa | 7.280,02 | — | sem alteração (não tem fenda; z < 26) |

O STL atual também já tem a frente com **2 M3** (1 por ponta, em z 17,75; a frente passou de 4 para 2 depois desta medição): com as fendas e 4 M3 o corpo media 40.112,04 mm³. A diferença de -178,21 mm³ no total é a retirada de 2 buchas e pilotos M3, não das fendas. As buchas ficam em y 2,4..9,4 e as fendas em y 10..84, então as medidas das fendas não mudam; a perda das fendas é -4.050,89 mm³ (-4,21 g de ABS).

## 4. Estado

- **OK** — 6/6 fendas por lateral com altura, comprimento e banda 
  dentro da tolerância; passagem na parede em toda a fenda.
