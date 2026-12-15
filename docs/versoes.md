# Versões do gabinete

| versão | arquivo | o que é | estado |
|---|---|---|---|
| **v1** | `openscad/amp-case.scad` | case fechada: corpo + tampa com colmeia, 108,5 × 89,0 × 35,2 mm, placa 95 × 71 em z = 4 | fechada (13/12/2026), substituída |
| **v2** | `openscad/case-v2.scad` + `openscad/tampa-v2.scad` + `openscad/perfil-v2.scad` | 6 peças: base, 2 laterais, traseira (com recortes dos conectores), tampa de cima e tampa frontal; 110,9 × 89,0 × 35,0 mm; 4 M3 no topo | **atual**, fechada em CAD (14/12/2026) |
| — | `openscad/amp-case-v4.scad` | tentativa de chassi de 6 peças em ângulo reto, anterior à placa medida | absorvida pela v2; mantida como histórico |

## O que muda da v1 para a v2 (medido em 14/12/2026)

1. **Silhueta e altura:** de caixa retangular 108,5 × 89,0 × 35,2 mm para corpo
   com a silhueta da frente em toda a profundidade: 110,9 × 89,0 × 35,0 mm
   externo, cintura de 30,2, pontas em semicírculo R17,5, parede de 2,0 e piso
   interno plano em z = 6,4. Todo o corpo sai do mesmo contorno (`perfil-v2.scad`).
2. **Construção:** a v1 tinha corpo e tampa de cima. A v2 tem **6 peças** — base,
   duas laterais, traseira, tampa de cima e tampa frontal — com folga de 0,15 mm
   nas junções.
3. **Placa:** 95,3 × 70,4 × 1,0 mm medida em bancada, com 4 furos M2 em 88,9 ×
   58,8 entre periferias (centros 90,9 × 60,8). A v1 modelava 95 × 71 × 25
   estimado; a ficha de 95 × 88 foi descartada pela medição.
4. **Pots:** em placota vertical de 95,3 × 23,3 × 1,0 mm — trimpots de caixa
   verde, volume de 12 mm e os demais de 9,5 mm — e não em potenciômetros soltos
   no painel. Eixo dos knobs em z = 17,75 (piso 6,4 + 11,35 medidos).
5. **Frente:** tampa de 110,9 × 35,0 × 2,4 mm, cinco furos Ø8,4 com eixo em
   z = 17,75, campo rebaixado para 1,3 na face interna e sem anel de furos
   (decisão de 13/12/2026).
6. **Fixação:** 4 parafusos M3 no topo, roscando direto em buchas Ø7 das
   laterais; a tampa frontal é presa pelas 5 porcas dos pots; a placa pousa em
   4 colunas Ø6,4 × 4,0 mm com piloto M2.
7. **Laterais:** face interna reta em x = 3,4 nas duas pontas e 6 coves de
   0,68 mm de profundidade por lado (y 10..84, faixa z 11,4..23,6); a parede
   atrás das coves tem no mínimo **1,62 mm** (medido no STL; 3,4 da cunha menos
   0,68 da cove, mínimo nas pontas da faixa). Não há mais o reforço interno.
8. **Massa:** 61,66 cm³ (≈ 64 g de ABS a 1,04 g/cm³, 14/12/2026) contra
   74,7 cm³ (≈ 78 g, 12/12/2026) da v1.

## O que mudou em 14/12/2026 (correções)

Todas as linhas abaixo foram medidas nos STLs antes e depois; a conferência
reproduzível está em `docs/conferencia-pecas.md` (`tools/conferir_pecas.py`).

