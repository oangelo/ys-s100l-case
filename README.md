# ys-s100l-case — gabinete para o amplificador YS-S100L (2.1)

Gabinete impresso em ABS para a placa **YS-S100L** (2 canais de 50 W + 100 W no
subwoofer, fonte 12 V), com 5 potenciômetros no painel da frente e tecla + XT60 +
3 conectores RCA na traseira. CAD paramétrico em OpenSCAD, STLs prontos para fatiar.

> **Este README descreve a v1** (case fechada, substituída em 13/12/2026). A
> **v2** é a versão atual: 4 peças, **150,0 × 119,0 × 38,0 mm** (41,5 com os
> pés), 6 parafusos M3 (4 no topo + 2 na tampa frontal, um por ponta), knobs
> centrados e 4 assentos Ø12 para pés Ø10 × 3,5 separados.
> Em 19/12/2026 (opção B) largura e altura cresceram (115,05 × 35,0 → 150,0 ×
> 38,0) para os 4 M3 do topo ficarem fora da placa e a **zona de exclusão de
> 17 mm** (altura do dissipador) sobre a placa ficar livre; a cunha do topo
> virou bloco reto (sem o 45° — o corpo é impresso com a face frontal na mesa);
> as colunas da placa foram corrigidas (estavam 11,1 mm à frente dos furos M2).
> A profundidade passou de 89,0 para **119,0 mm** em 16/12/2026. Cotas,
> medições e pendências da v2 estão em `docs/versoes.md`; as conferências
> reproduzíveis estão em `docs/conferencia-pecas.md`, `conferencia-pes.md`,
> `conferencia-colmeia.md` e `conferencia-zona.md`.
> Os números da tabela abaixo são da v1.

| | |
|---|---|
| externo | **108,5 × 89,0 × 35,2 mm** (corpo 32,6 + tampa 2,6) |
| interno | 102,5 × 83,0 × 30,2 mm — placa 95 × 71 × 25 em z = 4,0, sobre 4 postes |
| material | 74,7 cm³ ≈ **78 g** em ABS |
| fixação da tampa | 4 boss de 11,5 mm no topo da parede, pé cortado em rampa de 45°, piloto Ø2,5 × 11, parafuso M3×10 |
| fixação da placa | 4 postes Ø6,4 × 4,0 no piso, piloto Ø1,9 × 3,5, parafuso M2×8 por cima |
| frente | 5 furos Ø8,4 (pots) com spotface Ø13, eixo em z = 16,5 |
| traseira | tecla KCD1 19 × 13 · XT60E-M 16,2 × 8,4 (furos M2,5 a 20 mm) · 3 RCA Ø8,2 (L, R, sub) |
| topo | tampa aparafusada, lisa (a colmeia fica toda na lateral/corpo) |

**Fonte: 12 V.** 200 W / 12 V = 16,7 A — por isso a entrada é XT60 e não DC jack
(DC-022 comum é de 2–3 A). O LED da tecla KCD1 tem que ser a versão **12 V**.

> **Conferir antes de imprimir (v1):** (1) os **4 furos de fixação** estão em 5 mm de
> cada borda (`m2_pos`), valor provisório; (2) a placa está modelada como
> **95 × 71 × 25**. A ficha do fabricante declara 95 × 88 × 25; na v2 a placa foi
> medida em bancada (95,3 × 70,4 × 1,0) e a medida de 88 foi descartada.

## v2 (versão atual, 19/12/2026)

Corpo com a silhueta da frente em toda a profundidade, cortado em **4 peças**:
**corpo** (base + as duas laterais numa peça em U, 15/12/2026), traseira (já com
os recortes dos conectores), tampa de cima e tampa frontal — folga de 0,15 mm
nas juntas em y (corpo × traseira, tampa × topo); o resto é contato de assento.
6 parafusos M3, rosca direto no ABS: 4 no topo (x 19,0 / 131,0; y 25/100; em
blocos retos nas laterais) com **M3×16** e 2 na tampa frontal, um por ponta,
em (5,0 ; 17,75) e (145,0 ; 17,75), na linha dos knobs — em buchas horizontais
Ø5 das laterais (furo Ø3,4 escareado Ø6 na tampa; M3×8); a tampa tem pad
interno Ø8 de espessura cheia em volta dos 2 furos;
placa em 4 colunas Ø6,4 com piloto M2 (y 23,5 / 84,3 — os furos M2 da placa).
Conectores traseiros centrados no painel (`TRAS_X`). Grupo de knobs centrado,
5 furos Ø8,4, eixo em z 17,75; tampa 150,0 × 38,0 × 2,4. Em 17/12/2026 a placa
e a placota recuaram 2,4 mm (face frontal da placota em y 4,8): as porcas dos
pots (AF10 × 2,3) cabem atrás da tampa sem recesso — a frente ficou intacta.

