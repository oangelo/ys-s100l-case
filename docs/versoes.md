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

Causa: a silhueta de cápsula com cintura de 23,3 deixa só 20,9 de altura interna
no meio, e o fundo curvo sobe 4,8 no meio. A placa maior (95,3 × 70,4, em z
6,4..7,4) cabe; a **placota dos pots (95,3 × 23,3, de z 2,1 a 25,4) não cabe**.

Mínimo para caber: trecho reto do perfil ≥ 28,9 (23,3 + piso 2,4 + teto 2,4 +
0,8 de folga), piso interno plano em 2,4, largura ≈ 108,4 e placota 0,3 mais
alta. Isso elimina a cintura (perfil vira estádio) ou deixa 0,7 de cintura se a
case subir para 30,3.
