# Versões do gabinete

| versão | arquivo | o que é | estado |
|---|---|---|---|
| **v1** | `openscad/amp-case.scad` | case fechada: corpo + tampa com colmeia, 108,5 × 89,0 × 35,2 mm, placa 95 × 71 em z = 4 | fechada (13/12/2026), substituída |
| **v2** | `openscad/case-v2.scad` + `openscad/tampa-v2.scad` + `openscad/perfil-v2.scad` + `openscad/pe-v1.scad` | 4 peças: corpo (base + 2 laterais numa peça), traseira (com recortes dos conectores), tampa de cima e tampa frontal; 115,05 × 119,0 × 35,0 mm (38,5 com os pés; profundidade +30,0 em 16/12/2026); 6 M3 (4 no topo + 2 na frente, 1 por ponta), rosca direto no ABS; 4 assentos Ø12 para pés Ø10 × 3,5 separados; colmeia de hexágonos nas laterais (5,0 entre faces planas, teia 1,5); placa/placota recuada 2,4 mm da tampa (y 4,8) para as porcas dos pots | **atual**, fechada em CAD (17/12/2026) |
| — | `openscad/amp-case-v4.scad` | tentativa de chassi de 6 peças em ângulo reto, anterior à placa medida | absorvida pela v2; mantida como histórico |

## O que muda da v1 para a v2 (medido em 14/12/2026)

1. **Silhueta e altura:** de caixa retangular 108,5 × 89,0 × 35,2 mm para corpo
   com a silhueta da frente em toda a profundidade: 115,05 × 89,0 × 35,0 mm
   externo (110,9 até 15/12/2026; a frente cresceu 4,15 para os knobs
   centrados e as buchas M3 da frente), cintura de 30,2, pontas em semicírculo
   R17,5, parede de 2,0 e piso interno plano em z = 6,4. Todo o corpo sai do
   mesmo contorno (`perfil-v2.scad`).
2. **Construção:** a v1 tinha corpo e tampa de cima. A v2 nasceu com 6 peças —
   base, duas laterais, traseira, tampa de cima e tampa frontal; em 15/12/2026 a
   base e as duas laterais passaram a ser **uma peça em U** (4 peças no total),
   com folga de 0,15 mm nas juntas em y e contato de assento no resto.
3. **Placa:** 95,3 × 70,4 × 1,0 mm medida em bancada, com 4 furos M2 em 88,9 ×
   58,8 entre periferias (centros 90,9 × 60,8). A v1 modelava 95 × 71 × 25
   estimado; a ficha de 95 × 88 foi descartada pela medição.
4. **Pots:** em placota vertical de 95,3 × 23,3 × 1,0 mm — trimpots de caixa
   verde, volume de 12 mm e os demais de 9,5 mm — e não em potenciômetros soltos
   no painel. Eixo dos knobs em z = 17,75 (piso 6,4 + 11,35 medidos).
5. **Frente:** tampa de 115,05 × 35,0 × 2,4 mm, cinco furos Ø8,4 com eixo em
   z = 17,75, campo rebaixado para 1,3 na face interna e sem anel de furos
   (decisão de 13/12/2026).
6. **Fixação:** 8 parafusos M3 na primeira v2 (4 no topo em buchas Ø7 das
   laterais, tampa de cima puxa o corpo contra a base, e 4 na frente em buchas
   horizontais Ø5 das laterais, tampa frontal); em 16/12/2026 a frente passou
   a **1 M3 por ponta** (2 no total, em z 17,75) e o total a **6 M3**. A placa
   pousa em 4 colunas Ø6,4 × 4,0 mm com piloto M2.
7. **Laterais:** face interna reta em x = 3,4 nas duas pontas e 6 coves de
   0,68 mm de profundidade por lado (y 10..84, faixa z 11,4..23,6) — trocadas
   em 16/12/2026 por 6 fendas passantes por lado (ver seção própria); não há
   mais o reforço interno.
8. **Massa:** 70,60 cm³ (≈ 73,4 g de ABS a 1,04 g/cm³, 15/12/2026) contra
   74,7 cm³ (≈ 78 g, 12/12/2026) da v1.

## 17/12/2026 — porcas dos pots: placa/placota recuada 2,4 mm (y 4,8)

Medição do Ângelo no pot real: a porca de fixação é **AF10 × 2,3 mm** (não
3,0, como o registro de 12/12) e o eixo do pot tem **11,5 mm** da face frontal
da placota até a ponta. Com a porca de 2,3 a tampa de 2,4 não recebe recesso
cego (sobraria 0,1 mm de parede): as opções estudadas foram (i) recuar a placa
2,4 e não tocar na tampa, (ii) recuar 1,3 e fazer recesso cego Ø13 × 1,1 e
(iii) só o furo Ø13 passante, com a placa onde estava. **Decisão do Ângelo:
(i)** — a frente fica intacta.

Modelo de referência (`placa-referencia.scad`): as porcas dos 5 pots passaram a
ser representadas (hexágono AF10 → circunscrito Ø11,547, furo Ø7,4, espessura
2,3 em `porca_h`), encostadas na face frontal da placota; o busto Ø7 foi
estendido para atravessá-las (`rosca = 2,3`, provisório) e `eixo_c` passou a
11,5. Medido: com a placa em y 2,4 as porcas ocupavam y 0,1..2,4 e a colisão
com a tampa era de **359,1 mm³** (71,8 por porca).

O que mudou em `case-v2.scad` e `tools/conferir_pecas.py`:
- `PLACA_Y = PT + 2,4 = 4,8` (a face frontal da placota era 2,4, encostada na
  tampa); `postes_y` = 23,5 / 84,3 (eram 21,1 / 81,9);
- canal da borda inferior da placota no piso: y 4,8..6,5 (era 2,4..4,1);
- `placa_ys()` e o `PLACA_Y` do conferir_pecas acompanham (placa maior em
  y 15,9..86,3, era 13,5..83,9);
- a tampa frontal fica **intacta** (5 furos Ø8,4, nenhum recesso).

Consequências: folga placa ↔ face interna da traseira **30,7 mm** (era 33,1);
o eixo sai 6,7 mm à frente da face externa da tampa (era 9,1 com a placa em
2,4) — o furo do knob de referência (src/files) tem 8,3 mm de fundo; as porcas
ficam em y 2,5..4,8, com 0,1 mm atrás da face interna da tampa.

Medido por booleano OpenSCAD nos STLs exportados: placa + placota + pots de
referência (com as porcas) em y 4,8 × corpo, traseira, tampa de cima e tampa →
interseção **vazia** nos quatro; canal novo vazio e a posição do canal antigo
agora sólida (11,9 mm³ medidos em x 50..60); coluna da frente-esquerda em
(14,15 ; 23,5): piloto Ø1,9 vazio de z 6,5 a 10,4, topo da coluna em z 10,4.

`models/v2/corpo.stl` refeito (9 774 faces, 50 970,42 mm³ — o volume não muda,
só as colunas e o canal andaram em y); os outros três STLs não mudam.

**Conferência refeita no mesmo dia** (`conferir_pecas.py`, `conferir_fendas.py`,
`conferir_pes.py`): 7 checks OK, 4/4 watertight com 1 corpo, sobreposição
par a par 0,000 mm³, 6/6 eixos M3, placa × peças **0,000 mm³**, canal 0/5832
pontos, fendas dentro da tolerância. Os STLs de `models/v2/` saíram
reexportados (corpo 9 774 faces, 50 970,42 mm³; traseira, tampa de cima e
tampa com o mesmo volume).

Ambiente desta máquina (para repetir): o OpenSCAD 2026.07.26 no backend
padrão (Manifold) exporta a malha com junções em T — o trimesh 5.2.1 dá a
traseira como não-watertight (19 corpos) — e o `pe-v1.scad` (rotate_extrude com
vértice no eixo) sai com 256 triângulos de área zero (768 faces em vez de 512);
a conferência rodou com um wrapper `openscad --backend=CGAL "$@"` em
`YS100_OPENSCAD` e com os STLs dos pés de 16/12 (mesma geometria, 512 faces;
`conferir_pes.py --sem-exportar`). O `rtree` 1.4.1 (exigido pelo trimesh nas
consultas de raio/contém) foi instalado com
`pip install --user --break-system-packages rtree`.

## 16/12/2026 — profundidade 119,0 mm (+30,0 para os conectores da traseira)

Decisão do Ângelo (16/12/2026): *"a parede de trás ... os conectores não vão
ter espaço, vão ficar muito perto da placa. vamos dar 3 cm de folga, aumentar
o comprimento."* A placa termina em y 83,9 e a face interna da traseira estava
em y 87,0 — **3,1 mm de folga**. A profundidade externa (`OB_D`) passou de
**89,0 para 119,0 mm**; frente, placa e furos dos knobs não mudam (a placa
continua em y 13,5..83,9). A folga placa ↔ face interna da traseira vai a
**33,1 mm**.

O que mudou em `case-v2.scad`:
- traseira em y 117..119; vão interno y 2,4..117,0; recortes dos conectores
  acompanham a parede (TRAS_Z e X inalterados);
- fendas laterais: `FENDA_Y1 = OB_D − PAR − 3,0` = 114,0 (mantém 3,0 mm antes
  da face interna); vão até y 113,98 (**103,95 mm** de comprimento);
- 4 M3 do topo: o par traseiro saiu de y 70 para **100,0** (`TOPO_Y =
  [25,0, OB_D − 19,0]`), mantendo 19,0 mm até a borda externa de trás; as
  cunhas acompanham (y 95,8..104,2);
- pés: o par traseiro saiu de y 74 para **104,0** (`PES_Y = [15,0, OB_D −
  15,0]`), mantendo 15,0 mm de cada borda; pegada 71,05 × 89,0 mm.

Medido nos STL (16/12/2026, `docs/conferencia-pecas.md`):
- 7 checks OK: 4/4 watertight com 1 corpo, sobreposição 0,000 mm³, 6 eixos M3
  (δ máx 0,025 mm), placa 0,000 mm³, cunha 8,40/12,80 mm, base 45,00°,
  faces para baixo >45° 43 715 mm²;
- volumes: corpo 50 970,43 mm³; traseira 4 964,93; tampa de cima 19 008,38;
  tampa 7 280,02; total **82 223,76 mm³** (82,22 cm³ ≈ **85,5 g** de ABS);
- bbox: corpo 115,05 × 116,60 × 26,00; traseira 115,05 × 2,00 × 28,60;
  tampa de cima 110,64 × 114,45 × 9,00; tampa 115,05 × 2,40 × 35,00;
