# BOM — gabinete YS-S100L 2.1

Lista de material para montar o gabinete completo: peças impressas, ferragens,
conectores de painel e cabos. Revisão de **19/12/2026** (peças impressas e
parafuso do topo atualizados para a v2; preços dos conectores de 13/12/2026).

Preços de listagem no AliExpress Brasil medidos em **13/12/2026** (RCA CMC e KCD1
reconferidos; ferragens e plugues medidos nesta data). Não é orçamento fechado:
frete, imposto e variação de anúncio não estão incluídos. **Quem fecha a compra é
o Angelo.**

## A. Peças impressas (ABS)

| # | peça | qtd | volume | massa ABS | arquivo | observação |
|---|---|---|---|---|---|---|
| A1 | corpo (U: base + 2 laterais) | 1 | 56,88 cm³ | 59,2 g | `models/v2/corpo.stl` | 4 colunas M2 · 4 torres Ø8,4 do piso à tampa (piloto z 16,0) · colmeia toda aberta (42 hex/lado, teia vertical 3,0) |
| A2 | traseira | 1 | 7,42 cm³ | 7,7 g | `models/v2/traseira.stl` | recortes KCD1, XT60, 3 RCA |
| A3 | tampa de cima | 1 | 19,27 cm³ | 20,0 g | `models/v2/tampa_topo.stl` | 4 M3 do topo Allen (contrabaixo z 34,1) · sem colmeia (z 32..38) |
| A4 | tampa frontal | 1 | 9,57 cm³ | 9,9 g | `models/v2/tampa.stl` | 5 furos Ø8,4 + 2 M3 escareados |
| A5 | pés | 4 | 4 × 0,27 cm³ | 1,3 g (TPU) | `models/v2/pes-4x.stl` | TPU 95A, Ø10 × 3,5 |

Total em ABS: **93,13 cm³ ≈ 96,9 g** (soma das 4 peças, medido no STL em
20/12/2026, com OB_D 103,1). Os pés são TPU 95A (≈ 1,3 g). Sem link — o filamento já está na
bancada. A v1 (corpo 54,9 cm³ + tampa 18,7 cm³, ~78 g) está substituída; os
STLs v1 foram removidos do repo (o `openscad/amp-case.scad` fica).

## B. Ferragens

| # | item | qtd | especificação | preço medido | link |
|---|---|---|---|---|---|
| B1 | parafuso **M3×16 Allen DIN 912**, A2, cabeça cilíndrica Ø5,5 × 3,0 | 4 | 4 M3 do topo: 2,1 mm de furo livre no cilindro + 13,9 mm de rosca no piloto; contrabaixo Ø6,0 fundo z 34,1; **era DIN 7985 (panela) até 20/12/2026** e M3×10 até 19/12/2026 | preço do lote M3×10 medido em 13/12: R$ 11,90 / 50 un. — **confirmar a variante M3×16** | https://pt.aliexpress.com/item/1005006889828011.html |
| B2 | parafuso auto-atarraxante M2×8, cabeça panela | 4 | prende a placa nos 4 postes, piloto Ø1,9 | R$ 6,59 / lote (30–100 un.) | https://pt.aliexpress.com/item/1005005605976421.html |
| B3 | parafuso **M3×8 Allen DIN 7991**, cabeça escareada 90° Ø6,0, A2 | 2 | tampa frontal, 1 por ponta em x 12,0 / 133,0, bucha Ø5, piloto Ø2,6 cego 5,6 mm | — | falta orçar |

Sem inserto roscado (decisão de 12/12): M3 rosca no próprio ABS. Rosca formada
uma vez; na primeira montagem apertar sem forçar, senão o piloto espanou.

## C. Painel elétrico