| item | antes | depois | motivo |
|---|---|---|---|
| piso da base | bloco cortado em z ≤ 5,41 (`dentro(..., FL+0,01)` com origem em −1) | **piso em z = 6,40**, placa de piso de 1,80 mm | o piso não existia: a base era só o aro da casca e as laterais/traseira ficavam 1,0 mm acima do vão. O canal da placota também não era cortado |
| colunas da placa | cilindro cheio de z 5,4 a 10,4 | **aparadas pelo contorno interno** | a coluna direita (x 102,98, raio 3,2) encostava na parede curva da ponta em z 6,4..7,1 (sobra de ~0,3 mm fora da cavidade, batia na lateral) |
| recorte da lateral | interseção com `corpo()` até y 87 e z 27 | bloco único **x ≤ 12, y 2,4..86,85, z 6,4..26**, com `corpo_lado()` (sem as colunas) | a lateral saía com 3 corpos (2 lascas soltas de 55,5 mm³ por lado) e sobrepunha a traseira (~446 mm³/lado) e a tampa de cima (~97 mm³/lado) |
| `$fn` do corpo | ausente (polígonos de 5–6 faces) | **`$fn = 48`** | o furo Ø3,4 da tampa de cima saía hexágono (inscrito 2,94 < M3 Ø3,0) e o Ø2,6 das buchas, pentágono (inscrito 2,10) |
| reforço das coves | anel interno de 1,0 mm em z 8..22,5 | **removido** | era redundante com a cunha (face reta até x 3,4) e a coluna direita batia nele (0,73 mm³); a parede sem ele tem no mínimo 1,62 mm atrás das coves |
| buchas da frente (4 M3) | 2 buchas horizontais Ø7 por lateral em z 13 e 22, x 6,5 / 104,4, e 4 furos escareados na tampa | **removidas**; tampa frontal presa pelas 5 porcas dos pots | a placota (95,3 mm, x 9,875..105,175, y 2,4..3,4) ocupa o vão entre as faces retas (104,1 mm) e as buchas entravam nela: 42,5 mm³ no lado direito (e 0,125 mm no esquerdo). Não há margem para bucha Ø7 nas pontas (a direita tem 2,3 mm entre a placota e a face reta) |
| buchas de topo | bucha Ø7 em x 6,5 com encosto de 0,4 mm na face reta | **pad até x 5,0** (PAD_H = 3,5) atrás de cada bucha | encosto passou de 0,40 para 2,00 mm; sólido contínuo da face reta até o furo (1,80 mm medidos); o pad não muda o exterior |
| canto da placota × tampa de cima | placota em x 105,17, z 29,4 batia na casca interna (z 29,06) | **alívio local** na tampa (x 104,4..105,4, y 2,55..3,95, z até 29,55) | 0,34 mm de interferência; o alívio deixa ≥ 0,7 mm de parede no canto |
| `placa-referencia.scad` | placa maior em y local 1,6 (furos M2 9,5 mm à frente das colunas); `montagem_x = 8,675` | placa em **y local 11,1** (no case y 13,5..83,9; furos em y 21,1 e 81,1) e `montagem_x = 9,875` | o modelo de referência não batia com as colunas do case; com a correção a placa não atravessa nenhuma peça (0,000 mm³) |
| parede traseira | só a casca, sem furos | **recortes dos conectores** (linha z 19,5, x da borda esquerda da placa MONT_X): KCD1 19×13 (x 15,875..34,875), XT60 16,2×8,4 centrado em 47,975 + 2 furos Ø2,7 a 20 mm, 3 RCA Ø8,2 em 64,875 / 79,875 / 94,875 | layout decidido em 12/12/2026 (`docs/lista-compra.md`); conferido por raio no STL (aberturas e furos medem o nominal) |
| nomes das laterais | `lado_esq` e `lado_dir` trocados | `lado_esq` em x 0..10; `lado_dir` em x 100,9..110,9 | as peças estavam nomeadas ao contrário |

As 6 peças somam **61 661 mm³** (61,66 cm³). A soma subiu em relação a 55 373 mm³
principalmente pela placa de piso da base (+8,5 cm³); as laterais caíram de
5 041,7 para 4 392,2 mm³ (saíram as buchas da frente e o reforço) e a traseira
de 5 842,5 para 4 737,5 mm³ (recortes).