- assentos: 4/4 em (22,000 ; 15,000), (22,000 ; 104,000), (93,050 ; 15,000) e
  (93,050 ; 104,000), Ø12,00, face z=0 (`docs/conferencia-pes.md`);
- fendas: 12/12 com 103,95 mm em y (10,03..113,98), altura 1,99..2,00, teias
  0,89..0,92; passagem livre 87,15 mm nas 5 de cima (cunhas em y 20,8..29,2 e
  95,8..104,2) e 103,95 mm na de baixo; perda **5 810,65 mm³** (corpo sem
  fendas 56 781,08 mm³, exportado com `FENDA_N=0`);
- renders `pes-*`, `cor-*` e `cor-lado-*` refeitos com a profundidade nova.

**Pendência:** a folga de 33,1 mm e o comprimento dos conectores/fios não foram
conferidos contra o hardware montado; conferir na prova de montagem o alcance
dos conectores da traseira e o assentamento dos pés atrás.

## 16/12/2026 — frente com 1 M3 por ponta (2 no total, em z 17,75)

Pedido do Ângelo: *"na frente, vamos colocar apenas um parafuso."* Medido que
um M3 único no centro da frente não cabe com a placa atual: em x=57,525 o
painel tem z 2,4..32,6, a placota atrás ocupa z 6,1..29,4 e deixa 3,2 mm acima
e 3,7 mm abaixo (menos que o escareado Ø6); na linha dos knobs (z 17,75) o
centro cai dentro do furo Ø8,4 do 3º pot. Ficou **1 M3 por ponta**: 2 no
total, em (5,0 ; 17,75) e (110,05 ; 17,75), na linha dos knobs.

O que mudou:
- `case-v2.scad`: `FRENTE_Z = 17,75` (era lista `[12,0, 23,0]`);
  `buchas_frente()` e `peca_lado()` ficam com uma bucha Ø5 e um piloto Ø2,6
  por lateral (cego, fundo em y 8,3; M3×8 escareado). As fendas não mudam:
  bucha em y 2,4..9,4 e fendas em y 10..84.
- `tampa-v2.scad`: 2 furos M3 Ø3,4 escareados (um por ponta) em z 17,75; o
  rebaixo interno de 1,3 mm ganhou **pad Ø8 de espessura cheia** em volta dos
  2 furos. Sem ele, em z 17,75 a borda do rebaixo fica a ~1 mm do eixo e o
  furo se abre na face de trás (a medição do furo Ø3,4 deu 6,8 mm de largura
  antes do pad; com o pad, 3,4).

Medido nos STL (16/12/2026, `docs/conferencia-pecas.md`):
- 6/6 eixos M3 (4 topo + 2 frente) passantes, δ máx 0,025 mm; frente:
  (5,00; 17,75) e (110,05; 17,75) com δ 0,000 mm, furo Ø3,40, bucha Ø2,60,
  piloto fundo y 8,30 / parede 1,10 mm, escareado 90° Ø6;
- 7 checks OK (check 3 agora 6 eixos); faces >45°: 33 251 mm² (era 33 271);
- corpo 39 933,82 mm³ (era 40 112,04; −178,22 mm³ = remoção de 2
  buchas/pilotos); tampa 7 280,02 mm³ (era 7 179,64; +100,38 = 2 furos a menos
  + pads); total **66 516,99 mm³** (66,52 cm³ ≈ 69,2 g; era 66 594,82);
- relatório das fendas refeito no STL atual: as medidas das fendas não mudam;
  a perda das fendas segue 4 050,89 mm³;
- renders refeitos com a frente de 2 M3; `renders/cor-frente-reto.png`
  (câmera az=0, el=0) é a vista frontal reta e mostra os 2 M3 nas pontas.

**Pendência:** a tampa presa só por 2 M3 (1 por ponta) e o pad Ø8 não foram
verificados em impressão; conferir o assento da cabeça escareada M3×8 no cone
e que a tampa não gira/junta ao apertar. O M3×8 continua o comprimento certo
(2,4 de tampa + 5,6 de rosca útil no piloto cego de 6,0).

## 16/12/2026 — laterais vazadas: 6 fendas passantes por lado

Pedido do Ângelo (16/12/2026): trocar as linhas decorativas das laterais por
vazado para o ar entrar, com as linhas um pouco mais grossas e indo de mais
embaixo até mais em cima.

Substituído o bloco `COVE_*` / `coves_laterais()` por `FENDA_*` /
`fendas_laterais()` em `case-v2.scad`: 6 fendas passantes por lateral, slot
retangular com pontas arredondadas (r 1,0), ao longo de y 10..84, altura 2,0
(era Ø1,4 nas coves), teia 0,9 (passo 2,9), banda z 9,0..25,5. Corte de
x = −0,5 a 3,45: atravessa a casca e a face interna reta em x=3,4, abrindo
na cavidade.

Limites da banda:
- topo 25,5 (0,5 abaixo de z=26) para não invadir a junta da tampa de cima
  (z=26); acima disso a fenda teria de ser cortada também na `tampa_topo`;
- fundo 9,0: a face interna reta em x=3,4 só existe de z 8,93 a 26,07; abaixo
  disso a chapa tem 1,0–1,2 mm e a aba inferior ficaria fina.

Atrás das fendas, as cunhas dos 4 M3 do topo (blocos maciços de x=3,4 a 17,5
em y 25,0±4,2 e 70,0±4,2) são acrescentadas depois do corte em `peca_lado`:
a parede fica vazada, mas a cunha encosta na face interna e fecha a saída em
y 20,8..29,2 e 65,8..74,2. A fenda mais baixa (z 9,0..11,0) fica abaixo da
base das cunhas (z 12,4) e é livre nos 74 mm; nas outras 5, a passagem livre
é 57,15 mm (77,3%).

Medido nos STL (16/12/2026, `docs/conferencia-fendas.md`):
- 6/6 fendas por lateral (12 no total), em y=45: alturas 1,99..2,00 mm;
  centros z 10,000 / 12,895 / 15,800 / 18,705 / 21,605 / 24,500; teias
  0,89..0,92 mm (nominal 0,9); topo z 25,49 e fundo z 9,00; y 10,03..83,98
  (73,95 mm);
- parede vazada nos dois lados em toda a fenda; passagem livre 57,15 mm nas
  5 fendas de cima (cunhas) e 73,95 mm na de baixo;
- corpo 40 112,04 mm³ (era 44 162,93; −4 050,89 mm³ = −4,21 g de ABS); total
  66 594,82 mm³ (66,59 cm³ ≈ 69,3 g); as outras 3 peças não mudam;
- `conferir_pecas.py`: 7 checks OK; o check 5 passou a medir a face reta em
  z=17,25 (teia entre fendas; z=15 agora é vazado); faces para baixo >45°
  33 271 mm² (era 31 379) — os tetos das fendas somam 2 292 mm² de teto
  horizontal, pontes de 1,5 a 3,4 mm através da parede, sem suporte;
- renders `pes-*` e `cor-*` refeitos com as fendas; `pes-fendas.png` e
  `cor-fendas.png` são a vista lateral (câmera em az=-90°, el=0°) com as 6
  fendas visíveis;
- `tools/render_lados.py`: 6 vistas laterais na paleta cor — perfil reto
  esquerdo/direito (az ∓90°, el 0°) e 3/4 de frente (az ∓66°, el 8°) e de
  traseira (az ∓114°, el 8°), em `renders/cor-lado-*.png`.

**Pendência de impressão:** as teias de 0,9 mm e os tetos das fendas (pontes)
não foram verificados em impressão. Se as fendas precisarem atravessar
também em y 20,8..29,2 e 95,8..104,2 (depois da extensão de 30 mm), é preciso mexer nas cunhas dos M3 do
topo ou dividir cada linha em 3 trechos.

## 16/12/2026 — assentos de pé e pé separado (`pe-v1.scad`)

Decisão do Ângelo (16/12/2026): *"Precisamos de pés, deixar em baixo uma base
cilíndrica para colar um pé de borracha ou imprimir em tpu."*

O fundo do corpo é curvo (silhueta da frente extrudada em y): em z=0 só há duas
linhas de apoio, x 17,5 e 97,55, e no centro (x 57,525) o fundo fica 2,4 mm no
ar. Não existe face plana para colar pé. Foi adicionado ao `peca_base()`
(`assentos_pes()`) **4 assentos cilíndricos Ø12** com face plana em z=0, centros
em x 22,0 / 93,05 e y 15,0 / 74,0. Em x=22 o fundo está 0,07 mm acima do plano
no centro do assento e sobe no máximo 0,39 mm na borda do Ø12; o assento é uma
pastilha rasa (cilindro Ø12 × 0,6, dentro da casca) que não abre a cavidade de
baixo, e não projeta abaixo de z=0 de propósito — ressalto para baixo seria
overhang e pediria suporte em todo o fundo do corpo.

Pé separado em `openscad/pe-v1.scad`: cilindro Ø10 × 3,5, chanfro de 0,4 na
borda de contato (z=0) e 0,2 no topo (face de cola). `PES_QTD=4` (padrão) põe
quatro pés em placa 2×2 com passo 15 mm; `PES_QTD=1` exporta um. Impressão em
TPU 95A, colado com cianoacrilato no assento; alternativa: bumper de borracha
autoadesivo Ø10 de 3–4 mm. Pegada do conjunto: 71,05 × 59,0 mm; altura montada
35,0 + 3,5 = **38,5 mm**.

Medido nos STL (16/12/2026, `docs/conferencia-pes.md`; `conferir_pecas.py`
rodado de novo, `docs/conferencia-pecas.md`):

- 4 assentos em `corpo.stl`, 48 triângulos cada, centro medido exato
  (22,000 ; 15,000), (22,000 ; 74,000), (93,050 ; 15,000), (93,050 ; 74,000);
  Ø externo 12,00 (inscrito 11,97), face z 0,0000, área 451,10 mm² total;
- volume do corpo 44 162,93 mm³ (era 44 115,13) → **+47,80 mm³** (0,050 g de
  ABS); total das 4 peças **70 645,71 mm³** (70,65 cm³ ≈ 73,5 g) — antes das
  fendas laterais da seção acima;
- `pe.stl`: watertight, 1 corpo, 271,39 mm³, bbox (−5,00; −5,00; 0,00) →
  (5,00; 5,00; 3,50); Ø máximo 10,00; face de contato Ø9,20; topo Ø9,60;
- `pes-4x.stl`: 4 corpos idênticos (271,39 mm³ cada), 1 085,55 mm³ no total,
  bbox ±12,50, passo 15,00 mm; ≈ 1,31 g de TPU 95A;
