# Conferência das peças v2 — medidas

Gerado por `tools/conferir_pecas.py` em 15/12/2026 12:10 (relógio da máquina).

Peças: STLs de `models/v2/` (reaproveitados, --sem-exportar). Placa de referência: exportada de `openscad/placa-referencia.scad` com `montagem_x=11,950`.

Tudo abaixo é medido nos STL (raio / amostragem), não copiado do `.scad`. As cotas nominais aparecem só para comparar. Nenhum `.scad` foi alterado.

## Quadro dos 7 checks

| # | check | medido | estado |
|---|---|---|---|
| 1 | peças: watertight, corpos, volume, bbox | 6/6 watertight, 6/6 com 1 corpo; soma 70.597,91 mm³ | **OK** |
| 2 | sobreposição par a par | máx 0,000 mm³ em 15 pares (grade 0,3 mm) | **OK** |
| 3 | alinhamento dos 8 eixos M3 (4 topo + 4 frente) | δ máx 0,025 mm; 8/8 passantes até o fundo cego | **OK** |
| 4 | placa de referência / canal do piso | placa × peças 0,000 mm³; canal: 0/5832 pontos; placota em z 6,10 (canal de 5,70..6,71) | **OK** |
| 5 | cunha do topo (face reta → furo) | cunha 8,40..8,40 mm em y e sólido 12,80..12,80 mm contínuo da face até o furo | **OK** |
| 6 | faces para baixo > 45° | 31.603 mm² nas 6 peças; ver seção 6 | **INFO** |
| 7 | base a 45° da bucha de topo | 45,0°; z mín 16,90; topo 26,00 | **OK** |

## 1. Peças: watertight, corpos, volume, bbox

| peça | watertight | corpos | volume (mm³) | bbox mín | bbox máx | dim (mm) | faces |
|---|---|---|---|---|---|---|---|
| `base` | sim | 1 | 29.687,13 | (3,97; 2,40; 0,00) | (111,08; 89,00; 10,40) | (107,11; 86,60; 10,40) | 3916 |
| `lado_esq` | sim | 1 | 7.214,03 | (0,00; 2,40; 6,40) | (21,70; 86,85; 26,00) | (21,70; 84,45; 19,60) | 5640 |
| `lado_dir` | sim | 1 | 7.213,97 | (93,35; 2,40; 6,40) | (115,05; 86,85; 26,00) | (21,70; 84,45; 19,60) | 5640 |
| `traseira` | sim | 1 | 4.964,93 | (0,00; 87,00; 6,40) | (115,05; 89,00; 35,00) | (115,05; 2,00; 28,60) | 3330 |
| `tampa_topo` | sim | 1 | 14.338,22 | (2,20; 2,55; 26,00) | (112,85; 87,00; 35,00) | (110,64; 84,45; 9,00) | 5412 |
| `tampa` | sim | 1 | 7.179,64 | (0,00; 0,00; 0,00) | (115,05; 2,40; 35,00) | (115,05; 2,40; 35,00) | 11884 |
| **soma** | | | **70.597,91** | | | | |

Referencial do case: y=0 na face externa da frente, z=0 no ponto mais baixo; a tampa já está no referencial do case (transformada).

## 2. Sobreposição par a par na montagem

Grade de 0,3 mm dentro do bbox comum aos dois, mais o teste de vértices de um dentro do outro (a mais de 0,05 mm da superfície; contato coplanar não conta). Volume estimado = nº de pontos × passo³.

| par | bbox comum | pontos | vol. est. (mm³) | bbox residual | vért. A∈B / B∈A | conclusão |
|---|---|---|---|---|---|---|
| base × lado_esq | (4,0; 2,4; 6,4) → (21,7; 86,8; 10,4) | 0/215527 | 0,000 | — | 0 / 0 | sem sobreposição |
| base × lado_dir | (93,3; 2,4; 6,4) → (111,1; 86,8; 10,4) | 0/215527 | 0,000 | — | 0 / 0 | sem sobreposição |
| base × traseira | (4,0; 87,0; 6,4) → (111,1; 89,0; 10,4) | 0/32487 | 0,000 | — | 0 / 0 | sem sobreposição |
| base × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| base × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_esq × lado_dir | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_esq × traseira | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_esq × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_esq × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_dir × traseira | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_dir × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| lado_dir × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| traseira × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| traseira × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| tampa_topo × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |

Maior sobreposição medida: **0,000 mm³** (limite de detecção da grade: um ponto = 0,027 mm³). Nenhum par tem face compartilhada coplana gerando resíduo: onde os bboxes se tocam a 0 mm, a grade é vazia.

### 2b. Folgas nas juntas (sobreposição 0 não diz se encosta)

| junta | z da base | z da outra peça | folga (mm) |
|---|---|---|---|
| base ↔ lado_esq | 6,40 | 6,40 | **0,00** |
| base ↔ lado_dir | 6,40 | 6,40 | **0,00** |
| base ↔ traseira | 6,40 | 6,40 | **0,00** |

## 3. Alinhamento dos 8 eixos M3 (4 no topo + 4 na frente)

Medido por raio: furo da tampa (largura e centro da corda) e furo da bucha por 720 raios radiais (diâmetro inscrito/circunscrito e centroide). δ = centro do furo da tampa − centro do furo da bucha.

### 3a. Topo (furo Ø3,4 da tampa de cima × bucha vertical da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | contrabaixo: boca Ø × fundo z / borda z (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| topo (17,50; 25,00) | 3,35 / 3,40 | (17,53; 25,00) | 6,00 × 31,87 / 34,73 | 2,594 / 2,600 | (17,50; 25,00) | 0,025 | sim | 18,00 / 1,60 |
| topo (17,50; 70,00) | 3,35 / 3,30 | (17,53; 70,00) | 6,00 × 31,87 / 34,73 | 2,594 / 2,600 | (17,50; 70,00) | 0,025 | sim | 18,00 / 1,60 |
| topo (97,55; 25,00) | 3,40 / 3,40 | (97,55; 25,00) | 6,00 × 31,90 / 34,73 | 2,594 / 2,600 | (97,55; 25,00) | 0,000 | sim | 18,00 / 1,60 |
| topo (97,55; 70,00) | 3,40 / 3,30 | (97,55; 70,00) | 6,00 × 31,90 / 34,73 | 2,594 / 2,600 | (97,55; 70,00) | 0,000 | sim | 18,00 / 1,60 |

### 3b. Frente (furo Ø3,4 escareado da tampa × bucha horizontal da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | escareado boca / prof. (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| frente (5,00; 12,00) | 3,40 / 3,40 | (5,00; 12,00) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 12,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (5,00; 23,00) | 3,40 / 3,40 | (5,00; 23,00) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 23,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (110,05; 12,00) | 3,40 / 3,40 | (110,05; 12,00) | 5,89 / 1,25 | 2,594 / 2,601 | (110,05; 12,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (110,05; 23,00) | 3,40 / 3,40 | (110,05; 23,00) | 5,89 / 1,25 | 2,594 / 2,601 | (110,05; 23,00) | 0,000 | sim | 8,30 / 1,10 |

- A tampa frontal é presa por 4 M3 (rosca direto no ABS) em (5,0 ; 12), (5,0 ; 23), (110,05 ; 12) e (110,05 ; 23): bucha horizontal Ø5 na lateral (y 2,4..9,4), piloto Ø2,6 cego com fundo em y=8,3 (1,1 mm de parede), escareado 90° Ø6 na face externa.
- No topo, cada M3 de cabeça panela (DIN 7985, Ø5,6 × 1,8) entra pela boca do furo Ø6,0 (o domo em torno dela vai de z 34,76 a 35,0) e assenta no contrabaixo Ø6,0 × fundo em z 31,9 dentro do cilindro Ø8,4, que fica só por baixo da tampa (de z=26 até a casca; o domo por fora é liso, sem nada acima). A cabeça (até z 33,7) fica escondida, abaixo da borda do furo. O furo Ø3,4 segue passante até a boca da bucha em z=26 e o fundo cego da bucha está em z=19,6 (parede 1,6); o M3×10 engata 4,1 mm no piloto.

## 4. Placa de referência dentro do case

Referencial do arquivo: `z = 0` é o **piso interno** da caixa e `y = 0` é a face frontal da placota, que encosta na tampa. No case, `y + 2,4` e `z + 6,4` (= FL, o piso interno da v2 atual). A montagem em `z + 2,4` é a da v2 antiga (piso em 2,4) e foi medida como contraprova no fim desta seção.

| sólido | watertight | volume (mm³) | bbox (case) |
|---|---|---|---|
| ref_placa | sim | 6.696,57 | (11,95; 13,50; 10,40) → (107,25; 83,90; 11,40) |
| ref_placota | sim | 2.028,38 | (11,95; 2,40; 6,10) → (107,25; 3,40; 29,40) |
| ref_pots | sim | 5.955,61 | (15,35; -4,60; 12,75) → (100,95; 12,90; 22,75) |