Para apoiar, o corpo ganhou **4 assentos planos Ø12** em z=0 (x 22,0 / 128,0,
y 15,0 / 104,0) para **pés Ø10 × 3,5** separados — TPU 95A impresso
(`models/v2/pes-4x.stl`, 4 pés 2×2) ou bumper de borracha autoadesivo; o
assento é rente ao plano z=0, sem ressalto (ressalto para baixo pediria
suporte em todo o fundo). Altura montada 41,5 mm; pegada 106,0 × 89,0 mm.

As laterais são **vazadas** com colmeia de hexágonos regulares (5,0 entre
faces planas, teia 1,5, y 10..114): **4 linhas**, todas no corpo/lateral (z
7,95..30,61); a tampa de cima (z > 32) é lisa e a junta 30,6..32,0 é maciça.
O padrão é **aleatório, aberto × fechado** (sorteio em
`openscad/colmeia_padrao.scad`, semente 20261219): 38 abertos e 12 fechados
por lado (24%) — hexágono fechado é parede maciça, sem corte; área aberta
823 mm²/lado (era 1 152 mm² nas 6 fendas de 2,0/0,9, trocadas em 19/12/2026).
Os 12 hexágonos que invadem as faixas dos blocos dos M3 do topo (y 20,8..29,2
e 95,8..104,2) são omitidos — a parede fica maciça em volta de cada bloco;
ver `docs/conferencia-colmeia.md`.

| | |
|---|---|
| externo | **150,0 × 119,0 × 38,0 mm** (cintura 33,2, pontas R19,0, parede 2,0) |
| interno | piso plano em z 6,4; vão de 137,9 em z 6,5; teto 33,6 na faixa da placa (folga 5,2 sobre a zona de 17 mm) |
| placa | 95,3 × 70,4 × 1,0 (medida em bancada) + placota dos pots 95,3 × 23,3 × 1,0; x 29,425..124,725 (knobs centrados); face frontal da placota em y 4,8 (recuada 2,4 da tampa para as porcas dos pots, 17/12/2026) |
| volume | 105,84 cm³ ≈ **110,1 g** em ABS (soma das 4 peças, medido) |
| ventilação | colmeia passante por lateral (no corpo): hexágonos 5,0 entre faces planas, teia 1,5, y 10..114; 4 linhas, z 7,95..30,61 (a 4a no domo, corte até x=9,0); padrão aleatório aberto/fechado (38 abertos, 12 fechados/lado; 12 omitidos nas cunhas); tampa de cima (z > 32) lisa |
| pés | 4 assentos Ø12 no corpo em z=0 (x 22,0 / 128,0 · y 15,0 / 104,0); pé separado Ø10 × 3,5 (TPU ou borracha); altura montada 41,5 mm |
| cores (16/12) | caixa (corpo, traseira, tampa de cima) em ABS **cinza claro**; tampa frontal em ABS **bege**; pés em TPU **preto** |
| frente | 5 furos Ø8,4, eixo em z 17,75, margens 33,38/33,38; tampa 150,0 × 38,0 × 2,4, presa por 2 M3 (1 por ponta, em z 17,75) |
| traseira | KCD1 19 × 13, XT60 16,2 × 8,4 + 2 furos Ø2,7 a 20 mm, 3 RCA Ø8,2 — linha z 19,5 |

Peças e volumes medidos, correções de 14/12/2026 e pendências reais estão em
`docs/versoes.md`.

## Arquivos