- interface: assento Ø12 → margem radial 1,00 no Ø máximo do pé e 1,20 na
  face de cola (Ø9,60); plano de cola = assento z=0 = topo do pé z=0;
- os 7 checks de `conferir_pecas.py` continuam OK (sobreposição 0,000, furos
  8/8, placa 0,000; faces para baixo >45° 31 379 mm² antes das fendas; ver
  seção das fendas acima);
- renders em `renders/pes-*.png` (`tools/render_pes.py`): montado 3/4 com os
  4 pés, montado de baixo, assentos destacados, placa 4× e corte cotado em
  y=15;
- cores de material (16/12/2026): caixa (corpo, traseira, tampa de cima) em
  ABS cinza claro, tampa frontal em ABS bege e pés em TPU preto (ou bumper
  de borracha preto). Renders em `renders/cor-*.png`
  (`tools/render_pes.py --paleta cor`): `cor-montado.png`,
  `cor-montado-baixo.png`, `cor-frente.png` e `cor-4x.png`. No render o
  albedo é (0,75; 0,76; 0,75) na caixa, (0,93; 0,83; 0,64) na frente e
  (0,035; 0,035; 0,035) nos pés; a cor final é a do filamento.

**Pendência de impressão:** os assentos Ø12, a colagem do pé Ø10 × 3,5 (TPU ou
borracha) e a margem radial de 1,0 mm não foram verificados em impressão;
conferir no teste a altura montada de 38,5 mm e a pegada de 71,05 × 89,0 mm.

## 15/12/2026 — 4 peças: o corpo vira U (base + as duas laterais juntas)

Decisão do Ângelo (15/12/2026): *"Melhor deixar a frente separada do topo, e
só juntar as laterais e a base."* A traseira, a tampa de cima e a tampa frontal
continuam peças próprias. As peças passam de 6 para **4**:

| peça | o que é | antes |
|---|---|---|
| `corpo` | base (piso + 4 colunas) + as duas laterais, uma peça em U | `base`, `lado_esq`, `lado_dir` |
| `traseira` | painel com os recortes dos conectores | igual |
| `tampa_topo` | tampa de cima com os 4 furos M3 | igual |
| `tampa` | tampa frontal | igual |

Como foi feito: `peca_corpo()` = `union(){ peca_base(); peca_lado(-1); peca_lado(1); }`.
As laterais já encostavam na base em z 6,4 (zona de assento, sem folga); a união
fecha as emendas base × lado_esq e base × lado_dir, e as laterais × traseira
ficam como estavam (0,15 em y). Nada mais mudou: cunhas, buchas da frente,
colunas, coves, recortes, posições de furo e a frente/topo são os mesmos.
Checkboxes do Customizer e CLI também passaram de 6 para 4 (`corpo`,
`traseira`, `tampa_topo`, `tampa`).

Medido no STL (`docs/conferencia-pecas.md`, reconferido): 4/4 watertight com
1 corpo; `corpo` = **44 115,13 mm³** (29 687,13 + 7 214,03 + 7 213,97, soma
exata; bbox 115,05 × 86,60 × 26,0); soma **70 597,91 mm³** (70,60 cm³ ≈
73,4 g); sobreposição 0,000 mm³; juntas: 0,15 nas duas em y e 0,00 no resto;
8 eixos com δ ≤ 0,025; placa 0,000; cunha 8,40/12,80 mm; base 45,0°; faces
para baixo > 45°: **31 380 mm²** (corpo 18 729, traseira 332, tampa de cima
9 137, tampa 3 182). Suporte do corpo impresso como modelado: teto horizontal
10 359 mm² (o piso oco) + inclinadas 7 576 mm² (as paredes curvas que já
existiam na base e nas laterais).

## 15/12/2026 — tampa frontal por 4 M3; frente +4,15 (knobs centrados)

Decisão do Ângelo: **as porcas dos pots não seguram a tampa frontal — usar
parafusos M3**. A tampa volta a ter 4 furos M3, em (5,0 ; 12), (5,0 ; 23),
(110,05 ; 12) e (110,05 ; 23) — dois por ponta, a 12,0 e 23,0 mm do piso.

Primeiro passo (superado no mesmo dia): a placa centrada em 110,9 (`MONT_X =
7,8`) deixava as buchas cabendo, mas com os knobs 2,075 mm à esquerda. O
Ângelo perguntou se **aumentar a frente** resolvia o alinhamento; medido:

- com knobs centrados na frente de 110,9, `MONT_X = 9,875`, a placota termina
  em 105,175 e a face reta da lateral em 107,5 — 2,33 mm, e um M3 em ABS pede
  ~5,0 (parede 1,2 + piloto Ø2,6 + parede 1,2);
- cada 2 mm de largura devolvem 1 mm de folga à direita da placota (ela se
  desloca com `PW/2`, o parafuso fica a 5,0 da ponta);
- mínimo com margem de 0,3 mm no escareado: PW = 113,42; com a margem atual de
  1,11 mm e parafusos simétricos a 5,0 das pontas: **PW = 115,05** (110,9 +
  4,15). **Aceito pelo Ângelo e adotado.**

O que mudou:

- `perfil-v2.scad`: **PW 110,9 → 115,05**; resto do perfil igual (PH 35,0,
  cintura 30,2, pontas R17,5, parede 2,0).
- `MONT_X = 11,95` (era 9,875): placota em x **11,95..107,25**; knobs em
  20,1 / 38,0 / 55,9 / 73,8 / 94,95, centro 57,525 = centro do painel; margens
  dos knobs Ø15: **12,60 / 12,60** (eram 10,53/10,53; 8,45/12,60 na placa
  centrada).
- parafusos da frente a 5,0 das duas pontas: x 5,0 e **110,05**.
- conectores traseiros: passam a usar `TRAS_X = PW/2 − 47,55` = 9,975 — conjunto
  **centrado no painel** (0,0 mm): KCD1 15,975..34,975, XT60 centrado em
  48,075 (furos Ø2,7 em 38,075 e 58,075), RCA Ø8,2 em 64,975 / 79,975 / 94,975.
  Em relação à placa (`MONT_X = 11,95`), o recorte está −2,075 em x.
- alívio do canto da placota na tampa de cima: **removido** (com 115,05 a
  casca interna no canto x 107,25 está em z 30,85, acima do topo 29,4).

Geometria medida no STL (z 12/23):

| | esquerda | direita |
|---|---|---|
| bucha Ø5 (x) | 2,50..7,50 | 107,55..112,55 |
| piloto Ø2,6 (x) | 3,70..6,30 | 108,75..111,35 |
| folga bucha ↔ placota | 4,45 | **0,30** |
| parede piloto ↔ exterior | 2,81 | 2,81 |
| escareado Ø5,89 ↔ borda da tampa | 1,11 | 1,11 |

Bucha horizontal Ø5 em y 2,4..9,4; piloto Ø2,6 cego de y 2,3 a 8,3 (parede
1,1 no fundo; rosca útil 5,6 mm com **M3×8**); escareado 90° Ø6 × 1,3 na face
externa (chapa restante 1,1). As buchas ficam em frente às coves (que começam
em y 10). Conferência: 8/8 eixos alinhados (δ ≤ 0,025 mm), placa × peças
0,000 mm³, sobreposição entre peças 0,000 mm³.

**Checkboxes no OpenSCAD (15/12/2026):** o `case-v2.scad` passou a trazer a
seção `Peças a gerar` no Customizer — `gerar_base`, `gerar_lado_esq`,
`gerar_lado_dir`, `gerar_traseira`, `gerar_topo`, `gerar_frente`, todas
marcadas por padrão, cada peça na posição do case (dá para ver várias juntas
ou isolar uma). A frente é o módulo `tampa()` do `tampa-v2.scad` (incluído, com
a chamada automática desligada) colocado pela mesma matriz do conferir
(`(x,y,z)_local -> (x,z,y)_case`); o `$fn=96` da tampa virou local do módulo
para não mudar o `$fn=48` do corpo. O resto das variáveis do arquivo ficou em
`/* [Hidden] */` e não aparece no Customizer. Na linha de comando o seletor
virou `-D _parte="..."` (11 usos em `tools/` e README atualizados; `parte`
sozinho não é mais lido). Conferido: `-D _parte="base"` dá o mesmo STL de
antes (29 687,13 mm³, 1 corpo); só `gerar_frente` dá a tampa montada
(7 179,64 mm³, x 0..115,05 × y 0..2,4 × z 0..35); só `gerar_topo` dá
13 098,70 mm³; todas marcadas somam 64 071,2 mm³ = a soma das 6 peças (valores
de antes da mudança do topo, seção abaixo).

**Checkbox da placa (15/12/2026):** nova seção `Placa do YS-S100L (referência)`
com `mostrar_placa = false`; marcado, inclui `placa_maior()`, `placota()` e
`conjunto_pots()` do `placa-referencia.scad` (importado com `use`, então o
arquivo e as cotas dele não mudam) em `translate([MONT_X, PT, FL])` — a mesma
posição do conferir (`PLACA_Y, PLACA_Z = 2.4, FL`). Medido: só a placa dá
14 680,6 mm³, bbox x 11,95..107,25 · y −4,6..83,9 · z 6,1..29,4 (eixos
projetam 4,6 mm à frente da face y=0); a placa é o menor sólido da montagem
(sem sobreposição com as peças: 0,000 mm³ no conferir). Renders em
`renders/placa-no-case-frente.png` e `placa-no-case-atras.png`. Observação: o
eixo provisório do `placa-referencia.scad` (eixo_z 11,35) cai em z 17,45 no
case, 0,30 mm abaixo do eixo dos furos da tampa (17,75) — é dado provisório da
referência, não do case. `-D _parte="placa"` também mostra só a referência.
A placa é desenhada em `color([0.10, 0.42, 0.22])` (verde de PCB); a cor vale
no preview/F5 e não vai para o STL.

**M3 do topo: furo no alto do domo, cilindro só para dentro da tampa
(15/12/2026):** o furo do topo era só Ø3,4 num domo inclinado (a casca da ponta
cai de z 31,1 a 26 em ~4 mm de x) — a cabeça panela DIN 7985 (Ø5,6 × 1,8)
encostava só na borda. Primeira tentativa (cilindro Ø8,4 e contrabaixo para
fora, topo em z 33,9) foi descartada pelo Ângelo: subia acima do domo e
estraga a estética. Solução final, com a cabeça escondida:

- furo movido para **x = 17,5** (topo da ponta, o ponto mais plano do domo: em
  Ø6 o domo varia só 0,24 mm, 34,76..35,0; em x=6,5 variava 5,1 mm);
