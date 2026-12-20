# Conferência das peças v2 — medidas

Gerado por `tools/conferir_pecas.py` em 20/12/2026 18:27 (relógio da máquina).

Peças: STLs exportados agora do OpenSCAD: corpo (26,5 s), traseira (26,2 s), tampa_topo (23,3 s), tampa (8,6 s). Placa de referência: exportada de `openscad/placa-referencia.scad` com `montagem_x=26,925`.

Tudo abaixo é medido nos STL (raio / amostragem), não copiado do `.scad`. As cotas nominais aparecem só para comparar. Nenhum `.scad` foi alterado.

## Quadro dos 7 checks

| # | check | medido | estado |
|---|---|---|---|
| 1 | peças: watertight, corpos, volume, bbox | 4/4 watertight, 4/4 com 1 corpo; soma 103.416,69 mm³ | **OK** |
| 2 | sobreposição par a par | máx 0,000 mm³ em 6 pares (grade 0,3 mm) | **OK** |
| 3 | alinhamento dos 6 eixos M3 (4 topo + 2 frente) | δ máx 0,000 mm; 6/6 passantes até o fundo cego | **OK** |
| 4 | placa de referência / canal do piso | placa × peças 0,000 mm³; canal: 0/5832 pontos; placota em z 6,10 (canal de 5,70..6,71) | **OK** |
| 5 | torre do topo (piso → tampa): Ø, topo e piloto | Ø 8,40..8,40 mm; topo z 32,00..32,00; piloto fundo z 16,00..16,00 | **OK** |
| 6 | faces para baixo > 45° | 52.982 mm² nas 4 peças; ver seção 6 | **INFO** |
| 7 | nada fora do perfil externo (x-z) | máx 0,000 mm fora do contorno; 0 vértices fora | **OK** |

## 1. Peças: watertight, corpos, volume, bbox

| peça | watertight | corpos | volume (mm³) | bbox mín | bbox máx | dim (mm) | faces |
|---|---|---|---|---|---|---|---|
| `corpo` | sim | 1 | 64.130,17 | (0,00; 2,40; 0,00) | (145,00; 119,00; 32,00) | (145,00; 116,60; 32,00) | 17358 |
| `traseira` | sim | 1 | 7.416,42 | (0,00; 117,00; 6,40) | (145,00; 119,00; 38,00) | (145,00; 2,00; 31,60) | 3366 |
| `tampa_topo` | sim | 1 | 22.381,66 | (5,15; 2,55; 32,00) | (139,85; 117,00; 38,00) | (134,71; 114,45; 6,00) | 5236 |
| `tampa` | sim | 1 | 9.488,45 | (0,00; 0,00; 0,00) | (145,00; 2,40; 38,00) | (145,00; 2,40; 38,00) | 11620 |
| **soma** | | | **103.416,69** | | | | |

Referencial do case: y=0 na face externa da frente, z=0 no ponto mais baixo; a tampa já está no referencial do case (transformada).

## 2. Sobreposição par a par na montagem

Grade de 0,3 mm dentro do bbox comum aos dois, mais o teste de vértices de um dentro do outro (a mais de 0,05 mm da superfície; contato coplanar não conta). Volume estimado = nº de pontos × passo³.

| par | bbox comum | pontos | vol. est. (mm³) | bbox residual | vért. A∈B / B∈A | conclusão |
|---|---|---|---|---|---|---|
| corpo × traseira | (0,0; 117,0; 6,4) → (145,0; 119,0; 32,0) | 0/287385 | 0,000 | — | 0 / 0 | sem sobreposição |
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
| topo (18,00; 25,00) | 3,40 / 3,40 | (18,00; 25,00) | 6,00 × 35,26 / 37,56 | 2,594 / 2,600 | (18,00; 25,00) | 0,000 | sim | 16,00 / 9,60 |
| topo (18,00; 100,00) | 3,40 / 3,30 | (18,00; 100,00) | 6,00 × 35,26 / 37,56 | 2,594 / 2,600 | (18,00; 100,00) | 0,000 | sim | 16,00 / 9,60 |
| topo (127,00; 25,00) | 3,30 / 3,40 | (127,00; 25,00) | 6,00 × 35,25 / 37,56 | 2,594 / 2,600 | (127,00; 25,00) | 0,000 | sim | 16,00 / 9,60 |
| topo (127,00; 100,00) | 3,30 / 3,30 | (127,00; 100,00) | 6,00 × 35,25 / 37,56 | 2,594 / 2,600 | (127,00; 100,00) | 0,000 | sim | 16,00 / 9,60 |

### 3b. Frente (furo Ø3,4 escareado da tampa × bucha horizontal da lateral)

| eixo | furo tampa Øx / Øz (mm) | centro tampa | escareado boca / prof. (mm) | furo bucha Øinsc / Øcirc (mm) | centro bucha | δ (mm) | passante | fundo cego (fundo / parede) |
|---|---|---|---|---|---|---|---|---|
| frente (5,00; 17,75) | 3,40 / 3,40 | (5,00; 17,75) | 5,89 / 1,25 | 2,594 / 2,600 | (5,00; 17,75) | 0,000 | sim | 8,30 / 1,10 |
| frente (140,00; 17,75) | 3,40 / 3,40 | (140,00; 17,75) | 5,89 / 1,25 | 2,594 / 2,600 | (140,00; 17,75) | 0,000 | sim | 8,30 / 1,10 |