## Conferência medida em 14/12/2026 (STLs em `models/v2/`)

Relatório completo e reproduzível: `docs/conferencia-pecas.md`. Todas as peças
têm 1 corpo e são watertight; a sobreposição máxima par a par é **0,000 mm³**;
a placa de referência não atravessa nenhuma peça (**0,000 mm³**) e a borda da
placota entra no canal do piso de 5,7..6,71 mm (placota em z 6,10).

| peça | limites medidos (mm) | dimensões (mm) | volume (mm³) | volume (cm³) |
|---|---|---|---|---|
| base | [3,97; 2,4; 0] – [106,93; 89,0; 10,4] | 102,96 × 86,60 × 10,40 | 28 484,67 | 28,48 |
| lado_esq | [0; 2,4; 6,4] – [10,0; 86,85; 26,0] | 10,00 × 84,45 × 19,60 | 4 392,21 | 4,39 |
| lado_dir | [100,9; 2,4; 6,4] – [110,9; 86,85; 26,0] | 10,00 × 84,45 × 19,60 | 4 392,16 | 4,39 |
| traseira | [0; 87,0; 6,4] – [110,9; 89,0; 35,0] | 110,90 × 2,00 × 28,60 | 4 737,51 | 4,74 |
| tampa de cima | [2,2; 2,55; 26,0] – [108,69; 87,0; 35,0] | 106,49 × 84,45 × 9,00 | 12 572,65 | 12,57 |
| tampa frontal | [0; 0; 0] – [110,9; 35,0; 2,4] | 110,90 × 35,00 × 2,40 | 7 081,81 | 7,08 |
| **total** | — | — | **61 661** | **61,66** |

61 661 mm³ a 1,04 g/cm³ (ABS) dão 64,1 g, isto é, **≈ 64 g de ABS** — sem
suporte e sem filamento de purga. Outros números da conferência: 8 furos M3
do topo com δ ≤ 0,025 mm; base da bucha de topo a 45,00° (z na face reta
14,90; topo 26,00); faces voltadas para baixo > 45°: 30 170 mm² nas 6 peças
(ver `docs/conferencia-pecas.md`, seção 6 — a tampa frontal é toda assento).

## Fixação — 4 M3 no topo + tampa frontal pelas porcas dos pots

Roscas direto no ABS, sem inserto (decisão de 12/12/2026).

- **4 no topo**, em (6,5 ; 25), (6,5 ; 70), (104,4 ; 25) e (104,4 ; 70):
  passam pela tampa de cima (furo Ø3,4) e rosqueiam em buchas Ø7 verticais no
  topo de cada lateral, até z 26,0, com a base cortada a 45° (plano que passa
  pelo eixo em z = 18; a base desce a z 14,5 do lado da parede). Furo Ø2,6 de
  z 19,6 a 26,0, com 6,4 mm de rosca. A tampa de cima tem 1,3–2,7 mm de parede
  curva no eixo do furo; a bucha fica a 2,0 mm da face reta (pad).
- **Tampa frontal**: presa pelas **5 porcas dos pots** (furos Ø8,4 no campo de
  parede cheia de 2,4 mm; o knob Ø15 cobre a porca AF10). Não há M3 na frente:
  a placota de 95,3 mm de largura ocupa o vão entre as faces retas (104,1 mm
  em z 13) e as buchas Ø7 em x 6,5 / 104,4 entravam nela (42,5 mm³ no lado
  direito). Ver "Pendências reais" para a alternativa.
- **Placa**: 4 colunas Ø6,4 × 4,0 mm (topo em z = 10,4, entram 1,0 mm no piso
  de 1,80 mm) com piloto M2 Ø1,9 × 3,9; as colunas são aparadas pelo contorno
  interno (a da direita encostava na parede curva da ponta).