- a tampa de cima tem por baixo um **cilindro Ø8,4** (`TOPO_BOSS_D`), de z 26
  (topo da bucha) até a casca, com **contrabaixo Ø6,0** e fundo em
  **z 31,9** (`TOPO_CB_Z`). O cilindro é cortado pelo contorno externo em
  `corpo()` (interseção com o perfil extrudado): **por fora a tampa é o domo
  liso, só a boca do furo Ø6,0**; o topo da peça continua em z 35,00;
- a **cabeça fica escondida**: vai de z 31,9 a 33,7, ou seja **1,06 mm abaixo
  da borda do furo** (medida em 34,73);
- a bucha do topo da lateral foi para **x = 17,5** (não há parede atrás nessa
  altura) e virou o fim de uma **cunha única** (`cunhas_topo()`): bloco de
  8,4 mm em y (mesmo contorno do cilindro da tampa), de x 3,4 a 21,7, topo em
  z 26, base a 45° que passa pelo eixo em z=18 e o piloto Ø2,6 furado nela.
  A tentativa anterior (aleta de 2,4 mm + cilindro Ø7 separado) foi descartada
  pelo Ângelo: a aleta não batia com o fundo do cilindro (degrau). A face
  inferior agora é contínua: plano a 45° da ponta até z=12,4 (x=11,9) e trecho
  horizontal em z=12,4 até a face reta (1,0 acima do topo da placa; no lado
  direito a placa chega a x 107,25 e o plano desceria dentro dela — a placa
  não é simétrica no case). O `pads()` antigo saiu; `XL` foi de 12,0 a 22,0
  (comprimento da lateral: x 0..21,7).

Medido no STL (conferência, todos os checks OK, sobreposição 0,000 mm³):
contrabaixo 6,00 × fundo 31,87..31,90 / borda 34,73; furo Ø3,4 = 3,30..3,35;
piloto Ø2,6 (19,6..26); cunha 8,40 mm de largura, sólido contínuo da face até
o furo (12,80 mm, da face 3,40 até a parede do piloto 16,2); base da cunha a
45,00° (z mín. medido 16,90; plano por z 18,0 no eixo); topo da tampa 35,00
(nada acima do domo). Volumes: tampa de cima 14 160,80 → **14 338,22 mm³**;
laterais 4 570,42 → **7 214,03 / 7 213,97 mm³** (cunha + buchas); total das
6 peças **70 597,91 mm³** (70,60 cm³ ≈ 73,4 g); overhang 31 603 mm² (eram
31 499; os discos de base dos cilindros ficam no plano z=26, então contam como
assento; a tolerância de 1e-4 no critério deixou de contar as faces a 45,0°
exatas do espelho da direita). O M3×10 continua: engata 4,1 mm no piloto
(z 26..21,9) passando 6,9 mm pelo furo Ø3,4 do cilindro.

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
| buchas da frente (4 M3) | 2 buchas horizontais Ø7 por lateral em z 13 e 22, x 6,5 / 104,4, e 4 furos escareados na tampa | **removidas**; tampa presa pelas 5 porcas dos pots | a placota (95,3 mm) ocupa o vão e as buchas entravam nela: 42,5 mm³ no lado direito. **Repostas em 15/12** em z 12/23, Ø5, com a frente em 115,05 (ver seção 15/12/2026) |
| buchas de topo | bucha Ø7 em x 6,5 com encosto de 0,4 mm na face reta | **pad até x 5,0** (PAD_H = 3,5) atrás de cada bucha (substituído em 15/12/2026: cunha em x 17,5 com o piloto furado nela) | encosto passou de 0,40 para 2,00 mm; sólido contínuo da face reta até o furo (1,80 mm medidos); o pad não muda o exterior |
| canto da placota × tampa de cima | placota em x 105,17, z 29,4 batia na casca interna (z 29,06) | **alívio local** na tampa (x 104,4..105,4, y 2,55..3,95, z até 29,55) | 0,34 mm de interferência; o alívio deixa ≥ 0,7 mm de parede no canto |
| `placa-referencia.scad` | placa maior em y local 1,6 (furos M2 9,5 mm à frente das colunas); `montagem_x = 8,675` | placa em **y local 11,1** (no case y 13,5..83,9; furos em y 21,1 e 81,1) e `montagem_x = 9,875` | o modelo de referência não batia com as colunas do case; com a correção a placa não atravessa nenhuma peça (0,000 mm³) |
| parede traseira | só a casca, sem furos | **recortes dos conectores** (linha z 19,5, x da borda esquerda da placa MONT_X): KCD1 19×13 (x 15,875..34,875), XT60 16,2×8,4 centrado em 47,975 + 2 furos Ø2,7 a 20 mm, 3 RCA Ø8,2 em 64,875 / 79,875 / 94,875 | layout decidido em 12/12/2026 (`docs/lista-compra.md`); conferido por raio no STL (aberturas e furos medem o nominal) |
| nomes das laterais | `lado_esq` e `lado_dir` trocados | `lado_esq` em x 0..10; `lado_dir` em x 100,9..110,9 | as peças estavam nomeadas ao contrário |

As 4 peças somam **70 598 mm³** (70,60 cm³) — 73,4 g de ABS (64 071 mm³ antes
das mudanças do topo; +6 527 mm³: cilindros da tampa e cunhas das laterais). Em relação aos
61 885 mm³ de antes do crescimento da frente, +2 186 mm³ vêm de 4,15 mm a mais
de largura em base, tampa de cima, traseira e tampa frontal. Laterais: 4 570,4
mm³ cada (as 4 buchas Ø5 da frente são +178 mm³ por lado sobre as 4 392,2 da
conferência de 14/12).

## Conferência medida em 15/12/2026 (STLs em `models/v2/`)

Relatório completo e reproduzível: `docs/conferencia-pecas.md`. Todas as peças
têm 1 corpo e são watertight; a sobreposição máxima par a par é **0,000 mm³**;
a placa de referência não atravessa nenhuma peça (**0,000 mm³**) e a borda da
placota entra no canal do piso de 5,7..6,71 mm (placota em z 6,10).

| peça | limites medidos (mm) | dimensões (mm) | volume (mm³) | volume (cm³) |
|---|---|---|---|---|
| corpo | [0; 2,4; 0] – [115,05; 89,0; 26,0] | 115,05 × 86,60 × 26,00 | 44 115,13 | 44,12 |
| traseira | [0; 87,0; 6,4] – [115,05; 89,0; 35,0] | 115,05 × 2,00 × 28,60 | 4 964,93 | 4,96 |
| tampa de cima | [2,2; 2,55; 26,0] – [112,84; 87,0; 35,0] | 110,64 × 84,45 × 9,00 | 14 338,22 | 14,34 |
| tampa frontal | [0; 0; 0] – [115,05; 2,4; 35,0] | 115,05 × 35,00 × 2,40 | 7 179,64 | 7,18 |
| **total** | — | — | **70 598** | **70,60** |

70 598 mm³ a 1,04 g/cm³ (ABS) dão 73,4 g, isto é, **≈ 73 g de ABS** — sem
suporte e sem filamento de purga. Outros números da conferência: 8 furos M3
(4 topo + 4 frente) com δ ≤ 0,025 mm; topo com contrabaixo Ø6,00 de fundo em
z 31,87..31,90 e borda em 34,73 (cabeça 1,06 mm abaixo); cunha do topo com
8,40 mm de largura e sólido contínuo de 12,80 mm da face ao furo; base da
cunha a 45,00° (z mín. 16,90; topo 26,00); faces
voltadas para baixo > 45°: 31 380 mm² nas 4 peças (ver
`docs/conferencia-pecas.md`, seção 6 — a tampa frontal é toda assento).

## Fixação — 6 M3: 4 no topo + 2 na frente (1 por ponta)

Roscas direto no ABS, sem inserto (decisão de 12/12/2026).

- **4 no topo**, em (17,5 ; 25), (17,5 ; 100), (97,55 ; 25) e (97,55 ; 100): a
  tampa de cima tem por baixo um **cilindro Ø8,4** (z 26 até a casca) com
  **contrabaixo Ø6,0** de fundo em z 31,9 para a cabeça panela DIN 7985
  (Ø5,6 × 1,8; B1) — a cabeça fica escondida, 1,06 mm abaixo da borda do furo
  (34,73); por fora o domo é liso, só a boca do furo Ø6,0. O furo Ø3,4 segue
  passante até a bucha do topo (até z 26,0): a bucha é o fim de uma cunha
  única de 8,4 mm de largura (x 3,4..21,7, topo z 26, base a 45° pelo eixo em
  z=18) com piloto Ø2,6 furado nela; z 19,6..26 (6,4 mm de rosca). Com o
  M3×10, a rosca engata 4,1 mm no piloto (z 26..21,9).
- **Tampa frontal** (desde 16/12/2026, **1 por ponta**; antes eram 4 M3, dois
  por lado, em z 12 e 23): presa por **2 M3** em (5,0 ; 17,75) e
  (110,05 ; 17,75), na linha dos knobs. Cada eixo é uma bucha horizontal Ø5
  da lateral (y 2,4..9,4), piloto Ø2,6 cego até y 8,3 (parede 1,1 mm no fundo;
  5,6 mm de rosca com **M3×8** cabeça escareada 90° DIN 965/ISO 10642), e um
  furo Ø3,4 com escareado Ø6 × 1,3 na tampa, sobre um pad Ø8 de espessura
  cheia na face interna (o rebaixo de 1,3 mm chegaria ao escareado em
  z 17,75). A tampa fica comprimida entre a cabeça e a face da bucha. As
  porcas dos pots não são usadas para fixar (decisão do Ângelo em 15/12/2026).
  A frente cresceu para **PW = 115,05** (`MONT_X = 11,95`) para os knobs
  ficarem centrados e a bucha caber à direita.
- **Placa**: 4 colunas Ø6,4 × 4,0 mm (topo em z = 10,4, entram 1,0 mm no piso
  de 1,80 mm) com piloto M2 Ø1,9 × 3,9; as colunas são aparadas pelo contorno
  interno (a da direita encostava na parede curva da ponta).

## Pendências reais (atualizadas em 16/12/2026)

- **Nenhuma peça impressa.** A folga de 0,15 das junções, o encaixe das 4
  peças, o corte a 45° das buchas de topo (para imprimir sem suporte), as
  cunhas de 8,4 mm que prendem as buchas do topo, o cilindro Ø8,4 interno da
  tampa de cima com contrabaixo Ø6,0 e as buchas Ø5 da frente (parede 1,2 em
  volta do piloto, 1,1 no fundo) não foram verificados em impressão.
- **Frente com 2 M3 (16/12/2026).** A tampa presa por 2 M3 (1 por ponta, em
  z 17,75) e o pad interno Ø8 não foram verificados em impressão; conferir o
  assento da cabeça escareada M3×8 e que a tampa não gira/junta ao apertar.