| sólido da placa × peça | pontos do sólido na peça | vol. est. (mm³) | bbox residual | vért. | conclusão |
|---|---|---|---|---|---|
| placa × lado_esq | 0/5592 | 0,000 | — | 0 / 0 | sem sobreposição |
| placa × lado_dir | 0/7844 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × base | 0/3438 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × lado_esq | 0/1306 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × lado_dir | 0/1946 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × tampa_topo | 0/2674 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × tampa | 0/0 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × lado_esq | 0/5188 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × lado_dir | 0/5944 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × tampa | 0/3042 | 0,000 | — | 0 / 0 | sem sobreposição |

Total de sobreposição placa × peças: **0,000 mm³**.

### 4b. Canal do piso da base para a borda inferior da placota

- Caixa do canal no `.scad`: x 10,95..108,25, y 2,40..4,10, z 5,70..6,71 (1,7 × 0,7 de seção).
- Pontos dessa caixa dentro do material da base: **0** de 5832 amostrados → canal vazio, como previsto.
- Piso da base medido em (x=50; y=50): z = **6,40** (nominal 6,40).
- Borda inferior da placota: z = **6,10** → fica **-0,30 mm** em relação ao piso (dentro do canal de 5,70..6,71).

## 5. Cunha do topo (bucha presa à parede)

A bucha Ø do topo fica em x=17,5 (no alto do domo), longe da face reta x=3,4: é o fim de uma cunha única, bloco de 8,4 mm em y (o mesmo contorno do cilindro Ø8,4 da tampa) com topo plano em z=26 e base num único plano a 45° que passa pelo eixo em z=18 (sem degrau). O piloto Ø2,6 é furado nela. Medido: sólido contínuo da face até o furo (ao longo de x, z=22); largura (y) da cunha 4 mm antes do eixo; piloto Ø2,6.

| lateral | eixo | face reta x | sólido face→furo (mm) | contínuo | cunha: largura y (mm) | bucha Øinsc/Øcirc |
|---|---|---|---|---|---|---|
| lado_esq | topo y=25,0 | 3,40 (nom. 3,40) | 12,800 | sim | 8,40 | 2,59/2,60 |
| lado_esq | topo y=70,0 | 3,40 (nom. 3,40) | 12,800 | sim | 8,40 | 2,59/2,60 |
| lado_dir | topo y=25,0 | 111,65 (nom. 111,65) | 12,800 | sim | 8,40 | 2,59/2,60 |
| lado_dir | topo y=70,0 | 111,65 (nom. 111,65) | 12,800 | sim | 8,40 | 2,59/2,60 |

A cunha vai de x=3,4 até x=21,7 (ponta arredondada Ø8,4 em x=17,5); a face inferior é um plano a 45°, z = 18,0 + x − 17,5, da ponta até z=12,4 (x=11,9) e daí um trecho horizontal em z=12,4 até a face reta (1,0 acima do topo da placa; no lado direito a placa encostaria no plano). Sem degrau: o fundo é contínuo.

## 6. Faces voltadas para baixo com inclinação > 45° (suporte)

Critério: normal com n_z < −cos45° (0,7071). Separado em: **assento** (horizontal no z mínimo da peça, apoio na mesa), **teto** (horizontal acima do z mínimo, precisa de suporte) e **inclinada** (45°..90°). A tampa está no referencial em que é impressa (deitada, como modelada).

| peça | área >45° (mm²) | assento (mm²) | teto horizontal (mm²) | inclinada (mm²) | ângulo incl. | z da incl. | contato mesa (mm²) |
|---|---|---|---|---|---|---|---|
| base | 17.840,8 | 794,2 | 10.073,1 | 6.973,4 | 45,7°..87,4° | 0,0..5,0 | 873,6 |
| lado_esq | 555,8 | 111,5 | 143,0 | 301,3 | 48,7°..86,3° | 9,5..24,3 | 116,3 |
| lado_dir | 555,8 | 111,6 | 143,0 | 301,3 | 45,1°..86,3° | 9,5..24,3 | 116,3 |
| traseira | 331,7 | 214,2 | 70,4 | 47,1 | 48,7°..86,3° | 20,5..23,6 | 214,4 |
| tampa_topo | 9.136,7 | 379,8 | 1.471,8 | 7.285,1 | 45,7°..87,4° | 29,3..34,0 | 391,7 |
| tampa | 3.182,1 | 3.182,1 | 0,0 | 0,0 | — | — | 3.182,1 |

