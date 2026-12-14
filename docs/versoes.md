# Versões do gabinete

| versão | arquivo | o que é | estado |
|---|---|---|---|
| **v1** | `openscad/amp-case.scad` | case fechada: corpo + tampa com colmeia, 108,5 × 89 × 35,2, placa 95 × 71 em z = 4 | fechada (13/12/2026), substituída |
| **v2** | `openscad/tampa-v2.scad` + `openscad/placa-referencia.scad` + base/laterais/traseira (a fazer) | case nova derivada da placa medida: placota de pots em pé, placa maior deitada a 18 mm do topo, tampa frontal de perfil curvo | **em projeto** |
| — | `openscad/amp-case-v4.scad` | tentativa de chassi de 6 peças em ângulo reto, anterior à placa medida | absorvida pela v2; mantida como histórico |

## O que muda da v1 para a v2

1. **Altura:** 35,2 → **28,0 mm**. Sai de `18 mm do topo → face de cima da placa maior`
   com placa sobre postes de 4 e tampa de 2,6.
2. **Placa:** 95,3 × 70,4 × 1,0 medida em bancada (a v1 usava 95 × 71 × 25 estimado),
   com 4 furos M2 em 88,9 × 58,8 entre periferias (centros 90,9 × 60,8).
3. **Pots:** em **placota vertical** de 95,3 × 23,3 × 1,0 na frente — trimpots de caixa
   verde, volume 12 mm e os demais 9,5 mm — e não em potenciômetros soltos no painel.
4. **Frente:** deixa de ser retângulo. Tampa de **23,3 de altura** (a mesma da placota, de
   2,1 a 25,4 no case), pontas em semicírculo R11,65 e cintura de 20,4 — cosseno elevado,
   derivada contínua —, eixo dos knobs no centro exato do perfil, campo rebaixado para
   1,3 na face interna. Sem anel de furos (decisão de 13/12/2026).
5. **Knobs:** Ø15, centrados na tampa (margens de 9,03 do knob à borda), obrigando a
   montagem a sentar em x = 8,675 no case.

## Pendências que separam a v2 do fechamento

- altura do eixo na placota (modelo usa 11,35 = centro); profundidade/altura das caixas
  dos pots (9,5 × 10 provisório); Ø e comprimento do eixo (6 × 7 provisório);
- largura da placota: 95,3 com sobra de 1,3 à direita, ou 94,0;
- fixação da tampa frontal (furos M3 ficam para quando a base e as laterais existirem);
- decidir se a caixa alarga 4,15 mm para folgas simétricas da placa (hoje 4,67 / 0,53).

## Conferência da placa dentro da case v2 (13/12/2026)

Modelo `openscad/placa-referencia.scad` colocado em y +2,4 e z +2,4 (face da
placota encostada na tampa, piso = z 0 da case). Corte em x = 54
(`renders/v2-corte-x54-placa.png`) e raios medidos no STL do corpo.

| o que | medido | precisa | resultado |
|---|---|---|---|
| teto da cavidade no meio (x=54) | 23,30 | 25,40 (topo da placota) | **2,10 mm de interferência** |
| piso interno no meio (x=54) | 4,80 (curva do offset) | 2,10 (base da placota) | **2,70 mm da placota enterrada** |
| largura interna em z=2,1 | 90,8 (94,6 externo − 2×2,4) | 95,3 | **4,5 mm estreito** |
| face da placota em y | 2,40 | 2,40 + folga | 0 mm de folga |

Causa: a silhueta de cápsula com cintura de 23,3 deixava só 20,9 de altura
interna no meio, e o fundo curvo subia 4,8 no meio. A placa maior (95,3 × 70,4,
em z 6,4..7,4) cabia; a **placota dos pots (95,3 × 23,3) não cabia**.

### Resolvido em 13/12/2026 — a frente cresceu e a silhueta ficou

Decisão do Ângelo: *"aumenta frente, para caber, mantém a silhueta"*. O perfil
não mudou de família (cosseno elevado com derivada contínua + pontas em
semicírculo); só cresceu e o piso interno virou plano.

