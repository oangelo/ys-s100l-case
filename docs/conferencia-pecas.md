# Conferência das peças v2 — medidas

Gerado por `tools/conferir_pecas.py` em 19/12/2026 14:46 (relógio da máquina).

Peças: STLs exportados agora do OpenSCAD: corpo (41,0 s), traseira (31,8 s), tampa_topo (31,5 s), tampa (13,1 s). Placa de referência: exportada de `openscad/placa-referencia.scad` com `montagem_x=29,425`.

Tudo abaixo é medido nos STL (raio / amostragem), não copiado do `.scad`. As cotas nominais aparecem só para comparar. Nenhum `.scad` foi alterado.

## Quadro dos 8 checks

| # | check | medido | estado |
|---|---|---|---|
| 1 | peças: watertight, corpos, volume, bbox | 4/4 watertight, 4/4 com 1 corpo; soma 111.068,65 mm³ | **OK** |
| 2 | sobreposição par a par | máx 0,000 mm³ em 6 pares (grade 0,3 mm) | **OK** |
| 3 | alinhamento dos 6 eixos M3 (4 topo + 2 frente) | δ máx 0,025 mm; 6/6 passantes até o fundo cego | **OK** |
| 4 | placa de referência / canal do piso | placa × peças 0,000 mm³; canal: 0/5832 pontos; placota em z 6,10 (canal de 5,70..6,71) | **OK** |
| 5 | cunha do topo (face reta → furo) | cunha 8,40..8,40 mm em y e sólido 14,30..14,30 mm contínuo da face até o furo | **OK** |
| 6 | faces para baixo > 45° | 55.236 mm² nas 4 peças; ver seção 6 | **INFO** |
| 7 | fundo reto da cunha do topo | z 18,00..18,00; inclinação 0,00°; topo 32,00 | **OK** |
| 8 | nada fora do perfil externo (x-z) | máx 0,000 mm fora do contorno; 0 vértices fora | **OK** |

## 1. Peças: watertight, corpos, volume, bbox

| peça | watertight | corpos | volume (mm³) | bbox mín | bbox máx | dim (mm) | faces |
|---|---|---|---|---|---|---|---|
| `corpo` | sim | 1 | 70.314,13 | (0,00; 2,40; 0,00) | (150,00; 119,00; 32,00) | (150,00; 116,60; 32,00) | 15414 |
| `traseira` | sim | 1 | 7.720,41 | (0,00; 117,00; 6,40) | (150,00; 119,00; 38,00) | (150,00; 2,00; 31,60) | 3346 |
| `tampa_topo` | sim | 1 | 23.248,52 | (5,15; 2,55; 32,00) | (144,85; 117,00; 38,00) | (139,71; 114,45; 6,00) | 5148 |
| `tampa` | sim | 1 | 9.785,59 | (0,00; 0,00; 0,00) | (150,00; 2,40; 38,00) | (150,00; 2,40; 38,00) | 10696 |
| **soma** | | | **111.068,65** | | | | |

Referencial do case: y=0 na face externa da frente, z=0 no ponto mais baixo; a tampa já está no referencial do case (transformada).

## 2. Sobreposição par a par na montagem

Grade de 0,3 mm dentro do bbox comum aos dois, mais o teste de vértices de um dentro do outro (a mais de 0,05 mm da superfície; contato coplanar não conta). Volume estimado = nº de pontos × passo³.

| par | bbox comum | pontos | vol. est. (mm³) | bbox residual | vért. A∈B / B∈A | conclusão |
|---|---|---|---|---|---|---|
| corpo × traseira | (0,0; 117,0; 6,4) → (150,0; 119,0; 32,0) | 0/297500 | 0,000 | — | 0 / 0 | sem sobreposição |
| corpo × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| corpo × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| traseira × tampa_topo | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| traseira × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |
| tampa_topo × tampa | vazia | — | 0 | — | 0 / 0 | sem interseção de bbox |

Maior sobreposição medida: **0,000 mm³** (limite de detecção da grade: um ponto = 0,027 mm³). Nenhum par tem face compartilhada coplana gerando resíduo: onde os bboxes se tocam a 0 mm, a grade é vazia.

### 2b. Folgas nas juntas (sobreposição 0 não diz se encosta)