## Pendências reais (14/12/2026)

- **Fixação da tampa frontal pelas porcas dos pots.** Depende de a rosca dos
  pots atravessar a tampa de 2,4 mm e a porca AF10 assentar; a caixa dos pots
  e o comprimento do eixo são provisórios (9,5 × 10 e 6 × 7). Validar na
  montagem. Se não servir, a alternativa é 4 M3 nas laterais com a placota
  recortada nos cantos (não modelado) — decisão do Ângelo.
- **Nenhuma peça impressa.** A folga de 0,15 das junções, o encaixe das 6
  peças, o corte a 45° das buchas de topo (para imprimir sem suporte) e as
  coves de 0,68 mm (parede mínima de 1,62 mm atrás delas) não foram
  verificados em impressão.
- **Comprimento dos parafusos.** Topo: 6,4 mm de rosca cega a partir de z 19,6,
  atrás de ~1,3 mm de tampa (furo Ø3,4); um M3×10 deve servir. Placa: piloto
  M2 cego de 3,9 mm. A `docs/BOM.md` ainda lista M3×10 e M2×8 da v1; fechar na
  prova de montagem.
- **Documentos da v1.** `docs/gabinete.md`, `docs/BOM.md` e
  `docs/lista-compra.md` mantêm números da v1 (78 g, 4 M3 no topo, placa
  95 × 88). Atualizar depois da prova de impressão.
- **Recorte dos conectores**: feito em 14/12/2026 com x medido da borda
  esquerda da placa (MONT_X = 9,875): KCD1 em 15,875..34,875, XT60 centrado em
  47,975, RCA em 64,875 / 79,875 / 94,875. Se o layout tiver de ser centrado
  no painel (55,45), deslocar −2,0 mm em x; hoje fica 2 mm à direita, alinhado
  à placa.

## Revisão das pendências de 13/12/2026

As pendências listadas na versão anterior deste arquivo estão fechadas ou não
se aplicam mais:

| pendência de 13/12/2026 | situação em 14/12/2026 |
|---|---|
| altura do eixo na placota (11,35 = centro) | fechada: eixo em z = 17,75 no case (piso 6,4 + 11,35) |
| profundidade/altura das caixas dos pots (9,5 × 10 provisório) | não bloqueia: a v2 dimensiona a cavidade pelo envelope da placota (95,3 × 23,3), não pela caixa dos pots |
| Ø e comprimento do eixo (6 × 7 provisório) | não bloqueia: o furo da tampa é Ø8,4 e o knob Ø15 fica por fora |
| largura da placota: 95,3 ou 94,0 | fechada: 95,3; vão interno de 100,5 em z 6,5 e folga de 0,5 no lado apertado |
| fixação da tampa frontal (furos M3) | mudou em 14/12/2026: os 4 M3 da frente saíram (a placota ocupa o vão); a tampa é presa pelas 5 porcas dos pots |
| alargar 4,15 mm para folgas simétricas | fechada: frente em 110,9; a placota fica 2,05 fora do centro do painel (grupo de knobs centrado) |
| 45° serve na impressora? bucha da frente de cima também corta na diagonal? | as buchas da frente não existem mais; o corte a 45° ficou só nas 4 buchas de topo, medido em 45,00°, ainda sem prova de impressão |
| furos da tampa de cima em 4,0 ou 6,5 / 104,4 | fechada: `TOPO_X = 6,5`, ou seja 6,5 e 104,4 |

## Conferência da placa dentro da case v2 (13/12/2026, histórico)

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
em z 6,4..7,4 naquele modelo) cabia; a **placota dos pots (95,3 × 23,3) não
cabia**. Na v2 fechada a placa pousa nas 4 colunas, com face em z 10,4.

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

Conferência no STL do corpo montado em 13/12/2026 (`renders/v2-corte-placa.png`,
corte em x = 54; raios no `p-montado.stl`):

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