- A tampa frontal é presa por 2 M3 (rosca direto no ABS), um por ponta, em (5,0 ; 17,75) e (140,00 ; 17,75), na linha dos knobs: bucha horizontal Ø5 na lateral (y 2,4..9,4), piloto Ø2,6 cego com fundo em y=8,3 (1,1 mm de parede), escareado 90° Ø6 na face externa.
- No topo, cada M3 de cabeça panela (DIN 7985, Ø5,6 × 1,8) entra pela boca do furo Ø6,0 (o domo em torno dela vai de z 37,76 a 38,0) e assenta no contrabaixo Ø6,0 × fundo em z 35,3 dentro do cilindro Ø8,4, que fica só por baixo da tampa (de z=32 até a casca; o domo por fora é liso, sem nada acima). A cabeça (até z 37,1) fica escondida, abaixo da borda do furo. O furo Ø3,4 segue passante até a boca da torre em z=32; o piloto Ø2,6 é cego até z=16,0 (fundo na torre, 9,6 mm de sólido até o piso); o M3×16 engata 12,7 mm.

## 4. Placa de referência dentro do case

Referencial do arquivo: `z = 0` é o **piso interno** da caixa e `y = 0` é a face frontal da placota. No case, `y + 4,8` e `z + 6,4` (= FL, o piso interno da v2 atual). A montagem em `z + 2,4` é a da v2 antiga (piso em 2,4) e foi medida como contraprova no fim desta seção.

| sólido | watertight | volume (mm³) | bbox (case) |
|---|---|---|---|
| ref_placa | sim | 6.696,57 | (26,92; 5,70; 10,40) → (122,22; 76,10; 11,40) |
| ref_placota | sim | 2.028,38 | (26,92; 4,70; 6,10) → (122,22; 5,70; 29,40) |
| ref_pots | sim | 8.134,63 | (29,30; -6,80; 11,75) → (115,93; 15,20; 23,75) |

| sólido da placa × peça | pontos do sólido na peça | vol. est. (mm³) | bbox residual | vért. | conclusão |
|---|---|---|---|---|---|
| placa × corpo | 0/53762 | 0,000 | — | 0 / 0 | sem sobreposição |
| placota × corpo | 0/16402 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × corpo | 0/55438 | 0,000 | — | 0 / 0 | sem sobreposição |
| pots × tampa | 0/2280 | 0,000 | — | 0 / 0 | sem sobreposição |

Total de sobreposição placa × peças: **0,000 mm³**.

### 4b. Canal do piso da base para a borda inferior da placota

- Caixa do canal no `.scad`: x 25,92..123,22, y 4,70..6,40, z 5,70..6,71 (1,7 × 0,7 de seção).
- Pontos dessa caixa dentro do material da base: **0** de 5832 amostrados → canal vazio, como previsto.
- Piso da base medido em (x=50; y=50): z = **6,40** (nominal 6,40).
- Borda inferior da placota: z = **6,10** → fica **-0,30 mm** em relação ao piso (dentro do canal de 5,70..6,71).

## 5. Torre do topo (bucha do M3, do piso até a tampa)

Desde 19/12/2026 a bucha dos 4 M3 do topo é uma **torre** Ø8,4 em cada lateral: coluna vertical em x=18,0 (y 25,0 / 100,0), do piso z=6,4 (0,5 de embutimento na casca) até z=32,0, com o mesmo contorno do cilindro Ø8,4 da tampa de cima. Substitui a cunha que crescia da parede lateral (x 3,4..23,2, z 18..32), que obrigava omitir 10 hexágonos por lado na colmeia; a torre fica atrás dos hexágonos (x 13,8..22,2) e não corta nenhum. O parafuso puxa a tampa contra o piso, em compressão.

| lateral | eixo | x do eixo | torque: Ø em y (mm) | topo z (mm) | fundo do piloto z (mm) | piloto Øinsc/Øcirc (mm) |
|---|---|---|---|---|---|---|
| lado_esq | topo y=25,0 | 18,00 | 8,40 | 32,00 | 16,00 | 2,59/2,60 |
| lado_esq | topo y=100,0 | 18,00 | 8,40 | 32,00 | 16,00 | 2,59/2,60 |
| lado_dir | topo y=25,0 | 127,00 | 8,40 | 32,00 | 16,00 | 2,59/2,60 |
| lado_dir | topo y=100,0 | 127,00 | 8,40 | 32,00 | 16,00 | 2,59/2,60 |

A torre ocupa x 13,8..22,2 e vai de z 5,9 a 32,0; o piloto Ø2,6 desce de z 32,0 a z=16,0 (16 mm: 3,3 de furo livre na tampa + 12,7 de rosca no M3×16), com 9,6 mm de sólido até o piso. A placa vai de x=26,925 a 122,225: folga até a torre esquerda 4,72 mm e até a direita 0,58 mm — fora da zona de 17 mm.