## 7. Base a 45° das buchas de topo

Raio para cima em x de 16,4 a 20,4 (21 pontos), à frente e atrás do eixo, achando a superfície inferior da bucha; reta ajustada em z contra a distância u à face reta.

| lateral | y | inclinação | z na face reta (u=0) | z mín. medido | desvio da reta | topo |
|---|---|---|---|---|---|---|
| lado_esq | 25,0 | 45,00° (dz/du=1,000) | 3,90 | 16,90 | 0,000 | 26,00 |
| lado_esq | 70,0 | 45,00° (dz/du=1,000) | 3,90 | 16,90 | 0,000 | 26,00 |
| lado_dir | 25,0 | 45,00° (dz/du=1,000) | 3,90 | 16,90 | 0,000 | 26,00 |
| lado_dir | 70,0 | 45,00° (dz/du=1,000) | 3,90 | 16,90 | 0,000 | 26,00 |

A base é um plano inclinado (não um disco horizontal): dz/du = 1,000 e o desvio máximo dos pontos à reta é de centésimos de mm. O plano passa pelo eixo em z=18,0 (x=17,5); prolongado até a face reta em x=3,4 daria z=3,9. A face superior da bucha fica no z=26,00 do topo.

## 8. STLs finais em `models/v2/`

| arquivo | faces | bytes | md5 |
|---|---|---|---|
| `base.stl` | 3916 | 195884 | `277ff271763d8fb04739da0d4983d51a` |
| `lado_esq.stl` | 5640 | 282084 | `812c2fde910544ad17a174caf315d30f` |
| `lado_dir.stl` | 5640 | 282084 | `13be49b27148db2491bee27bbce3c388` |
| `traseira.stl` | 3330 | 166584 | `e15432442ecb68ba5ccd6f7d988acca8` |
| `tampa_topo.stl` | 5412 | 270684 | `0e3107b7dff26d5b513cebdaf36a4fff` |
| `tampa.stl` | 11884 | 594284 | `309076bd8af20ec6c604dd39c7f119f1` |
| **total** | | **1791604** | |

Todos no referencial do case (a tampa é a única transformada: x,y_t,z_t → x,z_t,y_t, com inversão de faces). Formato STL binário.

## 9. Achados fora dos 7 checks (medidos)

- referencial da placa: em z+2,4 (v2 antiga, piso em 2,4) a placa atravessa 473,0 mm³ (placa×base 98,2 mm³, placota×base 165,0 mm³, pots×tampa 209,8 mm³) — por isso a conferência usa z+6,4 (= FL, `z=0` = piso interno, como diz o cabeçalho do placa-referencia.scad). Os dois referenciais foram medidos; o de +2,4 não fecha também com os furos dos knobs (eixo do pot em z=13,75 em vez de 17,75).
- juntas: a base termina em z=6,40 e as laterais/traseira começam em z=6,40 → folga de 0,00..0,00 mm na volta toda (contato de assento, sem sobreposição).
- colunas da placa: z 0,33..6,50 (entram 1,0 mm no piso de 1,80 mm); as 4 são aparadas pelo contorno interno para não encostarem na parede curva das pontas.
- tampa de cima: furo Ø3,4 medido 3,30..3,40 (em y; em x a fatia de casca em z=30 tem 1,5 mm e o furo a atravessa inteira); bucha Ø2,60 circunscrito; contrabaixo Ø6,00..6,00 com fundo em z 31,87..31,90 (nominal 6,0 em z 31,9); borda do furo em z 34,73..34,73 (cabeça 1,8 fica 1,06 mm abaixo); topo da tampa em z 35,00 = nominal 35,0 (nada acima do domo).
- faces de assento (horizontais no z mínimo de cada peça): base z=0,00 (794 mm²); lado_esq z=6,40 (112 mm²); lado_dir z=6,40 (112 mm²); traseira z=6,40 (214 mm²); tampa_topo z=26,00 (380 mm²); tampa z=0,00 (3.182 mm²).

## 10. Falhas e atenções (sem alterar o `.scad`)

- nenhuma.

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pecas.py
```

OpenSCAD: `/opt/data/workspace/.scratch/squashfs-root/AppRun` (sem X: o AppImage exporta STL em modo texto). O script ainda aceita `--sem-exportar` (reaproveita `models/v2/*.stl`) e `--so-relatorio` (mede tudo, não reescreve os STLs finais).

