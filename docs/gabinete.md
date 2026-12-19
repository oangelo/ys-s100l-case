# Gabinete do amplificador YS-S100L — v1 paramétrica

Modelo novo em OpenSCAD, com a mesma linguagem do case guppyk2 (thing:4743037,
CC BY-NC, medido e usado só como referência de forma): caixa de cantos
arredondados, tampa parafusada e nervuras no topo. O envelope é o da placa do
Angelo, não o do autor.

## Arquivos

| arquivo | o que é |
|---|---|
| `openscad/amp-case.scad` | modelo paramétrico (`parte = corpo / tampa / montado`) |
| ~~`models/corpo.stl`~~ | 108,5 × 89,0 × 29,8 — 54,9 cm³ (57 g ABS) — **removido do repo em 19/12/2026** (v1 superada pela v2; reexportar do `amp-case.scad`) |
| ~~`models/tampa.stl`~~ | 108,5 × 89,0 × 2,6 — 18,7 cm³ (19 g ABS) — **removido do repo em 19/12/2026** |
| total | 73,6 cm³ — ~77 g em ABS |
| `renders/*.png` | iso frente, iso traseira, corpo translúcido com a placa |

## Cotas fechadas na bancada

- placa 95,0 × 71,0; eixo dos pots a **13,7** do piso interno (= 1,2 + 25/2)
- pilha: `1,2 + 25,0 + 1,2 = 27,4` — placa centrada, 1,2 mm acima do dissipador
- centros dos pots, da borda esquerda da placa: **12,0 / 32,0 / 50,0 / 68,5 / 86,3**
  (passos 20,0 / 18,0 / 18,5 / 17,8; grupo fora de centro: 9,0 à esquerda, 5,7 à direita)
- grupo de pots conferido contra as leituras 26 / 44 / 62,5 / 80,3 — fecha

## Fixação da placa na base — 4 postes M2 (12/12/2026)

Igual ao case de referência (medido no STL do guppyk2): quatro postes no piso,
placa apoiada neles, parafuso autoatarraxante entrando por cima.

**A referência, medida**: postes Ø6,4 com topo em z = 5,0 (piso interno em 2,0) e
furo cego Ø2,0 com **3,0 mm** de profundidade.

**Nossa peça**: postes **Ø6,4 × 4,0** com piloto **Ø1,9 × 3,5** (0,5 mm acima do
piso). Parafuso M2×8 por cima, pela placa. Posições `m2_pos` = 5 mm de cada borda —
**provisório, medir os 4 furos da placa**.

Os batentes laterais de 0,4 mm e as duas ripas de apoio **saíram**: existiam para
posicionar uma placa que só era apoiada. Com a placa parafusada nos 4 postes,
sobravam como duas lâminas de 26 mm paralelas às paredes, sem função.

Consequência geométrica: a placa não podia ficar a 1,2 mm do piso (daria 1,2 mm de
rosca, 40% da referência). Subiu para **elev = 4,0**, e com isso:

| | antes | agora |
|---|---|---|
| altura interna | 27,4 | **30,2** |
| altura externa (corpo + tampa) | 32,4 | **35,2** |
| eixo dos pots | 13,7 | **16,5** (= elev + 25/2) |
| corpo | 54,69 cm³ | 56,03 cm³ |
| tampa | 18,85 cm³ | 18,66 cm³ (sem as almofadas) |

Os 4 parafusos M3 da tampa não precisam de coluna até o piso: o boss é **curto no
topo**, de 18,7 a 30,2 (11,5 mm), e é um **cilindro inteiro com o pé cortado em
rampa de 45°** até a parede (desce de 18,7 na face externa a 15,45 no plano da
parede). Não há cunha separada: o reforço é o próprio cilindro. Parafuso **M3×10** — 2,6 na tampa e
7,4 no boss, com piloto Ø2,5 × 11 aberto no topo (de 19,2 a 30,2). Sobra vão livre
embaixo, o que tira 1,1 cm³ de plástico e encurta o parafuso.

Histórico do defeito (12/12): a torre estava amarrada ao eixo dos pots (13,7 → 16,5),
13,7 mm abaixo da tampa, e o piloto ia de −0,5 a 11 — o parafuso atravessava ar e
batia em topo maciço, sem furo visível. Cota de boss de tampa segue `alt_int`.

**Prova medida**: 0 pontos da placa dentro do corpo (157.975 amostras);
poste com topo em 4,0 fora do furo e fundo do furo em 0,5; os 5 furos do painel
frontal e o recorte do XT60 passam na cota nova.

## v3.1 — correção dos pilares (12/12/2026)

**Defeito**: a cavidade era 95,9 de largura para uma placa de 95. As torres cresciam
da parede "para dentro", mas 2,05 mm delas ficavam para dentro do corte da cavidade
→ eram **removidas** pelo próprio `difference`. O que sobrava era só espessura de
parede, e o piloto M3 de Ø2,5 abria num paredão de 3 mm (0,55 de material por fora).
No STL o pilar não existia: o furo de 2,05 mm de folga era invisível na imagem.

**Correção**: o berço tem **3,75 mm de folga em cada lado** (cavidade 102,5), as torres
ficam centradas na face interna da parede (protusão 3,25) e a placa assenta em
x = 3,75, apoiada em batentes de 0,4 mm. A cavidade é cortada **antes** de somar as
torres, senão voltam a sumir.