| # | item | qtd | especificação | preço medido | link |
|---|---|---|---|---|---|
| C1 | tecla KCD1 gangorra, 3 pinos, com LED | 1 (lote de 4) | 21 × 15, corte 19 × 13, **variante 12 V**, 6 A/250 V | R$ 11,03 / 4 un. | https://pt.aliexpress.com/item/1005005531895065.html |
| C2 | RCA fêmea de painel, corpo metálico cobre banhado a ouro (CMC) | 3 (2 pares = 4 un.) | rosca M8, furo Ø8,2; um por caixa: L, R, sub | R$ 28,10 / par | https://pt.aliexpress.com/item/1005008621412888.html |
| C3 | XT60E-M de embutir | 1 | recorte 16,2 × 8,4; furos M2,5 a 20 mm | — | **já em mãos** |

## D. Cabos e consumíveis

| # | item | qtd | especificação | preço medido | link |
|---|---|---|---|---|---|
| D1 | plugue RCA macho de solda, banhado a ouro | 3 (2 pacotes de 2) | cabo das caixas; 2 fios por plugue | R$ 20,45 / pacote de 2 | https://pt.aliexpress.com/item/1005011549661832.html |
| D2 | fio 1,5 mm² (AWG 14), vermelho + preto | ~0,5 m de cada | entrada 12 V / 16,7 A — **conferir na bancada** | — | já em mãos (conferir) |
| D3 | fio 0,75–1,0 mm² para alto-falante | ~1 m | 2 fios por RCA, ~8 mm de folga interna | — | já em mãos (conferir) |
| D4 | solda, termorretrátil, abraçadeira | — | montagem | — | consumível de bancada |

## E. Itens do sistema que não são do gabinete

| item | especificação | situação |
|---|---|---|
| placa YS-S100L | 2.1, 50 + 50 + 100 W, 95 × 71 × 25 | já em mãos |
| fonte 12 V | ≥ 200 W (16,7 A no barramento) | **verificar modelo e potência** |
| cabo de força da fonte | XT60 macho no lado do cabo | verificar se casa com o XT60E-M |

## Total a comprar

| item | preço |
|---|---|
| C2 RCA CMC (2 pares) | R$ 56,20 |
| C1 KCD1 12 V com LED (4 un.) | R$ 11,03 |
| B1 M3×16 (50 un.) | R$ 11,90 (preço do anúncio p/ M3×10 em 13/12; confirmar ×16) |
| B2 M2×8 auto-atarraxante (lote) | R$ 6,59 |
| D1 plugue RCA macho (2 pacotes de 2) | R$ 40,90 |
| **total (sem frete)** | **R$ 126,62** |

Alternativa mais barata em C2: RCA de zinco banhado a ouro, R$ 14,34 o par
(https://pt.aliexpress.com/item/1005011802123466.html) — economiza R$ 27,52 e
troca corpo metálico por chapa fina. Não recomendado para o sub.

## Notas de montagem

- **LED da tecla**: o mesmo KCD1 existe em 12 V, 24 V e 220 V; só o resistor
  interno muda. Fonte é 12 V — comprar a variante **12 V**.
- **Corrente**: 200 W / 12 V = 16,7 A. DC-022 (2–3 A) e DC-099 não servem; por
  isso XT60. Fio 1,5 mm² até ~3 m; 2,5 mm² acima disso.
- **RCA e corrente**: RCA de painel comum é 2–3 A; o sub de 100 W em 4 Ω puxa
  5 A. Com corpo metálico e cabo curto passa em uso doméstico. Se exigir, a troca
  é furo de Ø13 por saída (SP13 2 pinos, 13 A, R$ 17,09 o par,
  https://pt.aliexpress.com/item/1005008582498186.html) — muda o modelo.
- **Crimpagem**: os plugues RCA de cabo (D1) são de solda; os de painel (C2) já
  saem com terminal de solda.

## Pendências antes de imprimir

1. **Furação da placa** — os 4 furos M2 estão modelados em 5 mm de cada borda
   (`m2_pos`), valor provisório; medir na placa antes de imprimir.
2. **Profundidade da placa** — modelo usa 71 mm (medido); a ficha do fabricante
   declara 88 mm. Se for 88, a cavidade de 83 não serve.
3. **Rosca dos RCA** — o modelo tem furo Ø8,2 (M8). Se o par comprado vier com
   rosca M9,5, é trocar um parâmetro no `.scad` e reexportar.
