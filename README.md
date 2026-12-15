# ys-s100l-case — gabinete para o amplificador YS-S100L (2.1)

Gabinete impresso em ABS para a placa **YS-S100L** (2 canais de 50 W + 100 W no
subwoofer, fonte 12 V), com 5 potenciômetros no painel da frente e tecla + XT60 +
3 conectores RCA na traseira. CAD paramétrico em OpenSCAD, STLs prontos para fatiar.

> **Este README descreve a v1** (case fechada, substituída em 13/12/2026). A
> **v2** é a versão atual: 6 peças, 115,05 × 89,0 × 35,0 mm, 8 parafusos M3
> (4 no topo + 4 na tampa frontal), knobs centrados, fechada em CAD em
> 15/12/2026. Cotas, medições e pendências da v2 estão em
> `docs/versoes.md`; a conferência reproduzível está em `docs/conferencia-pecas.md`.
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
| topo | tampa aparafusada com colmeia de ventilação (34 712 faces) |

**Fonte: 12 V.** 200 W / 12 V = 16,7 A — por isso a entrada é XT60 e não DC jack
(DC-022 comum é de 2–3 A). O LED da tecla KCD1 tem que ser a versão **12 V**.

> **Conferir antes de imprimir (v1):** (1) os **4 furos de fixação** estão em 5 mm de
> cada borda (`m2_pos`), valor provisório; (2) a placa está modelada como
> **95 × 71 × 25**. A ficha do fabricante declara 95 × 88 × 25; na v2 a placa foi
> medida em bancada (95,3 × 70,4 × 1,0) e a medida de 88 foi descartada.

## v2 (versão atual, 15/12/2026)

Corpo com a silhueta da frente em toda a profundidade, cortado em 6 peças com
folga de 0,15 mm: base, duas laterais, traseira (já com os recortes dos
conectores), tampa de cima e tampa frontal. 8 parafusos M3, rosca direto no ABS:
4 no topo (y 25/70) em buchas Ø7 das laterais e 4 na tampa frontal em (5,0 ; 12),
(5,0 ; 23) e espelhados em x 110,05, em buchas horizontais Ø5 das laterais
(furo Ø3,4 escareado Ø6 na tampa; M3×8); placa em 4 colunas Ø6,4 com piloto M2.
A frente cresceu 4,15 mm (PW 115,05) para os knobs ficarem centrados e a bucha
da direita caber; conectores traseiros centrados no painel (`TRAS_X`).
Grupo de knobs centrado, 5 furos Ø8,4, eixo em z 17,75; tampa 115,05 × 35,0 × 2,4.

| | |
|---|---|
| externo | 115,05 × 89,0 × 35,0 mm (cintura 30,2, pontas R17,5, parede 2,0) |
| interno | piso plano em z 6,4; vão de 104,65 em z 6,5; teto 30,6 na faixa da placa |
| placa | 95,3 × 70,4 × 1,0 (medida em bancada) + placota dos pots 95,3 × 23,3 × 1,0; x 11,95..107,25 (knobs centrados) |
| volume | 70,60 cm³ ≈ **73 g** em ABS (soma das 6 peças, medido) |
| frente | 5 furos Ø8,4, eixo em z 17,75, margens 12,60/12,60; tampa 115,05 × 35,0 × 2,4, presa por 4 M3 |
| traseira | KCD1 19 × 13, XT60 16,2 × 8,4 + 2 furos Ø2,7 a 20 mm, 3 RCA Ø8,2 — linha z 19,5 |

Peças e volumes medidos, correções de 14/12/2026 e pendências reais estão em
`docs/versoes.md`.

## Arquivos

| caminho | o que é |
|---|---|
| `openscad/case-v2.scad` | v2: corpo — checkboxes no Customizer do OpenSCAD (base, lado esq, lado dir, traseira, topo, frente) ou `-D _parte="base"` na linha de comando (`"montado"`, `"buchas"` além das 6) |
| `openscad/tampa-v2.scad` | v2: tampa frontal, 115,05 × 35,0 × 2,4, 5 furos Ø8,4 + 4 furos M3 Ø3,4 escareados |
| `openscad/perfil-v2.scad` | v2: contorno da frente compartilhado por todas as peças |
| `openscad/placa-referencia.scad` | v2: placa maior + placota dos pots com as cotas medidas (montagem em x 11,95; placa em y 13,5..83,9) |
| `openscad/amp-case.scad` | v1: modelo paramétrico; `parte="corpo"` ou `parte="tampa"` |
| `models/corpo.stl`, `models/tampa.stl` | v1: export (1 casca, watertight) |
| `models/v2/` | v2: 6 STLs finais no referencial do case (`base`, `lado_esq`, `lado_dir`, `traseira`, `tampa_topo`, `tampa`) — export de 15/12/2026 |
| `tools/conferir_pecas.py` | v2: exporta e confere as 6 peças (sobreposição, furos, placa, cunha do topo, overhang, 45°) e grava `docs/conferencia-pecas.md` |
| `tools/render_pecas.py` | v2: renderizador próprio (z-buffer) das vistas finais |
| `docs/conferencia-pecas.md` | v2: relatório medido dos 7 checks (15/12/2026) |
| `docs/versoes.md` | v1 → v2, conferência medida das 6 peças, fixação, correções de 14/12/2026 e pendências |
| `docs/gabinete.md` | v1: cotas, decisões de projeto, defeitos encontrados e correções |
| `docs/lista-compra.md` | conectores, preços e observações de montagem |
| `docs/BOM.md` | lista de material completa (impressas, ferragens, conectores, cabos) com links e total |
| `docs/referencia-design.jpg` | render de outro amplificador, guardado **só como linguagem visual** — as cotas da imagem não são medida |
| `docs/referencia-design-painel.jpg` | painel escovado + tampa de madeira de outro amplificador, também só linguagem visual (sem cotas na imagem) |
| `renders/` | vistas geradas por renderizador próprio (z-buffer, sem OpenGL) |
| `src/` | case de referência do guppyk2 (thing:4743037), medido, só como linguagem |

