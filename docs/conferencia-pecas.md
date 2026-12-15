# Conferência das peças v2 — medidas

Gerado por `tools/conferir_pecas.py` em 15/12/2026 06:33 (relógio da máquina).

Peças: STLs exportados agora do OpenSCAD: base (5,9 s), lado_esq (30,3 s), lado_dir (31,1 s), traseira (35,5 s), tampa_topo (33,7 s), tampa (23,6 s). Placa de referência: exportada de `openscad/placa-referencia.scad` com `montagem_x=7,800`.

Tudo abaixo é medido nos STL (raio / amostragem), não copiado do `.scad`. As cotas nominais aparecem só para comparar. Nenhum `.scad` foi alterado.

## Quadro dos 7 checks

| # | check | medido | estado |
|---|---|---|---|
| 1 | peças: watertight, corpos, volume, bbox | 6/6 watertight, 6/6 com 1 corpo; soma 61.885,27 mm³ | **OK** |
| 2 | sobreposição par a par | máx 0,000 mm³ em 15 pares (grade 0,3 mm) | **OK** |
| 3 | alinhamento dos 8 eixos M3 (4 topo + 4 frente) | δ máx 0,025 mm; 8/8 passantes até o fundo cego | **OK** |
| 4 | placa de referência / canal do piso | placa × peças 0,000 mm³; canal: 0/5832 pontos; placota em z 6,10 (canal de 5,70..6,71) | **OK** |
| 5 | pad da bucha (face reta → furo) | avanço do pad 1,60 mm e sólido 1,80..1,80 mm contínuo (0,40 mm antes) | **OK** |
| 6 | faces para baixo > 45° | 30.225 mm² nas 6 peças; ver seção 6 | **INFO** |
| 7 | base a 45° da bucha de topo | 45,0°; z mín 16,90; topo 26,00 | **OK** |

## 1. Peças: watertight, corpos, volume, bbox

| peça | watertight | corpos | volume (mm³) | bbox mín | bbox máx | dim (mm) | faces |
|---|---|---|---|---|---|---|---|
| `base` | sim | 1 | 28.485,38 | (3,97; 2,40; 0,00) | (106,93; 89,00; 10,40) | (102,96; 86,60; 10,40) | 3912 |
| `lado_esq` | sim | 1 | 4.570,42 | (0,00; 2,40; 6,40) | (10,00; 86,85; 26,00) | (10,00; 84,45; 19,60) | 5744 |
| `lado_dir` | sim | 1 | 4.570,38 | (100,90; 2,40; 6,40) | (110,90; 86,85; 26,00) | (10,00; 84,45; 19,60) | 5744 |
| `traseira` | sim | 1 | 4.737,51 | (0,00; 87,00; 6,40) | (110,90; 89,00; 35,00) | (110,90; 2,00; 28,60) | 3328 |
| `tampa_topo` | sim | 1 | 12.572,65 | (2,20; 2,55; 26,00) | (108,69; 87,00; 35,00) | (106,49; 84,45; 9,00) | 3660 |
| `tampa` | sim | 1 | 6.948,92 | (0,00; 0,00; 0,00) | (110,90; 2,40; 35,00) | (110,90; 2,40; 35,00) | 11788 |
| **soma** | | | **61.885,27** | | | | |

Referencial do case: y=0 na face externa da frente, z=0 no ponto mais baixo; a tampa já está no referencial do case (transformada).

## 2. Sobreposição par a par na montagem

Grade de 0,3 mm dentro do bbox comum aos dois, mais o teste de vértices de um dentro do outro (a mais de 0,05 mm da superfície; contato coplanar não conta). Volume estimado = nº de pontos × passo³.