- **Assentos e pés (16/12/2026).** O assento Ø12, a colagem do pé Ø10 × 3,5
  (TPU ou bumper de borracha) e a margem radial de 1,0 mm não foram
  verificados em impressão; o teste é o encaixe do pé no assento e a altura
  montada de 38,5 mm.
- **Fendas laterais (16/12/2026).** As teias de 0,9 mm e os tetos das 12
  fendas (pontes de 1,5 a 3,4 mm) não foram verificados em impressão; conferir
  também a passagem atrás das cunhas dos M3 do topo (medida: 57,2 mm livres
  nas 5 fendas de cima, 73,95 mm na de baixo).
- **Comprimento dos parafusos.** Topo: o contrabaixo tem fundo em z 31,9
  (dentro do cilindro Ø8,4 da tampa) e o piloto Ø2,6 vai de z 19,6 a 26,0
  (6,4 mm); o M3×10 passa 6,9 mm pelo furo Ø3,4 do cilindro e deixa 4,1 mm de
  rosca no piloto (z 26..21,9). Frente: piloto cego
  de 5,6 mm de rosca útil depois da tampa de 2,4 mm — **M3×8** escareado
  (cabeça Ø6, 90°); um M3×10 bateria no fundo do piloto (8,3). Placa: piloto
  M2 cego de 3,9 mm. A `docs/BOM.md` ainda lista M3×10 e M2×8 da v1 (sem o
  M3×8 escareado da frente); fechar na prova de montagem.
- **Knobs e buchas da frente:** knobs centrados no painel (margens 12,60/12,60)
  com PW 115,05; à direita, a bucha Ø5 fica a 0,30 mm da placota — margem
  apertada, mas medida e simétrica à esquerda dos parafusos (2,8 mm de piloto
  ao exterior nos dois lados). Se precisar de mais folga, +1 mm de frente (cada
  2 mm dão +1 mm à direita).
- **Documentos da v1.** `docs/gabinete.md`, `docs/BOM.md` e
  `docs/lista-compra.md` mantêm números da v1 (78 g, 4 M3 no topo, placa
  95 × 88). Atualizar depois da prova de impressão.
- **Recorte dos conectores**: em 15/12/2026 passou a ser centrado no painel
  por `TRAS_X = PW/2 − 47,55` = 9,975 (independente de MONT_X = 11,95): KCD1
  em 15,975..34,975, XT60 centrado em 48,075 (2 furos Ø2,7 em 38,075/58,075),
  RCA em 64,975 / 79,975 / 94,975. O conjunto fica a 0,0 mm do centro do
  painel (57,525).

## Revisão das pendências de 13/12/2026

As pendências listadas na versão anterior deste arquivo estão fechadas ou não
se aplicam mais:

| pendência de 13/12/2026 | situação em 14/12/2026 |
|---|---|
| altura do eixo na placota (11,35 = centro) | fechada: eixo em z = 17,75 no case (piso 6,4 + 11,35) |
| profundidade/altura das caixas dos pots (9,5 × 10 provisório) | não bloqueia: a v2 dimensiona a cavidade pelo envelope da placota (95,3 × 23,3), não pela caixa dos pots |
| Ø e comprimento do eixo (6 × 7 provisório) | não bloqueia: o furo da tampa é Ø8,4 e o knob Ø15 fica por fora |
| largura da placota: 95,3 ou 94,0 | fechada: 95,3; vão interno de 100,5 em z 6,5 e folga de 0,5 no lado apertado |
| fixação da tampa frontal (furos M3) | mudou em 14/12/2026 (saíram, porcas dos pots); em 15/12/2026 voltaram 4 M3 nas laterais com a placa centrada (ver seção 15/12/2026) |
| alargar 4,15 mm para folgas simétricas | fechada: frente em 115,05 (cresceu 4,15 em 15/12/2026 para knobs centrados + buchas M3 da frente) |
| 45° serve na impressora? bucha da frente de cima também corta na diagonal? | só as 4 buchas de topo cortam a 45°, medido em 45,00°, ainda sem prova de impressão (as buchas da frente, repostas em 15/12, são cilindros retos Ø5) |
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
**Em 15/12/2026 a frente cresceu para 115,05 (4,15 mm) e a escolha voltou:**
placa em `MONT_X = 11,95` com o grupo de knobs centrado e as buchas M3 da
frente cabendo (ver seção 15/12/2026).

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

## Zona de exclusão de 17 mm sobre a placa (19/12/2026)

Regra dada pelo Angelo: o dissipador é a peça mais alta da placa e tem
**17,0 mm**; em vez de medir cada componente, nada da caixa pode ocupar o
volume sobre a placa maior até 17,0 mm acima da face de cima. Representado em
`openscad/placa-referencia.scad` por `zona_alta()` (`parte="zona"`), e no
`case-v2.scad` pelo checkbox `mostrar_zona` / `_parte="zona"`.

Medido em `tools/conferir_zona.py` (grade de 0,4 mm em planta):

| item | medido |
|---|---|
| zona no case | x 11,95..107,25 · y 15,9..86,3 · z 11,4..28,4 (95,3 × 70,4 × 17,0) |
| `corpo` na zona | 1 744,0 mm³ · 182,1 mm² · z 12,40..26,00 |
| `tampa_topo` na zona | 221,2 mm³ · 92,2 mm² · z 26,00..28,40 |
| total na zona | **1 965,2 mm³** em 274,2 mm² (4,09 % da placa) |
| onde | par dianteiro dos M3 do topo: y 20,9..28,9; cunhas x 12,15..21,35 e 93,75..106,95; cilindros Ø8,4 x 13,35..21,35 e 93,75..101,35 |
| teto acima da placa (sem conflito) | mín. 19,20 mm no centro (teto em 30,6) |
| folga da zona até o teto | topo 28,4 → **2,20 mm** abaixo do teto |

O par traseiro dos M3 do topo (y 95,8..104,2) está atrás da placa (y ≤ 86,3) e
não conflita. Com a zona, o par dianteiro não podia permanecer nessa dimensão:
subir as cunhas para acima de 28,4 exigiria teto ≥ ~37 (o boss Ø8,4 sobe até 35
e o teto no centro é 30,6). **Resolvido no mesmo dia pela opção B** (aumentar
a caixa) — ver a seção seguinte.

## 19/12/2026 — opção B: 150,0 × 119,0 × 38,0, cunha reta e zona de 17 mm livre

Decisões do Angelo em 19/12/2026: **os 4 M3 do topo ficam** (não se remove o
par dianteiro), **aumentar largura e altura** para tudo caber, e **a cunha do
topo vira bloco reto** — o corpo é impresso com a **face frontal na mesa**, e
nessa orientação o plano a 45° não evitava suporte nenhum.

### O que mudou no CAD

- `perfil-v2.scad`: **PW 115,05 → 150,0** (+34,95) · **PH 35,0 → 38,0** (+3,0)
  · PHC 30,2 → 33,2 · PR 17,5 → 19,0. PH − PHC = 4,8 como antes: o fundo não
  muda, só o topo sobe 3,0. `MONT_X` (x da placa/placota) passou a viver aqui:
  PW/2 − 45,575 = **29,425** (knobs centrados), usado também pela tampa.
- `case-v2.scad`: `TOPO_X` 17,5 → **19,0** (= PR); `CUNHA_Z0` 12,4 → **18,0**
  (fundo reto; removido `corte45_topo`); piloto do topo 6,4 → **7,0 mm** (fundo
  em 19,0, parede 1,0); `TOPO_CB_Z` 31,9 → **35,3** (cabeça panela em z
  35,3..37,1, 0,68 mm abaixo da borda); parafuso do topo **M3×16** (era M3×10;
  8,9 mm de furo livre + 6,7 mm de rosca); `XL` 22,0 → 24,0 (o bloco vai até
  x 23,2); **corrigidas as colunas da placa**: `postes_y` era
  `PLACA_Y + 7,6` (= 12,4/73,2) e faltava o +11,1 da frente da placa maior —
  as colunas estavam 11,1 mm à frente dos furos M2 desde o recuo de 17/12;
  agora **y 23,5 / 84,3**.
- `tampa-v2.scad`: `knob_x` usa `MONT_X` (estava fixo em 11,95).
- `placa-referencia.scad`: `montagem_x` 11,95 → 29,425.

### Medido (STLs reexportados; 7 checks OK)

| item | medido |
|---|---|
| externo | 150,0 × 119,0 × 38,0 (cintura 33,2; pontas R19,0) |
| interno | piso 6,4; vão 137,9 em z 6,5; **teto 33,6** na faixa da placa |
| 4 M3 do topo | x 19,0 / 131,0; y 25 / 100; bloco reto x 3,4..23,2, z 18,0..26,0; fundo reto 18,00 (incl. 0,00°); piloto Ø2,6 de 19,0 a 26,0 |
| placa | x 29,425..124,725; **folga até o bloco do topo: 6,2 (esq.) e 2,1 (dir.)** |
| zona de 17 mm | **0,000 mm³** dentro (era 1 965,2 mm³ em 115,05); teto a 22,2 da placa → **5,2 mm acima do topo da zona** |
| placota | topo 29,4; **4,2 mm** abaixo do teto (era 1,2) |
| volumes | corpo 62 321,41 · traseira 7 720,41 · tampa_topo 26 014,20 · tampa 9 785,59 mm³ → **105 841,61 mm³** (105,84 cm³ ≈ 110,1 g ABS) |
| sobreposição / placa | 0,000 mm³ / 0,000 mm³ |
| 6 furos M3 | δ ≤ 0,025 mm; pilotos cegos: topo 7,0 (parede 1,0), frente 6,0 (parede 1,10) |
| pés | assentos em x 22,0 / 128,0 · y 15,0 / 104,0; altura montada 41,5; pegada 106,0 × 89,0 |
| fendas | 12 fendas OK; passagem 87,15 mm nas 3 de cima (blocos z ≥ 18,0) e 103,95 nas 3 de baixo; corpo sem fendas 67 807,44 mm³ |

Conferências: `docs/conferencia-pecas.md`, `conferencia-pes.md`,
`conferencia-fendas.md`, `conferencia-zona.md` (todas de 19/12/2026).

## 19/12/2026 (2) — laterais: das 6 fendas para colmeia de hexágonos

Pedido do Angelo: as teias de 0,9 mm entre as 6 fendas são finas demais para
imprimir; trocar o padrão por **colmeia**, começando mais para baixo e
subindo mais, ocupando mais a lateral.

### O que mudou