| parâmetro | v2 antiga | v2 atual |
|---|---|---|
| largura externa PW | 107,9 | **110,9** |
| altura externa PH | 28,1 | **35,0** |
| cintura PHC | 23,3 | **30,2** |
| ponta PR | 14,05 | **17,5** |
| parede da casca | 2,4 | **2,0** |
| piso interno | curvo (offset) | **plano em FL = 6,4** |
| eixo dos knobs | 14,05 | **17,75** (eixo real dos pots) |
| placa no case | x 8,675 | **x 9,875** |

Conferência no STL do corpo montado (`renders/v2-corte-placa.png`, corte em
x = 54; raios no `p-montado.stl`):

| o que | medido | precisa | folga |
|---|---|---|---|
| teto da cavidade na faixa da placa | 30,6 | 29,4 (topo da placota) | **+1,2** |
| vão interno em z = 6,5 | 100,5 | 95,3 | **+5,2** |
| vão interno em z = 6,9 | 101,2 | 95,3 | +5,9 |
| piso interno (plano) | 6,4 | 6,1 (base da placota) | canal de 1,7 × 0,7 no piso |
| colunas (assento da placa) | topo 10,4 | 10,4 | 0 |

A placota ficou 2,05 para a direita do centro do painel porque o grupo de
knobs foi centrado (os pots não estão centrados na placota: 3,4 à esquerda
do primeiro contra 6,3 à direita do último). Custa 1 mm de cada lado na
largura; a alternativa era o grupo de knobs sair 2 mm fora de centro.

Peças (todas watertight, medidas nos STL):

| peça | dimensões | volume |
|---|---|---|
| frente (`tampa-v2`) | 110,90 × 35,00 × 2,40 | 6,90 cm³ |
| base (piso + 4 colunas) | 101,33 × 86,60 × 10,40 | 19,95 cm³ |
| lateral esq / dir | 12,00 × 86,60 × 23,93 | 3,30 cm³ cada |
| traseira | 110,90 × 2,00 × 28,60 | 5,84 cm³ |
| tampa de cima | 106,49 × 84,45 × 9,00 | 12,58 cm³ |
| **montado** | 110,90 × 86,60 × 35,00 | 67,10 cm³ |

Total das 6 peças ≈ 51,9 cm³ ≈ **64 g de PLA**.

### Fixação — 8 M3, dois eixos independentes

- **4 na frente**: (6,5 ; 9) e (6,5 ; 26), espelhados. Atravessam o painel e
  rosqueiam em buchas Ø7 horizontais das laterais (medido: bucha de y 2,4 a
  8,9 em x ±6,5).
- **4 no topo**: em (4,0 ; 25) (4,0 ; 70) e espelhados, dentro de buchas Ø7
  verticais no topo de cada lateral (medido: z 18,0 a 26,5). Furo Ø3,4 na
  tampa de cima, passante.
- **Placa**: 4 colunas Ø6,4 de 4,0 de altura (topo em 10,4) com piloto M2
  Ø1,9 × 3,9 — as colunas **não** sobem até o teto, para o parafuso do topo
  não cair no mesmo eixo.

### Referência visual (14/12/2026)

`docs/referencia-design.jpg` — render de três vistas de outro amplificador,
guardado só como linguagem de forma (silhueta côncava, cinco knobs alinhados,
pés, parafusos de tampa). As cotas da imagem são aproximadas (≈120 × 80 × 34,
passo ≈24) e de outro produto: **nenhuma medida deste projeto saiu dela**.

`docs/referencia-design-painel.jpg` — vista de três quartos de um AMP-15, sem
cotas: painel escovado como barra autônoma, tampa de madeira, dois knobs grandes
nas pontas e display circular central. Serve pela leitura do painel como peça
separada e pelo contraste de acabamento; o layout de dois knobs não se aplica
(a placa tem cinco pots em linha).