| junta | fim da 1ª (mm) | início da 2ª (mm) | folga (mm) |
|---|---|---|---|
| corpo (lateral) ↔ traseira — y em (x=0,7; z=15) | 116,85 | 117,00 | **0,15** |
| corpo (piso) ↔ traseira — z em (x=50; y=OB_D−1) | 6,40 | 6,40 | **0,00** |
| corpo ↔ topo — z em (x=5,8; y=50) | 32,00 | 32,00 | **0,00** |
| tampa ↔ corpo — y em (x=50; z=6,0) | 2,40 | 2,40 | **0,00** |
| tampa ↔ topo — y em (x=50; z=35,8) | 2,40 | 2,55 | **0,15** |
| topo ↔ traseira — y em (x=50; z=35,8) | 117,00 | 117,00 | **0,00** |

## 3. Alinhamento dos 6 eixos M3 (4 no topo + 2 na frente)

Medido por raio: furo da tampa (largura e centro da corda) e furo da bucha por 720 raios radiais (diâmetro inscrito/circunscrito e centroide). δ = centro do furo da tampa − centro do furo da bucha.

### 3a. Topo (furo Ø3,4 da tampa de cima × bucha vertical da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | contrabaixo: boca Ø × fundo z / borda z (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| topo (19,00; 25,00) | 3,30 / 3,30 | (19,00; 25,00) | 6,00 × 35,30 / 37,75 | 2,594 / 2,600 | (19,00; 25,00) | 0,000 | sim | 0,00 / 1,00 |
| topo (19,00; 100,00) | 3,30 / 3,35 | (19,00; 100,02) | 6,00 × 35,30 / 37,75 | 2,594 / 2,601 | (19,00; 100,00) | 0,025 | sim | 0,00 / 1,00 |
| topo (131,00; 25,00) | 3,35 / 3,30 | (131,02; 25,00) | 6,00 × 35,27 / 37,75 | 2,594 / 2,601 | (131,00; 25,00) | 0,025 | sim | 0,00 / 1,00 |
| topo (131,00; 100,00) | 3,35 / 3,35 | (131,02; 100,02) | 6,00 × 35,27 / 37,75 | 2,594 / 2,601 | (131,00; 100,00) | 0,025 | sim | 0,00 / 1,00 |

### 3b. Frente (furo Ø3,4 escareado da tampa × bucha horizontal da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | escareado boca / prof. (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| frente (5,00; 17,75) | 3,40 / 3,40 | (5,00; 17,75) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 17,75) | 0,000 | sim | 8,30 / 1,10 |
| frente (145,00; 17,75) | 3,40 / 3,40 | (145,00; 17,75) | 5,89 / 1,25 | 2,594 / 2,601 | (145,00; 17,75) | 0,000 | sim | 8,30 / 1,10 |

- A tampa frontal é presa por 2 M3 (rosca direto no ABS), um por ponta, em (5,0 ; 17,75) e (145,00 ; 17,75), na linha dos knobs: bucha horizontal Ø5 na lateral (y 2,4..9,4), piloto Ø2,6 cego com fundo em y=8,3 (1,1 mm de parede), escareado 90° Ø6 na face externa.
- No topo, cada M3 de cabeça panela (DIN 7985, Ø5,6 × 1,8) entra pela boca do furo Ø6,0 (o domo em torno dela vai de z 37,76 a 38,0) e assenta no contrabaixo Ø6,0 × fundo em z 35,3 dentro do cilindro Ø8,4, que fica só por baixo da tampa (de z=32 até a casca; o domo por fora é liso, sem nada acima). A cabeça (até z 37,1) fica escondida, abaixo da borda do furo. O furo Ø3,4 segue passante até a boca da bucha em z=32 e o fundo cego da bucha está em z=19,0 (parede 1,0); o M3×16 engata 12,7 mm no piloto.

## 4. Placa de referência dentro do case

Referencial do arquivo: `z = 0` é o **piso interno** da caixa e `y = 0` é a face frontal da placota. No case, `y + 4,8` e `z + 6,4` (= FL, o piso interno da v2 atual). A montagem em `z + 2,4` é a da v2 antiga (piso em 2,4) e foi medida como contraprova no fim desta seção.

| sólido | watertight | volume (mm³) | bbox (case) |
|---|---|---|---|
| ref_placa | sim | 6.696,57 | (29,43; 15,90; 10,40) → (124,72; 86,30; 11,40) |
| ref_placota | sim | 2.028,38 | (29,43; 4,80; 6,10) → (124,72; 5,80; 29,40) |
| ref_pots | sim | 7.184,65 | (31,80; -6,70; 12,75) → (118,42; 15,30; 22,75) |

