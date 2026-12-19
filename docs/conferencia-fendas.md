# Conferência das fendas laterais — medidas

Gerado por `tools/conferir_fendas.py` em 19/12/2026 08:38 (relógio da máquina).

Fonte: `models/v2/corpo.stl` (seção do corpo em U, com as fendas). As 
fendas foram cortadas de x = −0,5 a 3,45 (atravessam a casca e a face 
interna reta em x = 3,4); são 6 por lateral, comprimento em y 10..114, 
altura 2,0, teia 0,9, banda em z 9,0..25,5. Medido por raio, não copiado 
do `.scad`.

## 1. Fendas no plano y = 45 mm

Raio de fora para dentro (x=−1 → +x, e o espelho em x=151,00 → −x) com 
passo de 0,01 mm em z; fenda = vazio na casca (x < 3,0; o limite exclui a face da cunha em x=3,4) até a face interna em x=3,4.

| lateral | z ini | z fim | centro | altura | y ini | y fim | comprimento y |
|---|---|---|---|---|---|---|---|
| L | 23,51 | 25,49 | 24,500 | 1,99 | 10,03 | 113,98 | 103,95 |
| L | 20,61 | 22,61 | 21,605 | 2,00 | 10,03 | 113,98 | 103,95 |
| L | 17,71 | 19,70 | 18,705 | 2,00 | 10,03 | 113,98 | 103,95 |
| L | 14,80 | 16,79 | 15,800 | 1,99 | 10,03 | 113,98 | 103,95 |
| L | 11,89 | 13,89 | 12,895 | 2,00 | 10,03 | 113,98 | 103,95 |
| L | 9,00 | 11,00 | 10,000 | 1,99 | 10,03 | 113,98 | 103,95 |
| R | 23,51 | 25,49 | 24,500 | 1,99 | 10,03 | 113,98 | 103,95 |
| R | 20,61 | 22,61 | 21,605 | 2,00 | 10,03 | 113,98 | 103,95 |
| R | 17,71 | 19,70 | 18,705 | 2,00 | 10,03 | 113,98 | 103,95 |
| R | 14,80 | 16,79 | 15,800 | 1,99 | 10,03 | 113,98 | 103,95 |
| R | 11,89 | 13,89 | 12,895 | 2,00 | 10,03 | 113,98 | 103,95 |
| R | 9,00 | 11,00 | 10,000 | 1,99 | 10,03 | 113,98 | 103,95 |

Lado L: teias entre fendas 0,89, 0,91, 0,92, 0,91, 0,90 mm (nominal 0,90); fundo da fenda mais baixa em z 9,00; topo da mais alta em z 25,49; folga até a junta da tampa de cima (z=26) = 0,51 mm.

## 2. Passagem para a cavidade (o que está atrás da fenda)

Raio com passo de 0,05 mm em y no centro de cada fenda; passagem livre = 
nenhum sólido entre a parede e x = 4,8 (1,4 mm dentro da face interna).

| lateral | z centro | trechos fechados em y (mm) | livre de 104,00 mm |
|---|---|---|---|
| L | 24,500 | 20,80..29,20; 95,80..104,20 | 87,15 |
| L | 21,605 | 20,80..29,20; 95,80..104,20 | 87,15 |
| L | 18,705 | 20,80..29,20; 95,80..104,20 | 87,15 |
| L | 15,800 | — | 103,95 |
| L | 12,895 | — | 103,95 |
| L | 10,000 | — | 103,95 |
| R | 24,500 | 20,80..29,20; 95,80..104,20 | 87,15 |
| R | 21,605 | 20,80..29,20; 95,80..104,20 | 87,15 |
| R | 18,705 | 20,80..29,20; 95,80..104,20 | 87,15 |
| R | 15,800 | — | 103,95 |
| R | 12,895 | — | 103,95 |
| R | 10,000 | — | 103,95 |

Os trechos fechados são as **cunhas dos 4 M3 do topo** (blocos maciços 
de x=3,4 a 19,0 em y=25,0±4,2 e y=100,0±4,2, base reta em z 18,0), 
acrescentadas em `peca_lado()` depois do corte das fendas: a parede está 
vazada, mas a cunha encosta na face interna e fecha a saída nesses trechos. 
Com a base em z 18,0 (era 12,4 até 19/12/2026), as **3 fendas de cima** 
(z 17,71..25,49) ficam bloqueadas em 16,8 mm de cada 104,00 mm (87,20 mm 
livres, 83,8%); as 3 de baixo (z 9,00..16,79) ficam abaixo das cunhas e 
têm os 104,00 mm livres.

## 3. Volume e outras peças

| item | medido (mm³) | referência (mm³) | Δ |
|---|---|---|---|
| corpo | 62.321,41 | 67.807,44 (sem as 12 fendas) | -5.486,03 (-5,71 g de ABS) |
| tampa_topo | 26.014,20 | — | sem fenda; cresceu com os +30 mm (era 14.338,22 mm³ nos 89 mm) |
| traseira | 7.720,41 | — | sem fenda; 4.964,93 mm³ nos 89 mm (parede de 2,0, sem mudança) |
| tampa | 9.785,59 | — | sem fenda; 7.280,02 mm³, não muda (peça frontal) |

O corpo (150,0 × 38,0) mede 67.807,44 mm³ sem as fendas (exportado com `-D FENDA_N=0` em 19/12/2026) e 62.321,41 mm³ com elas; a perda das 12 fendas é 5.486,03 mm³ (5,71 g de ABS). As fendas vão a 104 mm de comprimento.

## 4. Estado

- **OK** — 6/6 fendas por lateral com altura, comprimento e banda 
  dentro da tolerância; passagem na parede em toda a fenda.