- `case-v2.scad`: `fendas_laterais()` → `colmeia_corpo()` / `colmeia_topo_corte()`.
  Hexágonos regulares ponta para cima, `HEX_AF = 5.0` entre faces planas,
  `HEX_WEB = 1.5` (3,75 linhas de 0,4), passo y 6,5 / z 5,63, y 10..114,
  linhas alternadas de 16 e 15 hexágonos. Corte em x de −0,5 a 5,2 no corpo
  (atravessa a casca, a face reta x=3,4 e, abaixo de z=8,93, a parede curva —
  em z=7,95 ela começa em 4,79); na tampa de cima o corte vai a x=9,0 (o domo
  recua para x 7,56 em z=33). Flag `COLMEIA=false` desliga o corte (medir
  volume). Os dois lados são cortados simetricamente.
- **corpo**: 3 linhas, z **7,95..24,98** (39 hexágonos/lado) — começa 1,0 mm
  mais baixo que as fendas (9,0) e a aba até o piso (z 6,4) fica com 1,55 mm;
- **tampa de cima**: 1 linha, z **27,20..32,97** (16 hexágonos/lado) — as
  fendas paravam em 25,5; agora a colmeia sobe no domo;
- **sem célula parcial atrás das cunhas**: os hexágonos que invadiam as faixas
  y 20,8..29,2 e 95,8..104,2 em z ≥ 18,0 são omitidos (`hex_toca_cunha`):
  sobram 39 hexágonos/lado no corpo, com a parede maciça em volta de cada
  bloco (o corte na parede não é feito ali);
- **junta** entre as peças em z 24,98..27,20 (2,23 mm, centrada em z=26) fica
  maciça (nenhum hexágono cruza a emenda);
- `tools/conferir_colmeia.py` substitui `conferir_fendas.py`;
  `docs/conferencia-colmeia.md` substitui `conferencia-fendas.md`.
- `tools/conferir_pecas.py` check 5: a face x=3,4 passou a ser medida em
  z=25,5 (faixa maciça acima da colmeia), não mais em z=17,25.
- `tools/render_pes.py`: vistas `cor-colmeia` / `pes-colmeia`; pés em
  x 22/128 (estavam em 22/93,05 no render desde a opção B).

### Medido (STLs reexportados; 7 checks OK)

| item | medido |
|---|---|
| hexágono | 4,99 mm em y × 5,77 mm em z; teia 1,51 mm (nominal 5,00 × 5,77 / 1,50) |
| hexágonos | 39/lado no corpo + 16/lado na tampa = 110; todos vazados; teias maciças |
| faixa em z | corpo 7,96..24,98 · tampa de cima 27,21..32,97; junta 24,98..27,21 maciça |
| cunhas | 8 hexágonos/lado omitidos nas faixas das cunhas; centros medidos = parede (sem célula parcial/cega) |
| área aberta | **1 191 mm²/lado** (era 1 152 nas fendas) |
| volumes | corpo 64 617,45 (−4 256,87 sem colmeia 68 874,32) · tampa_topo 25 138,77 (−875,43; sem 26 014,20) · total **107 262,22 mm³** ≈ 111,6 g ABS |
| zona de 17 mm | segue 0,000 mm³ (a colmeia fica em x < 10) |
| overhang >45° | 55 401 mm² nas 4 peças (corpo 33 781,1 · tampa_topo 16 433,0 — antes 11 866,4; a colmeia do domo) |

Conferência da colmeia: `docs/conferencia-colmeia.md`.

## 19/12/2026 (3) — colmeia com padrão aleatório aberto × fechado

Pedido do Angelo: "tem hexágonos fechados e abertos, vamos colocar um padrão
aleatório de aberto e fechado, para ficar interessante".

- `tools/gerar_padrao_colmeia.py` sorteia (semente 20261219) 14 dos 55
  hexágonos cortáveis para ficar **fechados** (25%): 41 abertos e 14 fechados
  por lateral (corpo: 28 abertos + 11 fechados; tampa de cima: 13 + 3) e grava
  `openscad/colmeia_padrao.scad` (`COLMEIA_FECHADOS`, pares [y,z]); o
  `case-v2.scad` inclui esse arquivo e omite o corte dos fechados
  (`hex_fechado`). Os 8 omitidos nas faixas das cunhas seguem sempre maciços.
- `tools/conferir_colmeia.py` lê o mesmo arquivo: sites abertos têm centro +
  18 pontos vazados; fechados e omitidos têm todos os pontos maciços; teias
  entre abertos vizinhos maciças.
- Medido: 4,99 × 5,77 mm; teia 1,51 mm; área aberta **888 mm²/lado** (41
  abertos × 21,65; era 1 191 com 55 abertos e 1 152 nas fendas); volumes
  corpo 65 912,96 (−2 961,36 sem colmeia 68 874,32) e tampa_topo 25 302,92
  (−711,28; sem 26 014,20) → total **108 721,88 mm³** ≈ 113,1 g ABS; >45°
  55 038 mm² (corpo 33 444,6 · tampa_topo 16 406,9).
- Para mudar a fração: alterar `PCT_FECHADO`/`SEMENTE` no gerador, rodar
  `tools/gerar_padrao_colmeia.py`, reexportar (`tools/conferir_pecas.py`) e
  reconferir (`tools/conferir_colmeia.py`).

## 19/12/2026 (4) — junta sobe para z=32: a 4a linha de hexágonos fica na lateral

Pedido do Angelo: a linha de hexágonos do topo estava claramente mais afastada
das outras (era a linha da tampa de cima, z 30,087, com a junta maciça de
2,2 mm entre ela e a linha 2, alinhada com as colunas em vez de escalonada).
"Ela ficou na tampa? Não é melhor mudar a posição do corte da tampa para todos
os hexágonos ficarem na lateral?"

- `ZL` (junta corpo/tampa_topo) **26,0 -> 32,0**: a tampa de cima passa a ser
  só o topo do domo (z 32..38; bbox x 5,15..144,85), sem colmeia; todas as 4
  linhas ficam no corpo/lateral.
- 4a linha reposicionada de z 30,087 (16 colunas, tampa) para **z 27,724**
  (15 colunas, escalonada, passo z 5,63 igual às outras 3): a colmeia vira uma
  malha contínua de 4 linhas em z 7,95..30,61, sem a faixa maciça no meio.
  Corte da 4a linha até x=9,0 (no domo a parede vai de x 2,1..4,0 em z 29).
- Cunha do topo (`cunhas_topo`) cresce até z=32 (topo plano em ZL), casando
  com o cilindro Ø8,4 da tampa (bosses_topo, agora de z=32 até a casca);
  piloto do M3 do topo de z=19,0 a 32,0 (13,0 mm; o M3x16 engata 12,7 mm).
- Junta maciça entre o topo da 4a linha e a tampa: z 30,60..32,00 (1,40 mm).
- `tools/gerar_padrao_colmeia.py`: 50 sites cortáveis (16+11+12+11; 12
  omitidos nas cunhas), semente 20261219 -> **12 fechados + 38 abertos/lado
  (24%)**; `tools/conferir_colmeia.py` agora confere só o corpo (a tampa tem
  volume igual ao export sem colmeia).
- `tools/conferir_pecas.py`: ZL=32; sonda da junta corpo<->topo em (x=5,8;
  y=50) — onde a casca existe em z=32 (em x=1,9 ela termina em 27,28);
  check 7 com topo em ZL; texto do check 3 atualizado.
- Medido (7 checks OK; colmeia OK): junta corpo<->topo 0,00; 4 linhas z
  7,96..30,60; 38 abertos + 12 fechados; área aberta **823 mm²/lado**; volumes
  corpo 70 644,30 (-3 680,86; sem colmeia 74 325,16) · tampa_topo 23 248,52
  (sem colmeia idem) · total **111 398,82 mm³** ≈ 115,9 g ABS; >45° 55 145 mm²
  (corpo 33 679,6 · tampa_topo 16 279,1); zona 0,000 mm³; teto 22,2 mm.

## 19/12/2026 (5) — colmeia toda aberta e teia vertical 3,0 (era 1,5)

Pedido do Angelo: "Gostei não, deixa tudo aberto. Pra mais espaço vertical
entre as colunas, fica muito fino e frágil."

- Padrão aleatório aberto/fechado descartado: `openscad/colmeia_padrao.scad`
  e `tools/gerar_padrao_colmeia.py` removidos; `hex_fechado` fora do
  `case-v2.scad`. Todos os hexágonos são cortados.
- Teia vertical (entre colunas) **1,5 -> 3,0 mm** (`HEX_WEB`): passo y
  6,5 -> 8,0; 16/15 -> **13/12/13/12 colunas**; `HEX_DZ` fixado em 5,629165
  (passo z mantido para as 4 linhas caberem em 7,95..30,61); teia inclinada
  passa a 1,87 mm (era 1,5).
- 40 hexágonos abertos + 10 omitidos nas cunhas por lado (era 38+12+12);
  área aberta **866 mm²/lado** (era 823); o corpo perde 3 950,98 mm³ para a
  colmeia (70 374,18; sem colmeia 74 325,16); total 111 128,70 mm³
  (111,13 cm³ ≈ 115,6 g ABS); >45° 55 236 mm².
- `tools/conferir_colmeia.py` reescrito para colmeia toda aberta (sem padrão);
  mede teia vertical 3,01 mm; `tools/conferir_pecas.py` check 5: sonda da
  face passou de y=50,0 para y=46,0 (em y=50,0 cai agora dentro de um
  hexágono da 4a linha em z=25,5).
- 7 checks OK; colmeia OK; zona 0,000 mm³; teto 22,2 mm.

## 19/12/2026 (6) — cunha do topo não sai mais pela superfície do domo

Achado do Angelo no render: na faixa onde a colmeia é intercalada (cunhas dos
M3 do topo), aparecia um bloco saliente. Causa medida: a cunha reta começa em
x=3,4 para todo z, mas acima de z~27,98 o domo se recolhe (casca externa em
x = 4,27 em z=31 e 5,14 em z=32); a cunha, unida depois do corte da colmeia,
saía do perfil externo até **1,307 mm** (152 vértices fora, z 28..32,
y 20,8..29,2 e 95,8..104,2).

- `peca_lado`: a união (corpo_lado + cunhas_topo + buchas_frente) agora é
  intersectada também com o perfil externo (`perfil()`), como `corpo()` já
  era; `dentro([...])` mantido. A cunha fica rente pela face externa: em
  z=31/32 ela nasce na casca (x 4,3/5,1) e segue até o eixo x=19.