| caminho | o que é |
|---|---|
| `openscad/case-v2.scad` | v2: corpo — checkboxes no Customizer do OpenSCAD (corpo, traseira, topo, frente) ou `-D _parte="corpo"` na linha de comando (`"montado"`, `"buchas"` além das 4) |
| `openscad/tampa-v2.scad` | v2: tampa frontal, 150,0 × 38,0 × 2,4, 5 furos Ø8,4 + 2 furos M3 Ø3,4 escareados (um por ponta) |
| `openscad/perfil-v2.scad` | v2: contorno da frente compartilhado por todas as peças |
| `openscad/placa-referencia.scad` | v2: placa maior + placota dos pots com as cotas medidas (montagem em x 29,425; placa em y 15,9..86,3; `zona_alta()` = zona de exclusão de 17 mm sobre a placa) |
| `openscad/pe-v1.scad` | v2: pé separado Ø10 × 3,5 (chanfro 0,4/0,2), 4 unidades 2×2 por padrão (`PES_QTD=1` dá um) |
| `openscad/amp-case.scad` | v1: modelo paramétrico; `parte="corpo"` ou `parte="tampa"` |
| `models/corpo.stl`, `models/tampa.stl` | v1: export (1 casca, watertight) |
| `models/v2/` | v2: 4 STLs finais no referencial do case (`corpo`, `traseira`, `tampa_topo`, `tampa`) + `pe.stl` e `pes-4x.stl` — export de 19/12/2026 |
| `tools/conferir_pecas.py` | v2: exporta e confere as 4 peças (sobreposição, furos, placa, bloco do topo, overhang, fundo reto) e grava `docs/conferencia-pecas.md` |
| `tools/conferir_pes.py` | v2: exporta os pés e confere assentos, pé e placa 4× nos STL; grava `docs/conferencia-pes.md` |
| `tools/gerar_padrao_colmeia.py` | v2: sorteia o padrão aberto/fechado (semente 20261219, 25% de 50 sites = 12 fechados) e grava `openscad/colmeia_padrao.scad` (`COLMEIA_FECHADOS`) |
| `openscad/colmeia_padrao.scad` | gerado: lista [y,z] dos hexágonos fechados (12 de 50) — incluído por `case-v2.scad` |
| `tools/conferir_colmeia.py` | v2: mede a colmeia das laterais (abertos vazados, fechados/omitidos maciços, teia, faixa em z, junta, área e volume); grava `docs/conferencia-colmeia.md` |
| `tools/conferir_zona.py` | v2: exporta a zona de exclusão de 17 mm sobre a placa (`_parte="zona"`) e mede a ocupação por peça e a folga até o teto; grava `docs/conferencia-zona.md` |
| `tools/render_pes.py` | v2: renders dos pés/assentos (`renders/pes-*.png`, paleta técnico) e das cores de material (`renders/cor-*.png`, `--paleta cor`) |
| `tools/render_lados.py` | v2: 6 vistas laterais na paleta cor (`renders/cor-lado-*.png`): perfis retos esq/dir e 3/4 com frente e traseira |
| `tools/render_pecas.py` | v2: renderizador próprio (z-buffer) das vistas finais |
| `docs/conferencia-pecas.md` | v2: relatório medido dos 7 checks (19/12/2026) |
| `docs/conferencia-pes.md` | v2: relatório medido dos assentos e pés (19/12/2026) |
| `docs/conferencia-colmeia.md` | v2: relatório medido da colmeia lateral (19/12/2026) |
| `docs/conferencia-zona.md` | v2: relatório medido da zona de exclusão de 17 mm sobre a placa (19/12/2026) — **0 mm³** dentro da zona; teto 5,2 mm acima dela |
| `docs/versoes.md` | v1 → v2, conferência medida das peças, fixação, correções de 14/12/2026 e pendências |
| `docs/gabinete.md` | v1: cotas, decisões de projeto, defeitos encontrados e correções |
| `docs/lista-compra.md` | conectores, preços e observações de montagem |
| `docs/BOM.md` | lista de material completa (impressas, ferragens, conectores, cabos) com links e total |
| `docs/referencia-design.jpg` | render de outro amplificador, guardado **só como linguagem visual** — as cotas da imagem não são medida |
| `docs/referencia-design-painel.jpg` | painel escovado + tampa de madeira de outro amplificador, também só linguagem visual (sem cotas na imagem) |
| `renders/` | vistas geradas por renderizador próprio (z-buffer, sem OpenGL); pés: `pes-montado.png`, `pes-montado-baixo.png`, `pes-assentos.png`, `pes-4x.png`, `pes-colmeia.png`, `pes-corte.png`; cores: `cor-montado.png`, `cor-montado-baixo.png`, `cor-frente.png`, `cor-frente-reto.png`, `cor-4x.png`, `cor-colmeia.png`; vistas laterais: `cor-lado-esq.png`, `cor-lado-dir.png`, `cor-lado-esq-frente.png`, `cor-lado-dir-frente.png`, `cor-lado-esq-tras.png`, `cor-lado-dir-tras.png` |
| `src/` | case de referência do guppyk2 (thing:4743037), medido, só como linguagem |