**Prova medida no STL**: 1 casca (o piloto do M3 agora abre no topo da torre — antes era cavidade fechada); nenhum ponto da placa (95 × 71 × 25 em elev=1,2) cai dentro
do corpo; topo da torre em z = 13,7 nas quatro posições (y = 15 e 56, nas duas
paredes); parede cheia onde não há furo. Peça: **108,5 × 89,0 × 32,4**, 54,9 + 18,7 cm³.

Custo: +2,85 mm de largura em relação à v3 (101,9 → 108,5). Alternativa que mantém
a largura: os dois parafusos da direita vão para a galeria traseira (y = 77).

## Decisões de projeto — v3 (12/12/2026)

- **traseira fechada**, painel liso. Atrás da placa há uma **galeria de fiação de 12 mm**:
  a cavidade vai de 71 para **83 mm** e a parede traseira fica em y = 83..86. Sem ela
  não há como fechar: os bornes da própria placa passam do bordo em ~8 mm.
- **painel traseiro em uma linha só, z = 19,5** (acima dos bornes da placa, que vão
  até ~12 mm), medidas a partir da borda esquerda da placa: tecla **KCD1** 19 × 13 em
  x = 6..25 · **XT60E-M** recorte 16,2 × 8,4 centrado em x = 38,1, furos Ø2,7 a
  20 mm (x = 28,1 e 48,1) · **3 RCA** Ø8,2 em x = 55 / 70 / 85 (L, R e sub).
- **RCA no lugar de banana** (decidido 12/12): cada caixa leva dois fios, então o
  conector tem de ser de dois polos; um RCA por caixa resolve em um furo só e
  mantém a fileira única. Ressalva elétrica: RCA de painel comum é 2–3 A e o sub de
  100 W em 4 Ω puxa **5 A** — usar jack de corpo metálico banhado a ouro e cabo
  curto; em volume máximo contínuo o jack é o ponto fraco do conjunto. Furo
  modelado em Ø8,2 (rosca M8); se o jack comprado for M9,5, trocar `rca_f`.
- fonte **12 V** (decidida 12/12) → LED do KCD1 na versão 12 V; 200 W/12 V = 16,7 A,
  que é justamente o motivo do XT60 no lugar do DC jack.
- os conectores de painel entram ~8 mm sobre a placa, acima de 15 mm de altura —
  se houver componente alto nessa faixa, aumentar `galeria`.
- tampa **lisa** com ventilação em colmeia (Ø5, passo 7,6, aro 6 mm, chanfro de 1,2).
- peça: **108,5 × 89,0 × 35,2** com a tampa.

## Decisões de projeto — v2 (superadas)

- **torre de parafuso dentro da caixa**: as 4 torres crescem da parede lateral para
  dentro, meia-lua Ø6,5, e param na altura do eixo dos knobs (13,7) — "não precisa
  vir do final até em cima". Sob a placa vira boss cheio (Ø6,5), acima vira meia-lua
  de 3,25 mm contra a parede, passando à direita (e à esquerda) da placa. A lateral
  externa fica **lisa**; a tampa acompanha com a mesma planta.
- peça: **101,9 × 77,9 × 32,4**; 43,3 cm³ no corpo + 19,8 na tampa = **~65 g em ABS**.
- piloto M3 Ø2,5 × 8,6 acima do piso (rosca no plástico, sem inserto).
- **traseira**: janela da placa (provisório) + **GX12 Ø12,2** da fonte em x=87, z=18
  + **4 bananas Ø8,2** em passo 14 a z=6. Lista de compra em `docs/lista-compra.md`.
- o botão **não** foi recortado: a posição externa não tem espaço útil na parede
  (nervuras a 7,6/19,8 e batente a 71,9). Segue como pendência de layout.

## Decisões de projeto — v1 (superadas)

- cavidade 95,9 × 71,9: 0,9 mm de folga atrás/direita, tomada por dois batentes
  de 0,9 mm. A placa encosta na parede frontal e na esquerda — é dessas duas faces
  que saem os furos, então a folga não pode ficar do lado do datum.
- 4 parafusos M3 roscando no plástico (piloto Ø2,5 × 10). Na v1 os boss ficavam do
  lado de fora das paredes (lóbulos no contorno) porque não há material dentro da
  cavidade; a v2 resolveu com a torre interna meia-lua.
- tampa plana com 1,2 mm de folga sobre o dissipador, 4 furos escareados e
  nervuras de 2,4 mm no topo (a folga é para o dissipador, as nervuras sobem).

## Pendências antes de fatiar

1. **Ø da rosca do pot (A)** — `furo_d = 8,4` assume busto M8. Se A = 7,0, usar 7,4.
2. **Janela traseira** `[6, 78, 1, 13,2]` e **botão** em x = 87, z = 20,2 são
   provisórios: a posição do DC jack e dos terminais da placa não foi medida.
3. **Botão**: com 27,4 de altura interna só cabe Ø10,2 (1,9 mm de parede acima e
   abaixo). Para Ø16 o envelope sobe ~4 mm.

## Licença

Derivado de thing:4743037 (guppyk2, CC BY-NC). Uso pessoal, com crédito, sem venda.
