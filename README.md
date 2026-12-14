# ys-s100l-case — gabinete para o amplificador YS-S100L (2.1)

Gabinete impresso em ABS para a placa **YS-S100L** (2 canais de 50 W + 100 W no
subwoofer, fonte 12 V), com 5 potenciômetros no painel da frente e tecla + XT60 +
3 conectores RCA na traseira. CAD paramétrico em OpenSCAD, STLs prontos para fatiar.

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

> **Versões:** este README descreve a **v1** (case fechada, substituída). A **v2**, em
> projeto, parte da placa medida e está em `docs/versoes.md`. Não misture as duas: a v2
> é 7 mm mais baixa e a frente não é retangular.

> **Conferir antes de imprimir**: (1) os **4 furos de fixação** estão em 5 mm de cada
> borda (`m2_pos`), valor provisório; (2) a placa está modelada como **95 × 71 × 25**
> (medida de bancada). A ficha do fabricante declara 95 × 88 × 25 — se a sua tiver
> mesmo 88 de profundidade, a cavidade de 83 não serve e a traseira cresce ~17 mm.

## Arquivos

| caminho | o que é |
|---|---|
| `openscad/amp-case.scad` | modelo paramétrico; `parte="corpo"` ou `parte="tampa"` |
| `models/corpo.stl`, `models/tampa.stl` | export atual (1 casca, watertight) |
| `docs/gabinete.md` | cotas, decisões de projeto, defeitos encontrados e correções |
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

## Verificações feitas no STL (não no olho)

- placa 95 × 71 × 25 amostrada em 87 685 pontos: **0 dentro** do corpo;
- torres meia-lua com topo em z = 13,7 nas quatro posições, simétricas;
- piloto M3 aberto no topo da torre (o corpo tem **1 casca**);
- recorte do XT60 e furos do painel confirmados por raycast pela parede traseira.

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