## Exportar

```sh
openscad -D parte='"corpo"' --export-format binstl -o corpo.stl openscad/amp-case.scad
openscad -D parte='"tampa"' --export-format binstl -o tampa.stl openscad/amp-case.scad
```

Cada peça leva ~2 min no export (o `$fn=72` e a colmeia da tampa dominam o tempo).

v2 (as 3 partes de `case-v2.scad` e a tampa frontal):

```sh
for p in corpo traseira tampa_topo; do
  openscad -D "_parte=\"$p\"" --export-format binstl -o "$p.stl" openscad/case-v2.scad
done
openscad --export-format binstl -o tampa-frontal.stl openscad/tampa-v2.scad
```

Pés (peça separada, TPU): 4 unidades 2×2 ou um só:

```sh
openscad --export-format binstl -o pes-4x.stl openscad/pe-v1.scad
openscad -D PES_QTD=1 --export-format binstl -o pe.stl openscad/pe-v1.scad
```

## Verificações feitas no STL (não no olho)

v1:

- placa 95 × 71 × 25 amostrada em 87 685 pontos: **0 dentro** do corpo;
- torres meia-lua com topo em z = 13,7 nas quatro posições, simétricas;
- piloto M3 aberto no topo da torre (o corpo tem **1 casca**);
- recorte do XT60 e furos do painel confirmados por raycast pela parede traseira.

v2 (19/12/2026, `docs/conferencia-pecas.md`, `conferencia-pes.md`,
`conferencia-colmeia.md`, `conferencia-zona.md`):

- 4 peças, cada uma com **1 corpo** e watertight; volumes 70 644,30 (corpo),
  7 720,41 (traseira), 23 248,52 (tampa de cima) e 9 785,59 mm³ (tampa);
  total **111 398,82 mm³** (111,40 cm³ ≈ 115,9 g de ABS);
- sobreposição entre peças: **0,000 mm³** (grade de 0,3 mm e vértices a mais de
  0,05 mm da superfície); folgas de junta 0,15 em y e 0,00 no assento;
- placa de referência: **0,000 mm³** dentro das peças (x 29,425..124,725);
  borda da placota no canal do piso (z 6,10; canal 5,70..6,71);
- 6 furos M3 (4 topo + 2 frente) alinhados às buchas (δ ≤ 0,025 mm), passantes,
  pilotos cegos (topo 13,0 mm com 1,0 mm de fundo; frente 6,0 mm com 1,10 mm);
- 4 M3 do topo em x **19,0 / 131,0** (y 25/100): a tampa tem por baixo um
  **cilindro Ø8,4** (de z 32 até a casca, sem nada acima do domo) com
  **contrabaixo Ø6,0** de fundo em z 35,3; por fora a superfície é o domo liso,
  só a boca do furo Ø6,0 — a cabeça panela DIN 7985 (Ø5,6 × 1,8) fica
  escondida, 0,68 mm abaixo da borda do furo (37,75); parafuso **M3×16**
  engata 12,7 mm no piloto da lateral;
- na lateral, o bloco do topo é **reto** (sem o 45°): bloco de 8,4 mm em y, de
  x 3,4 a x 23,2 (ponta Ø8,4 em x 19,0), **topo em z 32,0** (ZL; era 26,0) e
  **fundo reto em z 18,0** (1,0 mm de parede abaixo do piloto, que acaba em
  19,0); a placa começa em x 29,425, então o bloco fica fora dela;
