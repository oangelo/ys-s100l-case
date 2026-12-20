# Estudo de cotas — gabinete do YS-S100L (2.1, 50+50+100 W)

Dados de entrada informados pelo Angelo em 12/12/2026, com paquímetro na mão:

- envelope pretendido: **95,0 × 71,0 × 27,4 mm**
- 5 potenciômetros, eixo **Ø6,0**
- porca de fixação: **10 mm entre faces (AF10), 3,0 mm de espessura**
- leituras acumuladas de periferia externa a periferia externa:
  **26,0 / 44,0 / 62,5 / 80,3 mm**

**Fechado em 12/12/2026 com D = 12,0 e E = 87,0 (medidos da borda esquerda da placa):**
centros **12,0 / 32,0 / 50,0 / 68,5 / 86,3**. As quatro leituras 26/44/62,5/80,3
reproduzem exatamente essa série (span da borda esquerda do pot 1 até a borda direita
de cada pot). E medido 87,0 contra 86,3 calculado: 0,7 mm de folga de leitura.
O grupo **não é centrado**: 9,0 mm de margem à esquerda e 5,7 mm à direita.
Passo médio D→E: 18,75 mm.

## 1. Frente — 5 knobs

O span medido inclui o diâmetro do pot nas duas pontas, então o passo centro a centro é
a leitura menos 6,0 mm:

| leitura | centro a centro | passo |
|---|---|---|
| 26,0 | 20,0 | 20,0 (volume → 1º) |
| 44,0 | 38,0 | 18,0 |
| 62,5 | 56,5 | 18,5 |
| 80,3 | 74,3 | 17,8 |

- span centro a centro: **74,3 mm**
- span ponta a ponta: **80,3 mm** → margem lateral `(95,0 − 80,3) / 2` = **7,35 mm** nos dois lados
- centros, se o grupo é centrado: **10,35 / 30,35 / 48,35 / 66,85 / 84,65**
- passo médio dos quatro menores: **18,1 mm**; o vão do volume é 20,0, coerente com o knob maior
- porca AF10 → circunscrito `10 / cos30°` = **11,55 mm**; folga livre entre porcas a 18,1: **6,5 mm**
- knobs medidos em 20/12/2026 (Angelo): **Ø15,0 × 15,5** nos quatro menores e **Ø20,5 × 17,0** no
  volume — cobrem 5,5 mm a mais de aba que o Ø11,55 da porca; no painel (MONT_X 26,925) os knobs
  ocupam x 27,57..120,18, sobrando 27,57 / 24,83 nas pontas (ver `tampa-v2.scad`).

**Conferência:** os quatro números fecham com 5 pots de Ø6 em passo ~18,1 e margem simétrica.
A leitura é compatível com "periferia externa inicial → periferia externa final".

## 2. Altura

Eixo dos pots a **13,7 mm da base** (informado 12/12/2026: "os pots tão no meio da altura").
Isso fecha a pilha com a placa de 25,0 centrada:

`1,2 (fundo) + 25,0 (placa) + 1,2 (tampa) = 27,4`, e o eixo cai em `1,2 + 12,5 = 13,7`.

Consequência: 1,2 mm de folga acima do dissipador — a tampa tem de ser plana nessa face
(sem nervura, sem aba de encaixe, sem gaxeta). A porca AF10 centrada em 13,7 deixa
7,9 mm livres até as bordas superior e inferior.

## 3. Profundidade — o problema

A placa ocupa os 71 mm inteiros. Qualquer conector de painel precisa de 18 a 25 mm
**atrás** da face traseira:

- botão Ø16 (trava): ~18 mm
- GX12-2 (fonte): ~25 mm
- banana 4 mm: ~20 mm
- DC-099 5,5×2,5: ~20 mm

Consequência: com 71 mm de profundidade interna não existe espaço para painel traseiro
com conectores. Opções:

1. **Baia traseira de 25 mm** (recomendada): interna 95 × 96 × 27,4, externa ~99 × 101 × 32.
   A placa fica no miolo, os conectores de painel na parede de trás, com folga para solda.
2. **Manter os conectores da própria placa** (DC jack e terminais de parafuso) passando por
   recortes na parede de trás: 71 mm bastam, mas o botão de ligar não cabe — o corpo dele
   invade a área da placa.
3. **Conector rente/em L**: mantém ~80 mm, mas perde a troca fácil de cabo e a robustez.

## 4. O que falta medir

Diagrama de campo: `docs/medidas-a-medir.png` (A a E).

1. Ø externo da rosca do busto do pot (com a porca fora) e comprimento livre da rosca.
2. Altura do eixo acima da base da placa (para posicionar os furos na vertical).
3. Borda da caixa → centro do 1º pot e → centro do 5º pot (fecha a cadeia de cotas).
4. Base da placa ao topo do dissipador (confirma os 25 mm) e altura da placa sobre o piso.
5. Traseira da placa: posição e largura do DC jack e dos terminais; se vão ser dessoldados.