| par | bbox comum | pontos | vol. est. (mm³) | bbox residual | vért. A∈B / B∈A | conclusão |
|---|---|---|---|---|---|---|
| base × lado_esq | (4,0; 2,4; 6,4) → (10,0; 86,8; 10,4) | 0/73060 | 0,000 | — | 0 / 0 | sem sobreposição |
| base × lado_dir | (100,9; 2,4; 6,4) → (106,9; 86,8; 10,4) | 0/73060 | 0,000 | — | 0 / 0 | sem sobreposição |
| base × traseira | (4,0; 87,0; 6,4) → (106,9; 89,0; 10,4) | 0/31213 | 0,000 | — | 0 / 0 | sem sobreposição |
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

| eixo | furo tampa Øx / Øz (mm) | centro tampa | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|
| topo (6,50; 25,00) | 3,30 / 3,30 | (6,50; 25,00) | 2,594 / 2,600 | (6,50; 25,00) | 0,000 | sim | 18,00 / 1,60 |
| topo (6,50; 70,00) | 3,30 / 3,35 | (6,50; 69,97) | 2,594 / 2,600 | (6,50; 70,00) | 0,025 | sim | 18,00 / 1,60 |
| topo (104,40; 25,00) | 3,35 / 3,30 | (104,42; 25,00) | 2,594 / 2,601 | (104,40; 25,00) | 0,025 | sim | 18,00 / 1,60 |
| topo (104,40; 70,00) | 3,30 / 3,30 | (104,40; 70,00) | 2,594 / 2,601 | (104,40; 70,00) | 0,000 | sim | 18,00 / 1,60 |

### 3b. Frente (furo Ø3,4 escareado da tampa × bucha horizontal da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | escareado boca / prof. (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| frente (5,00; 12,00) | 3,40 / 3,40 | (5,00; 12,00) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 12,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (5,00; 23,00) | 3,40 / 3,40 | (5,00; 23,00) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 23,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (105,90; 12,00) | 3,40 / 3,40 | (105,90; 12,00) | 5,89 / 1,25 | 2,594 / 2,601 | (105,90; 12,00) | 0,000 | sim | 8,30 / 1,10 |
| frente (105,90; 23,00) | 3,40 / 3,40 | (105,90; 23,00) | 5,89 / 1,25 | 2,594 / 2,601 | (105,90; 23,00) | 0,000 | sim | 8,30 / 1,10 |

- A tampa frontal é presa por 4 M3 (rosca direto no ABS) em (5,0 ; 12), (5,0 ; 23), (105,9 ; 12) e (105,9 ; 23): bucha horizontal Ø5 na lateral (y 2,4..9,4), piloto Ø2,6 cego com fundo em y=8,3 (1,1 mm de parede), escareado 90° Ø6 na face externa.
- No topo, o eixo do furo da tampa de cima é livre de z=35 até a boca da bucha em z=26 e o fundo cego da bucha está em z=19,6 (parede 1,6).

## 4. Placa de referência dentro do case

Referencial do arquivo: `z = 0` é o **piso interno** da caixa e `y = 0` é a face frontal da placota, que encosta na tampa. No case, `y + 2,4` e `z + 6,4` (= FL, o piso interno da v2 atual). A montagem em `z + 2,4` é a da v2 antiga (piso em 2,4) e foi medida como contraprova no fim desta seção.

| sólido | watertight | volume (mm³) | bbox (case) |
|---|---|---|---|
| ref_placa | sim | 6.696,57 | (7,80; 13,50; 10,40) → (103,10; 83,90; 11,40) |
| ref_placota | sim | 2.028,38 | (7,80; 2,40; 6,10) → (103,10; 3,40; 29,40) |
| ref_pots | sim | 5.955,61 | (11,20; -4,60; 12,75) → (96,80; 12,90; 22,75) |

| sólido da placa × peça | pontos do sólido na peça | vol. est. (mm³) | bbox residual | vért. | conclusão |
|---|---|---|---|---|---|
| placa × lado_esq | 0/1108 | 0,000 | — | 0 / 0 | sem sobreposição |
| placa × lado_dir | 0/1382 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × base | 0/3438 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × lado_esq | 0/312 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × lado_dir | 0/390 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × tampa_topo | 0/2674 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × tampa | 0/3042 | 0,000 | — | 0 / 0 | sem sobreposição |