- **zona de exclusão de 17 mm sobre a placa** (dissipador): **0,000 mm³** de
  caixa dentro dela; teto a 22,2 mm da placa (5,2 mm acima do topo da zona);
- recortes da traseira medidos por raio: KCD 19,0 × 13,0; XT60 16,2 × 8,4;
  furos Ø2,70 a 20 mm; 3 RCA Ø8,19;
- faces voltadas para baixo > 45°: 55 145 mm² nas 4 peças (tampa_topo 16 279) (suporte a avaliar na
  impressão; a tampa frontal é toda assento);
- 4 assentos de 48 lados em `corpo.stl`: centros (22,000 ; 15,000),
  (22,000 ; 104,000), (128,000 ; 15,000) e (128,000 ; 104,000) — δ 0,000 mm do
  nominal; Ø externo 12,00; face em z = 0,0000; área 451,10 mm² no total;
  `pe.stl`: 271,39 mm³; `pes-4x.stl`: 1 085,55 mm³ (≈ 1,31 g de TPU 95A);
- colmeia por lateral: hexágonos de 4,99 mm em y × 5,77 mm em z (nominal 5,00
  × 5,77), teia 1,51 mm (nominal 1,50), passo y 6,50 / z 5,63; 4 linhas, z
  7,96..30,60 (linhas em 10,837 / 16,466 / 22,095 / 27,724; a 4a escalonada);
  padrão aleatório (semente 20261219): 38 abertos e 12 fechados/lado (24%);
  todos os abertos vazados (centro + 18 pontos), todos os fechados e omitidos
  maciços; teias maciças; junta z 30,60..32,00 (1,40 mm) maciça; 12
  hexágonos/lado omitidos nas faixas das cunhas; área aberta 823 mm²/lado; a
  colmeia retira 3 680,86 mm³ do corpo; a tampa de cima não tem colmeia
  (volume igual ao sem-colmeia);
- 2 M3 da frente em (5,00 ; 17,75) e (145,00 ; 17,75): eixos δ 0,000 mm; furo
  da tampa Ø3,40, escareado 90° (boca 5,89 / prof. 1,25), bucha Ø5, piloto
  cego fundo 8,30 e parede 1,10 mm; pad interno Ø8 de espessura cheia.

## Gerar peças no OpenSCAD (checkboxes do Customizer)

Abra `openscad/case-v2.scad` no OpenSCAD. No painel **Customizer** (Window >
Customizer) aparece a seção **Peças a gerar** com quatro checkboxes:

- **Corpo** — base (piso + 4 colunas) + as duas laterais, uma peça em U
- **Traseira** — painel com os recortes dos conectores
- **Topo** — tampa de cima com os 4 furos M3
- **Frente** — tampa frontal, já na posição montada

E, na seção **Placa do YS-S100L (referência)** logo abaixo, o checkbox:

- **Placa do YS-S100L** (`mostrar_placa`, vem **desmarcado**) — placa maior +
  placota dos pots + potenciômetros (o fantasma do `placa-referencia.scad`),
  colocados atrás da frente na posição da montagem: x `MONT_X`, y 4,8 (face da
  placota atrás da tampa) e z 6,4 (piso interno). Marque junto com as peças
  para ver como a PCB fica dentro da case; desmarque antes de exportar STL de
  peça para imprimir (a placa é referência, não peça). No preview ela sai
  **verde** (`color([0.10, 0.42, 0.22])`), destacada da case.
- **Zona de exclusão de 17 mm** (`mostrar_zona`, vem **desmarcado**) — o
  paralelepípedo de 95,3 × 70,4 × 17,0 mm sobre a placa maior (topo da placa em
  z 11,4 → 28,4), em vermelho translúcido: é a altura do dissipador (peça mais
  alta) e nada da caixa pode ocupar esse volume. Também por linha de comando:
  `-D '_parte="zona"'`. A medição está em `docs/conferencia-zona.md`
  (`tools/conferir_zona.py`).

Marque o que quiser ver/exportar: cada peça entra na posição do case, então
dá para conferir várias juntas (com as folgas de 0,15) ou isolar uma só
(marcando apenas ela) e exportar o STL. F5 = pré-visualização, F6 = render
completo; "Export as STL" grava a geometria visível. A tampa-frontal sozinha,
na orientação de impressão (deitada), continua sendo o `openscad/tampa-v2.scad`.
Os demais parâmetros ficam na seção `[Hidden]` e não poluem o Customizer.