## Exportar

```sh
openscad -D parte='"corpo"' --export-format binstl -o corpo.stl openscad/amp-case.scad
openscad -D parte='"tampa"' --export-format binstl -o tampa.stl openscad/amp-case.scad
```

Cada peça leva ~2 min no export (o `$fn=72` e a colmeia da tampa dominam o tempo).

v2 (as 5 peças de `case-v2.scad` e a tampa frontal):

```sh
for p in base lado_esq lado_dir traseira tampa_topo; do
  openscad -D "_parte=\"$p\"" --export-format binstl -o "$p.stl" openscad/case-v2.scad
done
openscad --export-format binstl -o tampa-frontal.stl openscad/tampa-v2.scad
```

## Verificações feitas no STL (não no olho)

v1:

- placa 95 × 71 × 25 amostrada em 87 685 pontos: **0 dentro** do corpo;
- torres meia-lua com topo em z = 13,7 nas quatro posições, simétricas;
- piloto M3 aberto no topo da torre (o corpo tem **1 casca**);
- recorte do XT60 e furos do painel confirmados por raycast pela parede traseira.

v2 (15/12/2026, `docs/conferencia-pecas.md`):

- 6 peças, cada uma com **1 corpo** e watertight; volumes de 4 570,38 a
  29 687,13 mm³, total **70 598 mm³** (70,60 cm³);
- sobreposição entre peças: **0,000 mm³** (grade de 0,3 mm e vértices a mais de
  0,05 mm da superfície);
- placa de referência: **0,000 mm³** dentro das peças; borda da placota no
  canal do piso (z 6,10; canal 5,70..6,71);
- 8 furos M3 (4 topo + 4 frente) alinhados às buchas (δ ≤ 0,025 mm), passantes,
  pilotos cegos (topo 6,4 mm com 1,6 mm de fundo; frente 6,0 mm com 1,1 mm);
- 4 M3 do topo em x 17,5 (alto do domo): a tampa tem por baixo um **cilindro
  Ø8,4** (de z 26 até a casca, sem nada acima do domo) com **contrabaixo Ø6,0**
  de fundo em z 31,9; por fora a superfície é o domo liso, só a boca do furo
  Ø6,0 — a cabeça panela DIN 7985 (Ø5,6 × 1,8) fica escondida, **1,06 mm abaixo
  da borda do furo** (34,73). Na lateral, a bucha é o fim de uma **cunha única**
  (bloco de 8,4 mm em y, o mesmo contorno do cilindro da tampa, de x 3,4 a
  21,7, topo em z 26) com base a 45° e o piloto Ø2,6 furado nela — sem cilindro
  separado;
- base da bucha de topo a **45,00°** (plano por z 18,0 no eixo; topo 26,00);
- recortes da traseira medidos por raio: KCD 19,0 × 13,0; XT60 16,2 × 8,4;
  furos Ø2,70 a 20 mm; 3 RCA Ø8,19;
- faces voltadas para baixo > 45°: 31 603 mm² nas 6 peças (suporte a avaliar na
  impressão; a tampa frontal é toda assento; a base dos cilindros do topo fica
  no plano z=26, então conta como assento).

## Gerar peças no OpenSCAD (checkboxes do Customizer)

Abra `openscad/case-v2.scad` no OpenSCAD. No painel **Customizer** (Window >
Customizer) aparece a seção **Peças a gerar** com seis checkboxes:

- **Base** — piso + 4 colunas
- **Lado esquerdo** — parede da ponta esquerda
- **Lado direito** — parede da ponta direita
- **Traseira** — painel com os recortes dos conectores
- **Topo** — tampa de cima com os 4 furos M3
- **Frente** — tampa frontal, já na posição montada

E, na seção **Placa do YS-S100L (referência)** logo abaixo, o checkbox:

- **Placa do YS-S100L** (`mostrar_placa`, vem **desmarcado**) — placa maior +
  placota dos pots + potenciômetros (o fantasma do `placa-referencia.scad`),
  colocados atrás da frente na posição da montagem: x `MONT_X`, y 2,4 (face da
  placota atrás da tampa) e z 6,4 (piso interno). Marque junto com as peças
  para ver como a PCB fica dentro da case; desmarque antes de exportar STL de
  peça para imprimir (a placa é referência, não peça). No preview ela sai
  **verde** (`color([0.10, 0.42, 0.22])`), destacada da case.

Marque o que quiser ver/exportar: cada peça entra na posição do case, então
dá para conferir várias juntas (com as folgas de 0,15) ou isolar uma só
(marcando apenas ela) e exportar o STL. F5 = pré-visualização, F6 = render
completo; "Export as STL" grava a geometria visível. A tampa-frontal sozinha,
na orientação de impressão (deitada), continua sendo o `openscad/tampa-v2.scad`.
Os demais parâmetros ficam na seção `[Hidden]` e não poluem o Customizer.

Pela linha de comando continua igual, só o nome mudou para `_parte`:

    openscad -D '_parte="base"' -o base.stl openscad/case-v2.scad

(`"base"`, `"lado_esq"`, `"lado_dir"`, `"traseira"`, `"tampa_topo"`, `"tampa"`,
`"montado"`, `"buchas"`, `"nenhum"`.)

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