| sólido da placa × peça | pontos do sólido na peça | vol. est. (mm³) | bbox residual | vért. | conclusão |
|---|---|---|---|---|---|
| placa × corpo | 0/53762 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × corpo | 0/16402 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × corpo | 0/47838 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × tampa | 0/2850 | 0,000 | — | 0 / 0 | sem sobreposição |

Total de sobreposição placa × peças: **0,000 mm³**.

### 4b. Canal do piso da base para a borda inferior da placota

- Caixa do canal no `.scad`: x 28,43..125,72, y 4,80..6,50, z 5,70..6,71 (1,7 × 0,7 de seção).
- Pontos dessa caixa dentro do material da base: **0** de 5832 amostrados → canal vazio, como previsto.
- Piso da base medido em (x=50; y=50): z = **6,40** (nominal 6,40).
- Borda inferior da placota: z = **6,10** → fica **-0,30 mm** em relação ao piso (dentro do canal de 5,70..6,71).

## 5. Cunha do topo (bucha presa à parede)

A bucha Ø do topo fica em x=19,0 (no alto do domo), longe da face reta x=3,4: é o fim de um bloco reto de 8,4 mm em y (o mesmo contorno do cilindro Ø8,4 da tampa) com topo plano em z=32 e fundo RETO em z=18,0 (desde 19/12/2026 não há o plano a 45°: o corpo é impresso com a face frontal na mesa). O piloto Ø2,6 é furado nela. Medido: sólido contínuo da face até o furo (ao longo de x, z=22); largura (y) da cunha 4 mm antes do eixo; piloto Ø2,6.

| lateral | eixo | face reta x | sólido face→furo (mm) | contínuo | cunha: largura y (mm) | bucha Øinsc/Øcirc |
|---|---|---|---|---|---|---|
| lado_esq | topo y=25,0 | 3,40 (nom. 3,40) | 14,300 | sim | 8,40 | 2,59/2,60 |
| lado_esq | topo y=100,0 | 3,40 (nom. 3,40) | 14,300 | sim | 8,40 | 2,59/2,60 |
| lado_dir | topo y=25,0 | 146,60 (nom. 146,60) | 14,300 | sim | 8,40 | 2,59/2,60 |
| lado_dir | topo y=100,0 | 146,60 (nom. 146,60) | 14,300 | sim | 8,40 | 2,59/2,60 |

A cunha vai de x=3,4 até x=23,2 (ponta arredondada Ø8,4 em x=19,0); o fundo é um plano horizontal único em z=18,0 (reto, sem o 45°) e o topo em z=32,0. A placa começa em x=29,425: o bloco termina em 23,2, fora da placa.

## 6. Faces voltadas para baixo com inclinação > 45° (suporte)

Critério: normal com n_z < −cos45° (0,7071). Separado em: **assento** (horizontal no z mínimo da peça, apoio na mesa), **teto** (horizontal acima do z mínimo, precisa de suporte) e **inclinada** (45°..90°). A tampa está no referencial em que é impressa (deitada, como modelada).

| peça | área >45° (mm²) | assento (mm²) | teto horizontal (mm²) | inclinada (mm²) | ângulo incl. | z da incl. | contato mesa (mm²) |
|---|---|---|---|---|---|---|---|
| corpo | 33.770,3 | 1.604,0 | 20.718,5 | 11.447,8 | 45,7°..87,4° | 0,0..31,9 | 1.679,5 |
| traseira | 398,4 | 280,9 | 70,4 | 47,1 | 48,7°..86,3° | 20,5..23,6 | 280,9 |
| tampa_topo | 16.279,1 | 506,7 | 4.134,5 | 11.637,9 | 45,8°..87,3° | 32,0..37,0 | 525,4 |
| tampa | 4.788,0 | 4.788,0 | 0,0 | 0,0 | — | — | 4.788,0 |

## 7. Fundo reto da cunha do topo

Raio vertical em x de face+0,5 a TOPO_X+2,0 (81 pontos) em cada y do parafuso, achando o bloco da cunha (intervalo com topo em z=32) e medindo o fundo (z mínimo do intervalo). Fundo reto = z constante; a referência é z=18,0 (1,0 de parede abaixo do piloto, que acaba em 19,0).