Pela linha de comando continua igual, só o nome mudou para `_parte`:

    openscad -D '_parte="corpo"' -o corpo.stl openscad/case-v2.scad

(`"corpo"`, `"traseira"`, `"tampa_topo"`, `"tampa"`, `"montado"`, `"buchas"`,
`"nenhum"`.)

## Case de referência (`src/`)

Origem: https://www.thingiverse.com/thing:4743037 — "Bluetooth 2.1 Amplifier
2x50W+100W TPA3116D2", autor **guppyk2**, licença CC BY-NC (ver `src/LICENSE.txt`).
Baixado em 11/12/2026 (zip de 2.619.856 bytes). Serviu só como linguagem de projeto —
o gabinete deste repositório foi desenhado do zero para a placa do Angelo.

| arquivo | bbox medido (mm) | volume | massa ABS |
|---|---|---|---|
| Amp_Case_2-1_V2.stl | 135,0 × 118,5 × 25,0 | 52,82 cm³ | 55 g |
| Amp_Lid_2-1_V2.stl | 135,0 × 118,5 × 6,13 | 45,71 cm³ | 48 g |
| Volume_Knob_17mm.stl | Ø17,0 × 12,0 | 2,01 cm³ | 2 g |
| Volume_Knob_126mm.stl | Ø12,6 × 12,0 | 0,97 cm³ | 1 g |
| amplifier_feet.stl | Ø10,0 × 3,5 | 0,20 cm³ | — |

Medições no STL do original: cavidade em z = 4 mm **131,0 × 114,5**, parede 2,0 mm,
5 furos de knob Ø7,5 com passo 18,5 centrados em x = 67,5. Foi projetado para a
ZK-TB21 (120 × 100 × 22) — não encaixa nesta placa.

## Referência de design (`docs/referencia-design*.jpg`)

Duas imagens de **outros** amplificadores, guardadas apenas como **linguagem visual**.
Nenhuma cota deste projeto saiu delas.

**`referencia-design.jpg`** — três vistas (topo, frente, lateral) de corpo preto:
bordas superior e inferior côncavas, cantos arredondados, cinco botões dourados
alinhados na frente, aletas laterais, quatro parafusos de tampa e pés cilíndricos.

- **o que se aproveita:** silhueta com as bordas côncavas e cantos arredondados,
  cinco controles na mesma linha e com passo constante, pés cilíndricos e parafusos
  de tampa aparentes;
- **o que não se aproveita:** as cotas da imagem (≈120 × 80 × 34 mm, passo ≈24 mm)
  são arredondadas e de um produto de outro tamanho. As medidas do projeto são as da
  placa medida em bancada (`docs/versoes.md`);
- **aletas laterais** não estão no modelo v2: com parede de 2,0 mm elas comeriam
  espessura ou aumentariam a largura. Ficam como opção estética, se o Ângelo quiser.

**`referencia-design-painel.jpg`** — vista de três quartos de um AMP-15: painel de
alumínio escovado como barra espessa de cantos arredondados, tampa de madeira escura,
dois knobs grandes nas extremidades ("Input" à esquerda, "Volume" à direita), display
circular no centro e dois botões pequenos ("Standby", "Display") ladeando o display.
A imagem não tem cotas.

- **o que se aproveita:** painel frontal como peça autônoma e espessa — que é
  exatamente o papel da `tampa-v2` —, cantos arredondados, contraste de acabamento
  entre painel e corpo, e a leitura de "aparelho de mesa" (baixo, largo, de frente
  limpa);
- **o que não se aproveita:** o layout de dois knobs com display no meio. A placa
  medida tem cinco pots em linha, e o display não existe nela. A tampa de madeira
  também não: aqui ela é decorativa; no projeto é a tampa estrutural de cima.

## Licença e crédito

O modelo deste repositório é **CC BY-NC-SA 4.0** — ver `LICENSE`.

O case de referência em `src/` é de **guppyk2**, licenciado em **CC BY-NC**; os
arquivos originais e a licença estão preservados em `src/LICENSE.txt`.
Nada aqui é para venda.