## 6. Faces voltadas para baixo com inclinação > 45° (suporte)

Critério: normal com n_z < −cos45° (0,7071). Separado em: **assento** (horizontal no z mínimo da peça, apoio na mesa), **teto** (horizontal acima do z mínimo, precisa de suporte) e **inclinada** (45°..90°). A tampa está no referencial em que é impressa (deitada, como modelada).

| peça | área >45° (mm²) | assento (mm²) | teto horizontal (mm²) | inclinada (mm²) | ângulo incl. | z da incl. | contato mesa (mm²) |
|---|---|---|---|---|---|---|---|
| corpo | 32.276,3 | 1.560,9 | 18.865,6 | 11.849,7 | 45,7°..87,4° | 0,0..31,9 | 1.636,9 |
| traseira | 388,4 | 270,9 | 70,4 | 47,1 | 48,7°..86,3° | 20,5..23,6 | 270,9 |
| tampa_topo | 15.707,3 | 506,7 | 3.782,3 | 11.418,3 | 45,7°..87,3° | 32,0..37,0 | 525,3 |
| tampa | 4.610,0 | 4.610,0 | 0,0 | 0,0 | — | — | 4.610,0 |

## 7. Dentro do perfil externo (vértices com z ≥ FL; os pés em z 0..0,6 ficam de propósito abaixo)

| peça | máximo fora do contorno (mm) | vértices fora (> 0,02 mm) |
|---|---|---|
| `corpo` | 0,000 | 0 |
| `traseira` | 0,000 | 0 |
| `tampa_topo` | 0,000 | 0 |
| `tampa` | 0,000 | 0 |

## 8. STLs finais em `models/v2/`

| arquivo | faces | bytes | md5 |
|---|---|---|---|
| `corpo.stl` | 17358 | 867984 | `7d2b80127bc08161a0a2662c0b4e3ad4` |
| `traseira.stl` | 3366 | 168384 | `ab68a40fc0b58129216a941cb6b35c1c` |
| `tampa_topo.stl` | 5236 | 261884 | `026805abfed1901826096845bcaa5bcb` |
| `tampa.stl` | 11620 | 581084 | `23166eb8887b78808ab676c7d4785b98` |
| **total** | | **1879336** | |

Todos no referencial do case (a tampa é a única transformada: x,y_t,z_t → x,z_t,y_t, com inversão de faces). Formato STL binário.

## 9. Achados fora dos 7 checks (medidos)

- referencial da placa: em z+2,4 (v2 antiga, piso em 2,4) a placa atravessa 458,2 mm³ (placa×corpo 98,2 mm³, placota×corpo 184,0 mm³, pots×corpo 20,0 mm³, pots×tampa 156,0 mm³) — por isso a conferência usa z+6,4 (= FL, `z=0` = piso interno, como diz o cabeçalho do placa-referencia.scad). Os dois referenciais foram medidos; o de +2,4 não fecha também com os furos dos knobs (eixo do pot em z=13,75 em vez de 17,75).
- juntas: corpo (lateral) ↔ traseira — y em (x=0,7; z=15) → 0,15 mm; corpo (piso) ↔ traseira — z em (x=50; y=OB_D−1) → 0,00 mm; corpo ↔ topo — z em (x=5,8; y=50) → 0,00 mm; tampa ↔ corpo — y em (x=50; z=6,0) → 0,00 mm; tampa ↔ topo — y em (x=50; z=35,8) → 0,15 mm; topo ↔ traseira — y em (x=50; z=35,8) → 0,00 mm (CL = 0,15 de projeto nas de y; 0,00 = contato de assento).
- colunas da placa: topo em z 10,40 (4,0 acima do piso 6,4; a coluna desce 1,0 dentro do piso de 1,80); piloto M2 Ø1,9 cego, fundo em z 6,50; as 4 são aparadas pelo contorno interno para não encostarem na parede curva das pontas.
- tampa de cima: furo Ø3,4 medido 3,30..3,40 (em y; em x a fatia de casca em z=30 tem 1,5 mm e o furo a atravessa inteira); bucha Ø2,60 circunscrito; contrabaixo Ø6,00..6,00 com fundo em z 35,25..35,26 (nominal 6,0 em z 35,3); borda do furo em z 37,56..37,56 (cabeça 1,8 fica 0,51 mm abaixo); topo da tampa em z 38,00 = nominal 38,0 (nada acima do domo).
- faces de assento (horizontais no z mínimo de cada peça): corpo z=0,00 (1.561 mm²); traseira z=6,40 (271 mm²); tampa_topo z=32,00 (507 mm²); tampa z=0,00 (4.610 mm²).

## 10. Falhas e atenções (sem alterar o `.scad`)

- nenhuma.

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_pecas.py
```

OpenSCAD: `/home/oangelo/.hermes/cache/scratch/openscad-cgal.sh` (sem X: o AppImage exporta STL em modo texto). O script ainda aceita `--sem-exportar` (reaproveita `models/v2/*.stl`) e `--so-relatorio` (mede tudo, não reescreve os STLs finais).