- Novo check 8 em `tools/conferir_pecas.py`: **nada fora do perfil externo**
  (vértices com z ≥ FL contra o contorno analítico de `perfil-v2.scad`; os
  pés Ø12 em z 0..0,6 são ignorados de propósito). Antes: corpo máx 1,307 mm,
  152 vértices; depois: **0 vértices, máx 0,000 mm** nas 4 peças.
- Volumes: corpo 70 314,13 (60,05 mm³ a menos; sem colmeia 74 265,10; Δ
  −3 950,97); total 111 068,65 mm³ = 111,07 cm³ ≈ 115,5 g ABS; faces do corpo
  15 414; >45° 55 236 mm²; zona 0,000 mm³; teto 22,2 mm.
- 8 checks OK; colmeia OK (40 abertos/lado, teia vertical 3,0).

## 19/12/2026 (7) — torre do topo (sai a cunha) e largura 150,0 → 145,0

Decisão do Angelo: "melhor com a torre. Se der, encurta a largura."

- `case-v2.scad`: `cunhas_topo` (bloco preso à parede, x 3,4..23,2, z 18..32)
  sai; entra `torres_topo`: coluna Ø8,4 de z=FL−0,5 (6,4) a z=ZL (32,0) em
  (TOPO_X, y 25/100). Piloto Ø2,6 cego de z=32,0 a z=16,0 (16 mm; M3×16
  engata 12,7, 9,6 de sólido até o piso). **TOPO_X 19,0 → 18,0**.
  `hex_toca_cunha` e o filtro de omitidos saem: a colmeia passa a 13/12/13/12
  colunas com **50 hexágonos abertos por lado** (era 40 + 10 omitidos); a
  torre fica atrás de 8 hexágonos por lado (a 10 mm da parede).
- `perfil-v2.scad`: **PW 150,0 → 145,0** (cintura, PH 38,0, R19,0 iguais).
  Limite: a placa não é centrada no painel (os knobs são): com PW 145,0 a
  placa ocupa x 26,925..122,225, a torre esquerda (13,8..22,2) fica 4,73 mm
  antes e a direita (122,8..131,2) **0,58 mm** depois. Mínimo teórico com
  knobs centrados: PW 143,85 (sem folga). PW 137,0 foi testado e reprovou no
  check 4 (torre direita invadia a placa, 19,5 mm³).
- `placa-referencia.scad`: `montagem_x` 29,425 → **26,925** (= PW/2 − 45,575).
- `conferir_pecas.py`: PW 145,0; TOPO_X 18,0; `MONT_X = PW/2 − 45,575`;
  check 5 reescrito para a torre (Ø 8,4 em y, topo z 32,0, fundo do piloto
  z 16,0); checks 7 (fundo reto da cunha) removido; perfil externo vira 7.
  `check_perfil` usa PW (não mais 150,0 fixo).
- `conferir_colmeia.py`: sem `toca_cunha`/omitidos; mede "torre atrás"
  (8/lado). `conferir_pes.py`/`render_pes.py`: PW 145, PES_X 22/123.
- Medido: corpo 64 128,93 (sem colmeia 69 223,85; Δ −5 094,93); traseira
  7 416,41; tampa_topo 22 381,68; tampa 9 488,45 → total **103 415,47 mm³ =
  103,42 cm³ ≈ 107,6 g** ABS; faces corpo 17 326; >45° 52 982 mm²; vão em
  z 6,5 = 132,90; pegada 101,0 × 89,0; assentos em (22/123; 15/104).
- 7 checks OK (placa 0,000; torre ok; perfil 0,000); colmeia OK (50 abertos,
  1 083 mm²/lado); zona 0,0 mm³ (folga 4,72 mm à esq. e 0,58 à dir.);
  teto 22,2 mm.

## 20/12/2026 — placota centrada no painel (datum do CAD)

Depois da primeira impressão do `corpo` (145 × 119 × 38, concluída em
20/12/2026 01:15, 4 h 46 min de impressão), o encaixe da placota não batia com
o CAD: a placota estava 2,075 mm à direita do centro do painel e as margens
apontavam para os lados errados. Decisão do Angelo: *"usa como referência a
placota no CAD e corrige"* — a placota (95,3 × 23,3, pots em 8,15 / 26,05 /
43,95 / 61,85 / 83,00 a partir da borda esquerda) passa a ser o datum; o
centro do painel é o centro dela.

O que mudou:

- `perfil-v2.scad`: `MONT_X = (PW − 95,3)/2` = **24,85** (era `PW/2 − 45,575`
  = 26,925, knobs centrados).
- `placa-referencia.scad`: `montagem_x` 26,925 → **24,85**.
- `tools/conferir_pecas.py`: `MONT_X = (PW − 95,3)/2` (o resto sai de MONT_X:
  `postes_x`, canal do piso, placa de referência, zona).
- Comentários de `case-v2.scad`, `tampa-v2.scad` e `perfil-v2.scad` atualizados.

### Medido (STLs reexportados; 7 checks OK, colmeia OK, zona OK)

| item | antes (19/12) | agora (20/12) |
|---|---|---|
| placota / placa maior | x 26,925..122,225 | **x 24,85..120,15** |
| margem da placa até a borda do painel | 26,925 / 22,775 | **24,85 / 24,85** |
| torres do topo (x 13,8..22,2 e 122,8..131,2) | 4,73 / 0,58 mm da placa | **2,65 / 2,65 mm** |
| 5 furos dos knobs (x na tampa) | 35,075 / 52,975 / 70,875 / 88,775 / 109,925 | **33,00 / 50,90 / 68,80 / 86,70 / 107,85** |
| margens dos furos na tampa | 35,075 / 35,075 | **33,00 / 37,15** |
| passo entre os furos | 17,90 / 17,90 / 17,90 / 21,15 | igual (vem da placota) |
| colunas M2 | x 29,125 / 120,025 (29,125 / 24,975 da borda) | **x 27,05 / 117,95** (27,05 / 27,05 da borda) |
| recorte dos conectores (centrado no painel) | −2,075 em relação à placa | **centrado na placa** |
| volumes | corpo 64 128,93 · total 103 415,47 mm³ | corpo **64 130,22** · tampa **9 488,12** · total **103 416,44 mm³** (103,42 cm³ ≈ 107,6 g) |

Conferências: `docs/conferencia-pecas.md` (7 checks OK, placa × peças 0,000 mm³,
torre Ø8,40 z 32,0/piloto 16,0, perfil 0,000 mm fora), `conferencia-pes.md`
(assentos OK), `conferencia-colmeia.md` (50 abertos/lado, teia 3,0),
`conferencia-zona.md` (0,0 mm³ na zona de 17 mm; teto 22,2 mm, folga 5,2 mm;
folga até a torre 2,65 mm dos dois lados).

**Consequência:** os 5 knobs ficam 2,075 mm à esquerda do centro do painel
(o grupo de pots não é centrado na placota: 8,15 à esquerda contra 12,30 à
direita). Não é possível centrar os dois ao mesmo tempo — a escolha de
15/12/2026 (knobs centrados) foi invertida em 20/12/2026 a pedido do Angelo.

**Pendência:** reimprimir `corpo` (e a `tampa`, que ainda não foi impressa na
versão 145,0) e conferir o encaixe da placota no canal e as 4 colunas nos furos
M2 da placa maior.

## 20/12/2026 (2) — profundidade: face da placota em y 4,7 e placa maior 20,0 atrás

Decisão do Angelo (depois de ver o corpo impresso): *"os knobs podem
centralizar. O problema era a profundidade. A placa não está no lugar certo, os
parafusos, para a face da placa ficar no lugar certo. A entrada dos parafusos
fica muito mais para frente do que está a face"* e *"assim que acabou a
placota, uns dois centímetros está bom. Parece ter bem mais"*.

A variante de 20/12/2026 (1) — placota centrada, `MONT_X 24,85` — foi
**descartada**; `MONT_X` volta a `PW/2 − 45,575 = 26,925` (knobs centrados,
furos em 35,075..109,925, margens 35,075).

### O que mudou

- `placa-referencia.scad`: vão placota → placa maior `PLACA_Y` 11,1
  (`plac_e + pot_d + 0,6`) → **20,0**.
- `case-v2.scad`: `PLACA_Y` 4,8 (`PT + 2,4`) → **4,7** (`PT + 2,3`); `postes_y`
  passam a `PLACA_Y + 20,0 + 7,6 / + 68,4` = **y 32,3 / 93,1**.
- `conferir_pecas.py`: `MONT_X` 26,925, `PLACA_Y` 4,7, colunas com `+ 20,0`.
- STLs reexportados; conferência rerodada (7 checks OK; zona OK).

### Medido (STLs novos)

| item | antes | agora |
|---|---|---|
| face frontal da placota | y 4,80 | **y 4,70** (tampa 0..2,4; porca AF10 y 2,4..4,7) |
| espessura da placota | y 4,80..5,80 | y 4,70..5,70 |
| placa maior | y 15,90..86,30 | **y 24,70..95,10** |
| vão placota → placa maior | 10,1 face a face (11,1 do y0) | **19,0 face a face (20,0 do y0)** |
| atrás da placa até a parede traseira (y 117) | 30,7 | **21,9** |
| colunas M2 (piloto) | y 23,5 / 84,3 | **y 32,3 / 93,1** |
| furos M2 da placa | y 23,5 / 84,3 | idem (20,0 do y0) |

Volumes: corpo 64 130,22 · total 103 416,44 mm³ (≈ 107,6 g ABS). Sobreposição
placa × peças: 0,000 mm³; torres/tores e colmeia sem mudança.

### Por que a face não chega a y 2,4

A porca AF10 × 2,3 não cabe atrás da tampa sem recesso: recuando a placota
para y 2,5 (tampa 2,4 + 0,1), os pots atravessam a face interna dura da tampa
em **397,5 mm³** (medido no conferir_pecas, check 4). As opções que fechariam
a 2,4 seriam alargar o recesso interno da tampa para ≥ 2,4 mm de profundidade
(campo com 0,0 de espessura — inaceitável) ou recortar 5 vãos na tampa; por
ora a face fica em 4,7, 2,3 mm atrás do plano ideal.

**Pendência:** reimprimir `corpo` e `traseira`? (a traseira não mudou) e a
`tampa`; conferir o encaixe da placota no canal, as 4 colunas nos furos M2 da
placa maior e a folga dos conectores na traseira (sobram ~22 mm atrás da placa;
o painel traseiro fica em y 117).


## 20/12/2026 (3) — a placa maior volta a ser grudada na placota (vão 0)

Decisão do Angelo: *"a placota é grudada na pcb. os pots ficam grudados na
pcb. a caixa dos pots tem 12 mm de altura e 9,5 mm de profundidade"*.