Total de sobreposição placa × peças: **0,000 mm³**.

### 4b. Canal do piso da base para a borda inferior da placota

- Caixa do canal no `.scad`: x 6,80..104,10, y 2,40..4,10, z 5,70..6,71 (1,7 × 0,7 de seção).
- Pontos dessa caixa dentro do material da base: **0** de 5832 amostrados → canal vazio, como previsto.
- Piso da base medido em (x=50; y=50): z = **6,40** (nominal 6,40).
- Borda inferior da placota: z = **6,10** → fica **-0,30 mm** em relação ao piso (dentro do canal de 5,70..6,71).

## 5. Bucha presa à parede (pad atrás da bucha)

Por raio no eixo da bucha: intervalo sólido que vai da face reta da parede até a borda do furo. A face do pad é medida a ±3,4 mm do eixo (onde o cilindro Ø7 já recuou e só o pad fecha o vão).

| lateral | eixo | face reta x | avanço do pad (mm) | sólido face→furo (mm) | contínuo | bucha Øinsc/Øcirc |
|---|---|---|---|---|---|---|
| lado_esq | topo y=25,0 | 3,40 (nom. 3,40) | 1,60, 1,60 | 1,800 | sim | 2,59/2,60 |
| lado_esq | topo y=70,0 | 3,40 (nom. 3,40) | 1,60, 1,60 | 1,800 | sim | 2,59/2,60 |
| lado_dir | topo y=25,0 | 107,50 (nom. 107,50) | 1,60, 1,60 | 1,800 | sim | 2,59/2,60 |
| lado_dir | topo y=70,0 | 107,50 (nom. 107,50) | 1,60, 1,60 | 1,800 | sim | 2,59/2,60 |

Antes do pad a bucha Ø7 (eixo x=6,5, raio 3,5) só entrava no plano da face reta (x=3,4) até x=3,0, isto é, **0,40 mm** de encosto. Agora há pad sólido até x=5,00 (1,60 mm além da face; medido como avanço do pad) e o sólido é contínuo da face reta até o furo.

## 6. Faces voltadas para baixo com inclinação > 45° (suporte)

Critério: normal com n_z < −cos45° (0,7071). Separado em: **assento** (horizontal no z mínimo da peça, apoio na mesa), **teto** (horizontal acima do z mínimo, precisa de suporte) e **inclinada** (45°..90°). A tampa está no referencial em que é impressa (deitada, como modelada).

| peça | área >45° (mm²) | assento (mm²) | teto horizontal (mm²) | inclinada (mm²) | ângulo incl. | z da incl. | contato mesa (mm²) |
|---|---|---|---|---|---|---|---|
| base | 17.131,1 | 761,3 | 9.531,5 | 6.838,3 | 45,7°..87,4° | 0,0..5,0 | 840,6 |
| lado_esq | 485,1 | 111,5 | 0,2 | 373,4 | 45,0°..86,3° | 9,5..24,3 | 116,3 |
| lado_dir | 450,3 | 111,6 | 0,2 | 338,6 | 45,0°..86,3° | 9,5..24,3 | 116,3 |
| traseira | 323,4 | 205,9 | 70,4 | 47,1 | 48,7°..86,3° | 20,5..23,6 | 206,1 |
| tampa_topo | 8.788,6 | 195,0 | 1.429,3 | 7.164,4 | 45,7°..87,4° | 29,2..34,0 | 206,9 |
| tampa | 3.046,8 | 3.046,8 | 0,0 | 0,0 | — | — | 3.046,8 |

## 7. Base a 45° das buchas de topo

Raio para cima em x de 5,4 a 9,4 (21 pontos), à frente e atrás do eixo, achando a superfície inferior da bucha; reta ajustada em z contra a distância u à face reta.