| lateral | y | inclinação | z fundo mín. | z fundo máx. | desvio da reta | topo |
|---|---|---|---|---|---|---|
| lado_esq | 25,0 | -0,00° (dz/dx=-0,000) | 18,00 | 18,00 | 0,000 | 32,00 |
| lado_esq | 100,0 | -0,00° (dz/dx=-0,000) | 18,00 | 18,00 | 0,000 | 32,00 |
| lado_dir | 25,0 | 0,00° (dz/dx=0,000) | 18,00 | 18,00 | 0,000 | 32,00 |
| lado_dir | 100,0 | 0,00° (dz/dx=0,000) | 18,00 | 18,00 | 0,000 | 32,00 |

Fundo reto: inclinação ~0° e z=18,00..18,00 (nominal 18,00); topo em z=32,00. O antigo plano a 45° (z = 18 + x − 19,0) foi removido em 19/12/2026: só fazia sentido imprimindo com o fundo na mesa.

### 7b. Dentro do perfil externo (vértices com z ≥ FL; os pés em z 0..0,6 ficam de propósito abaixo)

| peça | máximo fora do contorno (mm) | vértices fora (> 0,02 mm) |
|---|---|---|
| `corpo` | 0,000 | 0 |
| `traseira` | 0,000 | 0 |
| `tampa_topo` | 0,000 | 0 |
| `tampa` | 0,000 | 0 |

## 8. STLs finais em `models/v2/`

| arquivo | faces | bytes | md5 |
|---|---|---|---|
| `corpo.stl` | 15414 | 770784 | `44451ff376a4d9718471e4c84e38365a` |
| `traseira.stl` | 3346 | 167384 | `b725746313e5e4a3a866979fbba07588` |
| `tampa_topo.stl` | 5148 | 257484 | `3d7882ce367141b39983ebd109a7ea6e` |
| `tampa.stl` | 10696 | 534884 | `fdb867f43218ebfac2ed8252552b87ba` |
| **total** | | **1730536** | |

Todos no referencial do case (a tampa é a única transformada: x,y_t,z_t → x,z_t,y_t, com inversão de faces). Formato STL binário.

## 9. Achados fora dos 8 checks (medidos)

- referencial da placa: em z+2,4 (v2 antiga, piso em 2,4) a placa atravessa 482,2 mm³ (placa×corpo 98,2 mm³, placota×corpo 189,0 mm³, pots×tampa 195,0 mm³) — por isso a conferência usa z+6,4 (= FL, `z=0` = piso interno, como diz o cabeçalho do placa-referencia.scad). Os dois referenciais foram medidos; o de +2,4 não fecha também com os furos dos knobs (eixo do pot em z=13,75 em vez de 17,75).
- juntas: corpo (lateral) ↔ traseira — y em (x=0,7; z=15) → 0,15 mm; corpo (piso) ↔ traseira — z em (x=50; y=OB_D−1) → 0,00 mm; corpo ↔ topo — z em (x=5,8; y=50) → 0,00 mm; tampa ↔ corpo — y em (x=50; z=6,0) → 0,00 mm; tampa ↔ topo — y em (x=50; z=35,8) → 0,15 mm; topo ↔ traseira — y em (x=50; z=35,8) → 0,00 mm (CL = 0,15 de projeto nas de y; 0,00 = contato de assento).
- colunas da placa: topo em z 10,40 (4,0 acima do piso 6,4; a coluna desce 1,0 dentro do piso de 1,80); piloto M2 Ø1,9 cego, fundo em z 6,50; as 4 são aparadas pelo contorno interno para não encostarem na parede curva das pontas.
- tampa de cima: furo Ø3,4 medido 3,30..3,35 (em y; em x a fatia de casca em z=30 tem 1,5 mm e o furo a atravessa inteira); bucha Ø2,60 circunscrito; contrabaixo Ø6,00..6,00 com fundo em z 35,27..35,30 (nominal 6,0 em z 35,3); borda do furo em z 37,75..37,75 (cabeça 1,8 fica 0,68 mm abaixo); topo da tampa em z 38,00 = nominal 38,0 (nada acima do domo).
- faces de assento (horizontais no z mínimo de cada peça): corpo z=0,00 (1.604 mm²); traseira z=6,40 (281 mm²); tampa_topo z=32,00 (507 mm²); tampa z=0,00 (4.788 mm²).

## 10. Falhas e atenções (sem alterar o `.scad`)

- nenhuma.

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pecas.py
```

OpenSCAD: `/opt/data/workspace/.scratch/squashfs-root/AppRun` (sem X: o AppImage exporta STL em modo texto). O script ainda aceita `--sem-exportar` (reaproveita `models/v2/*.stl`) e `--so-relatorio` (mede tudo, não reescreve os STLs finais).