### O que tinha acontecido

A placa maior e a placota nasceram grudadas (commit 2d4e574, 13/12/2026:
`plac_e + 0,6` = 1,6 mm atrás da face da placota). Em **a45155e** (14/12/2026)
as colunas do case — que nasceram em `PLACA_Y0 = 13,5`, provisório, no commit
330d511 — estavam 9,5 mm à frente dos furos M2 da placa e, em vez de mover as
colunas, a **referência da placa foi empurrada para trás**:
`PLACA_Y = plac_e + pot_d + 0,6 = 11,1`. Esse é o commit que separou as duas
(o próprio comentário diz *"antes estava 1,6 atrás e os furos M2 ficavam
9,5 mm à frente das colunas do case"*). Em 19/12/2026 (d4a22c3) as colunas
foram corrigidas (+ 11,1) e em 20/12/2026 (5c93b77) o vão passou a 20,0 — ou
seja, desde 14/12 a placa maior estava solta, cada vez mais longe.

### O que mudou

- `placa-referencia.scad`: `PLACA_Y = plac_e` (1,0; vão 0). Histórico do vão:
  1,6 (13/12) → 11,1 (14/12) → 20,0 (20/12) → **0**. `pot_h` 10,0 → **12,0** e
  `pot_d` 9,5 confirmado (medidos em 20/12/2026).
- `case-v2.scad`: `PLAC_E = 1,0`; `postes_y` = `PLACA_Y + PLAC_E + 7,6 / + 68,4`
  = **y 13,3 / 74,1** (era `PLACA_Y + 20,0 + …` = y 32,3 / 93,1).
- `tools/conferir_pecas.py`: `PLAC_E` e a reta do eixo da coluna (extras).
- `perfil-v2.scad`: comentário do 20/12.

### Medido (STLs reexportados com CGAL; 7 checks OK)

| item | antes | agora |
|---|---|---|
| placa maior | y 24,70..95,10 | **y 5,70..76,10** (1,0 atrás da face da placota) |
| vão placota → placa maior | 19,0 face a face | **0,0** (encostada) |
| colunas M2 (piloto) | y 32,3 / 93,1 | **y 13,3 / 74,1** (60,8 entre as fileiras) |
| caixas dos pots (9,5 × 12,0) | z 12,75..22,75 (h 10,0 provisório) | **z 11,75..23,75** → 0,35 mm acima da face de cima da placa |
| atrás da placa até a traseira (y 117) | 21,9 | **40,9** |
| zona de exclusão de 17 mm | y 24,70..95,10 | **y 5,70..76,10**, 0,0 mm³ dentro |

Conferências: `conferencia-pecas.md` (7 checks OK; placa × peças 0,000 mm³;
canal do piso 0/5832 pontos; pots × placa = vazio), `conferencia-zona.md`
(0,0 mm³ na zona, que agora vai de y 5,70 a 76,10), `conferencia-pes.md`,
`conferencia-colmeia.md` — todos OK. Volumes: corpo 64 130,17 · traseira
7 416,42 · tampa_topo 22 381,66 · tampa 9 488,45 = **103 416,69 mm³**
(103,42 cm³ ≈ 107,6 g ABS).

### Furos M2: 60,8 ou 61,0?

O modelo tem 60,8 mm entre as fileiras (centros em 7,6 e 68,4 da borda
frontal; 58,8 mm de periferia a periferia medidos em 13/12 + Ø2,0 do furo, e
a periferia da traseira a 1,0 da borda). O Angelo mediu **61,0 mm** entre
centros: 0,2 mm de diferença, dentro da leitura. Se valer 61,0, a fileira de
trás vai de 68,4 para 68,6 e a coluna de 74,1 para 74,3 (a borda traseira fica
com 1,8 em vez de 2,0) — pendente de decisão.

**Pendência:** reimprimir `corpo` (as 4 colunas andam 18,4 mm para a frente);
conferir no hardware os 0,35 mm entre as caixas dos pots e a face de cima da
placa — o modelo supõe a caixa centrada no eixo do pot (eixo_z 11,35).


## 20/12/2026 (2) — M2 em 91 × 61, 25 mm atrás da placa, parafusos Allen, frente em x 12 e knobs

Pedidos do Angelo (20/12/2026, 2º turno):

> "a distância entre os parafusos é 61mm, entre os da frente e os de trás, e 91
> entre os lados" · "o espaço atrás da pcb, vamos deixar 2,5cm, pra fios e os
> conectores da traseira" · "Os parafusos de cima vamos trocar para allen m3. e
> os da frente, também allen m3 e manter a cabeça cônica, e colocar eles um
> pouco mais pro centro, tá muito na borda, fica estranha a estética." ·
> "vamos colocar também os nobs nas pontas dos potenciometros, o de volume é
> maior, tem 20,5 de diâmetro, e é 17 de comprimento, e os outros 15 de
> diâmetro, 15,5 de comprimento."

Antes disso, proposta de trocar as 4 torres do topo por vigas de um lado ao
outro: **descartada com medição** (viga sobre a placa só cabe em z 28,4..32 =
3,6 mm, porque a zona de 17 mm proíbe abaixo de 28,4 e o corpo acaba em ZL 32
→ rosca de 1,2×D contra 16 mm hoje; e a viga atravessando a largura é ponte de
105–138 mm em ABS). Decisão do Angelo: "vamos manter as torres e deixar o
espaço".

### O que mudou

- `placa-referencia.scad`: `m2` → x **2,15 / 93,15** e y **7,6 / 68,6** (91 × 61
  centros; eram 90,9 × 60,8). Knobs novos: `knob_d` / `knob_l` (Ø15,0 × 15,5 nos
  quatro menores, Ø20,5 × 17,0 no volume), `knob_y0 = −(porca_h + 2,4) = −4,7`,
  `module knobs()`, `parte="knobs"` e incluídos no `montado`.
- `case-v2.scad`: `postes_x` = `MONT_X + 2,15 / + 93,15` (29,075 / 120,075) e
  `postes_y` → **y 13,3 / 74,3**; `OB_D` 119,0 → **103,1**; `HEX_Y1 =
  OB_D − PAR − 3,0` (= 98,1) e colmeia **11/10 colunas** (era 13/12);
  `TOPO_CB_Z` 35,3 → **34,1** (cabeça Allen DIN 912 M3×16, Ø5,5 × 3,0, topo em
  37,1, 0,46 mm abaixo da borda 37,57); `FRENTE_X` 5,0 → **12,0** com nervura em
  `buchas_frente()` (x 2,8..14,5 · y 2,4..9,4 · z 15,25..20,25) levando a bucha
  Ø5 até a face interna reta (x 3,4).
- `tampa-v2.scad`: `frente_x` 5,0 → **12,0** (escareado cônico 90° mantido, agora
  para a cabeça cônica Allen DIN 7991 M3×8).
- `tools/`: `conferir_pecas.py` (OB_D, TOPO_CB_Z, TOPO_HEAD_H = 3,0, FRENTE_X,
  eixo da coluna +2,15 e textos), `conferir_pes.py` (OB_D, PES_Y, textos),
  `render_pes.py` e `conferir_colmeia.py` (Y0/Y1 = 10 / 98,1; 11/10 colunas).

### Medido (STLs reexportados com CGAL; 7 checks OK)

| item | antes | agora |
|---|---|---|
| profundidade externa OB_D | 119,0 | **103,1** |
| espaço atrás da placa (76,1 → face interna da traseira) | 40,9 | **25,0** |
| colunas M2 (piloto) | y 13,3 / 74,1 · x 29,125 / 120,025 | **y 13,3 / 74,3 · x 29,075 / 120,075** (61 × 91) |
| torres do topo (y) | 25 / 100 | **25 / 84,1** |
| contrabaixo do topo (fundo) | z 35,3 (panela 1,8) | **z 34,1** (Allen 3,0; topo 37,1) |
| M3 da frente (x) | 5,0 / 140,0 | **12,0 / 133,0** |
| colmeia | 13/12/13/12 = 50/lado, y 10..114, 1 083 mm²/lado | **11/10/11/10 = 42/lado**, y 10..98,1, **909 mm²/lado** |
| pés (y) | 15 / 104 | **15 / 88,1** |
| volumes | 103 416,69 mm³ (107,6 g) | **93 132,56 mm³** (93,13 cm³ ≈ 96,9 g ABS) |

Volumes por peça: corpo 56 878,72 · traseira 7 416,42 · tampa_topo 19 272,28 ·
tampa 9 565,14 mm³. Conferências: `conferencia-pecas.md` (7 checks OK; 6 eixos
M3 δ ≤ 0,025; sobreposição 0,000; perfil 0 vértices), `conferencia-zona.md`
(0,0 mm³; folga 5,20 mm), `conferencia-pes.md`, `conferencia-colmeia.md` — todas
OK.

### Knobs e M3 da frente

Knobs (medidos): Ø15,0 × 15,5 nos 4 menores e Ø20,5 × 17,0 no volume; no painel
(centros em 35,075..109,925) cobrem **x 27,57..120,18** → margens 27,57 / 24,83
nas pontas, sem conflito com os M3 da frente (escareado Ø6 em 9..15 e 130..136;
folga 12,5 mm até o primeiro knob).

**Pendência:** reimprimir corpo, traseira, tampa de cima e tampa (o perfil é
compartilhado; a profundidade caiu 15,9 mm e a tampa frontal mudou os 2 furos).


### Menu da referência — knobs com acabamento prata

Pedido do Angelo (20/12/2026): "gera no menu da placa ys-s100l (referência) uma
opção para eu colocar os acabamentos do knob na ponta dos potenciometros, cor
prata".

- `placa-referencia.scad`: `acab_rel_d = 0,70`, `acab_h = 1,0`, `acab_ch = 0,4`;
  `module acabamento_knob(dk, y_ponta)` (pastilha chanfrada na ponta do knob),
  `module acabamentos()` e `parte = "acabamentos"`; o `montado` passou a incluir
  os knobs e os acabamentos.
- `case-v2.scad`: checkbox novo **`mostrar_knobs`** no grupo *Placa do YS-S100L
  (referência)* (vem desmarcado, depende de `mostrar_placa`); em `placa_ys()`
  desenha `knobs()` em grafite (`[0.13, 0.13, 0.15]`) e `acabamentos()` em
  `color("Silver")`.
- Medido no STL (`-D '_parte="placa"' -D mostrar_knobs=true`): 4 pastilhas
  Ø10,5 × 1,0 em y −16,5..−15,5 e 1 de Ø14,35 × 1,0 em y −18,0..−17,0, todas
  com centro em z 17,75. É só preview: os STLs das 4 peças não mudaram.