| lateral | y | inclinação | z na face reta (u=0) | z mín. medido | desvio da reta | topo |
|---|---|---|---|---|---|---|
| lado_esq | 25,0 | 45,00° (dz/du=1,000) | 14,90 | 16,90 | 0,000 | 26,00 |
| lado_esq | 70,0 | 45,00° (dz/du=1,000) | 14,90 | 16,90 | 0,000 | 26,00 |
| lado_dir | 25,0 | 45,00° (dz/du=1,000) | 14,90 | 16,90 | 0,000 | 26,00 |
| lado_dir | 70,0 | 45,00° (dz/du=1,000) | 14,90 | 16,90 | 0,000 | 26,00 |

A base é um plano inclinado (não um disco horizontal): dz/du = 1,000 e o desvio máximo dos pontos à reta é de centésimos de mm. O z mínimo do plano é 14,50 em x=3,0 (prolongamento) e 14,90 onde ele encontra a face reta em x=3,4 — o valor ≈14,6 citado fica entre os dois; a face superior da bucha fica no z=26,00 do topo.

## 8. STLs finais em `models/v2/`

| arquivo | faces | bytes | md5 |
|---|---|---|---|
| `base.stl` | 3912 | 195684 | `fa3a95bc8119a92e014f42923382867c` |
| `lado_esq.stl` | 5744 | 287284 | `533c3a99654127c855d39b7d58aeef80` |
| `lado_dir.stl` | 5744 | 287284 | `44bc34b50c19bc9990a82bdc3dc73f5e` |
| `traseira.stl` | 3328 | 166484 | `90bcb2b73c126452f488be255cd52bf5` |
| `tampa_topo.stl` | 3660 | 183084 | `ddfd858d1e98f584fefd18696403f679` |
| `tampa.stl` | 11788 | 589484 | `2779f2c2e279768d461751ad49395dfe` |
| **total** | | **1709304** | |

Todos no referencial do case (a tampa é a única transformada: x,y_t,z_t → x,z_t,y_t, com inversão de faces). Formato STL binário.

## 9. Achados fora dos 7 checks (medidos)

- referencial da placa: em z+2,4 (v2 antiga, piso em 2,4) a placa atravessa 472,8 mm³ (placa×base 98,2 mm³, placota×base 164,8 mm³, pots×tampa 209,8 mm³) — por isso a conferência usa z+6,4 (= FL, `z=0` = piso interno, como diz o cabeçalho do placa-referencia.scad). Os dois referenciais foram medidos; o de +2,4 não fecha também com os furos dos knobs (eixo do pot em z=13,75 em vez de 17,75).
- juntas: a base termina em z=6,40 e as laterais/traseira começam em z=6,40 → folga de 0,00..0,00 mm na volta toda (contato de assento, sem sobreposição).
- colunas da placa: z 1,69..6,50 (entram 1,0 mm no piso de 1,80 mm); as 4 são aparadas pelo contorno interno para não encostarem na parede curva das pontas.
- tampa de cima: furo Ø3,4 medido 3,30..3,35 (em y; em x a fatia de casca em z=30 tem 1,5 mm e o furo a atravessa inteira); bucha Ø2,60 circunscrito.
- faces de assento (horizontais no z mínimo de cada peça): base z=0,00 (761 mm²); lado_esq z=6,40 (112 mm²); lado_dir z=6,40 (112 mm²); traseira z=6,40 (206 mm²); tampa_topo z=26,00 (195 mm²); tampa z=0,00 (3.047 mm²).

## 10. Falhas e atenções (sem alterar o `.scad`)

- nenhuma.

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pecas.py
```

OpenSCAD: `/opt/data/workspace/.scratch/squashfs-root/AppRun` (sem X: o AppImage exporta STL em modo texto). O script ainda aceita `--sem-exportar` (reaproveita `models/v2/*.stl`) e `--so-relatorio` (mede tudo, não reescreve os STLs finais).

