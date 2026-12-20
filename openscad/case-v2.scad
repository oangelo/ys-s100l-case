// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L), 4 peças
//
// A case INTEIRA tem a forma da frente: o corpo é a silhueta de perfil-v2.scad
// extrudada na profundidade.  Visto de frente não existe linha reta.
//
// Dimensionado pela placa: piso interno plano em FL = 6,4, placa maior em
// 10,4..11,4 (postes de 4,0), placota dos pots de 6,1 a 29,4, teto da cavidade
// em 33,6 (4,2 acima da placota; era 30,2 e 0,8).
// 19/12/2026 (opção B): PW 115,05 → 150,0 e PH 35 → 38 (perfil-v2.scad). O
// eixo dos 4 M3 do topo ficou em x 19,0 (PR); as cunhas iam até x 23,2 e a
// placa começava em x 29,425 (MONT_X).
// 19/12/2026 (2): a cunha presa à parede lateral virou TORRE do piso até a
// tampa (decisão do Angelo: "melhor com a torre; se der, encurta a largura")
// e a caixa encolheu para PW 145,0: eixo dos M3 em x 18,0 e placa em
// x 26,925 (MONT_X) — a placa não era centrada no painel (os knobs eram).
// 20/12/2026: (a) tentativa de centrar a placota (MONT_X 24,85) DESCARTADA
// pelo Angelo — os knobs voltam a ficar centrados (MONT_X 26,925); (b) a face
// frontal da placota fica em y 4,7 (PT + 2,3, porca AF10 atrás da tampa; 2,4 é
// impossível sem recesso de 2,3 na tampa); (c) a placa maior é GRUDADA na face
// de trás da placota (vão 0): placa maior em y 5,7..76,1 e colunas M2 em
// y 13,3 / 74,1 — antes ela ia a 20,0 atrás da placota (y 24,7..95,1) e, antes
// disso, a 11,1 (y 15,9..86,3). Sobram 25,0 mm atrás da placa até a face
// interna da traseira (OB_D 103,1; era 40,9 com OB_D 119,0).
//
// 20/12/2026 (2), pedido do Angelo: os M3 do topo e os da frente passam a ser
// ALLEN — topo DIN 912 M3×16 (cabeça Ø5,5 × 3,0, contrabaixo Ø6,0 fundo em
// z 34,1) e frente DIN 7991 M3×8 (cabeça cônica Ø6,0 × 90°, escareado mantido
// em 1,3); o M3 da frente sai de x 5,0 para 12,0 ("tá muito na borda"), com
// uma nervura levando a bucha Ø5 até a face interna reta (x 3,4).
//
// Fixação: 6 parafusos M3 (rosca direto no plástico):
//   4 no topo   · x 18,0, y 25/84,1; a tampa de cima tem por baixo um cilindro
//                 Ø8,4 com contrabaixo Ø6,0 fundo em z 34,1 (cabeça Allen
//                 DIN 912 M3×16, Ø5,5 × 3,0) e o furo no domo é só a boca do
//                 furo Ø6,0 (sem nada por cima); a bucha é a TORRE: coluna Ø8,4
//                 do piso (z=FL) até z=ZL, no eixo do parafuso; piloto Ø2,6
//                 cego com fundo em z=16,0 (16 mm: 2,1 de furo livre + 13,9 de
//                 rosca).
//   2 na frente · um em cada ponta, bucha horizontal Ø5 das laterais em
//                 (12,0 ; 17,75) e (133,0 ; 17,75), na linha dos knobs (era
//                 x 5,0); atravessam a tampa frontal (furo Ø3,4 com escareado
//                 cônico 90° para cabeça Allen DIN 7991 M3×8)
// A tampa frontal NÃO é presa pelas porcas dos pots (decidido em 15/12/2026:
// as porcas não seguram): 2 M3 nas buchas Ø5 das laterais (eram 4 M3, em z 12
// e 23; em 16/12/2026 ficou 1 por lado, em z 17,75).
// O grupo de knobs fica CENTRADO no painel (MONT_X = PW/2 − 45,575 = 26,925).
// Ver docs/versoes.md (seções Fixação, 19/12/2026 e 20/12/2026).
//
// Peças — no OpenSCAD marque os checkboxes do Customizer ([Peças a gerar]
// abaixo); pela linha de comando use -D _parte="...":
//   "corpo"       U de uma peça só: base (piso + 4 colunas) + as duas laterais
//                 (as laterais agora são o prolongamento do piso; junta só com
//                 a traseira e as tampas)
//   "traseira"    parede de trás, y 117..119, com os recortes dos conectores
//   "tampa_topo"  tampa de cima (z > 32), largura inteira, com 4 furos M3
//   "montado"     o corpo fechado (conferência)
//   "buchas"      só as 4 buchas de topo (usado pelo conferir_pecas)
// A frente é a tampa-v2.scad (y 0..2,4), incluída aqui como módulo tampa()
// para o checkbox "Frente" e posicionada no case (mesma matriz do
// conferir_pecas: (x,y,z)_local -> (x,z,y)_case).
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade  y 2,4..117,0 · piso plano em z = FL
//   placa     95,3 × 70,4 em x MONT_X..MONT_X+95,3 e y 5,7..76,1 (PLACA_Y 4,7 + PLAC_E 1,0)
// ---------------------------------------------------------------------------

include <perfil-v2.scad>
use <placa-referencia.scad>   // placa, placota e pots de referência (fantasma)

/* [Peças a gerar] */
// Corpo: base (piso + 4 colunas) + as duas laterais, em uma peça
gerar_corpo = true;
// Traseira: painel com os recortes dos conectores
gerar_traseira = true;
// Topo: tampa de cima com os 4 furos M3
gerar_topo = true;
// Frente: tampa frontal, na posição montada
gerar_frente = true;

/* [Placa do YS-S100L (referência)] */
// Placa do YS-S100L dentro do case: placa maior + placota dos pots + potenciômetros
// (fantasma de referência, não é peça para imprimir). Fica atrás da frente, na
// posição da montagem (MONT_X, y 4,7 [face da placota], piso FL; a placa maior
// fica em y 5,7..76,1).
mostrar_placa = false;
// Zona de exclusão de 17 mm sobre a placa maior (altura do dissipador, peça
// mais alta): paralelepípedo que NENHUMA peça da caixa pode ocupar.
mostrar_zona = false;
// Knobs nos eixos dos potenciômetros (Ø15,0 × 15,5 nos quatro menores e
// Ø20,5 × 17,0 no volume) com o ACABAMENTO PRATEADO na ponta (pastilha
// chanfrada, Ø 70% do knob). Só visualização: a cor aparece no preview e o
// STL não leva cor. Depende de "mostrar_placa".
mostrar_knobs = false;

/* [Hidden] */
// Tudo daqui para baixo não aparece no Customizer. _parte é a seleção da linha
// de comando (-D _parte="base"): vazio usa os checkboxes acima.
$fn    = 48;     // cilindros e furos lisos (antes: furo Ø3,4 saía hexágono e Ø2,6 pentágono)
_parte = "";

OB_D   = 103.1;  // profundidade externa: face interna da traseira (OB_D − PAR
                 // = 101,1) menos 25,0 mm atrás da placa (borda traseira em
                 // y 76,1), para fios e conectores. Pedido do Angelo em
                 // 20/12/2026: "o espaço atrás da pcb vamos deixar 2,5 cm".
                 // Era 119,0 (89,0 até 16/12/2026 + 30,0 para os conectores).
PT     = 2.4;    // espessura da tampa frontal
// PAR (parede) vem de perfil-v2.scad = 2,0
XL     = 24.0;   // largura das peças laterais (a torre do topo vai até x 22,2)
ZL     = 32.0;   // onde as laterais terminam e a tampa de cima começa
                 // (era 26,0; 19/12/2026: sobe para a 4a linha de hexágonos ficar
                 // toda na lateral/corpo, como as outras)
CL     = 0.15;   // folga nas junções

// MONT_X (= 26,925) vem de perfil-v2.scad: PW/2 − 45,575, knobs centrados.
// y da face frontal da placa/placota (a face de encosto das porcas dos pots).
// Em 20/12/2026 voltou para PT + 2,3 = 4,7: a face da placota encosta na porca
// (AF10 x 2,3, y 2,4..4,7) e a tampa fica intacta. Não dá para recuar mais:
// o recesso da tampa (1,3 mm) não comporta a porca — a 2,5 os pots atravessam
// a face dura (397,5 mm³ medidos no conferir_pecas).
PLACA_Y  = PT + 2.3;                 // = 4,7: face frontal da placota encostada
                                     // na porca AF10 x 2,3, com a porca atrás da
                                     // tampa (y 2,4..4,7); era PT + 2,4 = 4,8
                                     // (17/12..20/12), 2,4 antes. O recesso da
                                     // tampa (1,3 mm) NÃO aloja a porca: ela
                                     // atravessa a face dura (prova: 397,5 mm³).
postes_x = [MONT_X + 2.15, MONT_X + 93.15];
// A placa maior é grudada na face de trás da placota (vão 0): a face frontal
// da placa fica em PLACA_Y + PLAC_E (= 5,7), o mesmo PLACA_Y = plac_e do
// placa-referencia.scad. (Era PLACA_Y + 20,0 até 20/12/2026 e PLACA_Y + 11,1
// antes disso; os dois vãos separavam a placa da placota.)
PLAC_E   = 1.0;   // espessura da placota (= plac_e do placa-referencia.scad)
// os furos M2 ficam em y = frente da placa maior (PLACA_Y + PLAC_E = 5,7)
// + 7,6 e + 68,6 → y 13,3 e 74,3 (61,0 entre as duas fileiras; entre os lados
// 91,0 — medidos pelo Angelo em 20/12/2026; o modelo tinha 60,8 e 90,9).
postes_y = [PLACA_Y + PLAC_E + 7.6, PLACA_Y + PLAC_E + 68.6];

TOPO_Y   = [25.0, OB_D - 19.0];      // y das 2 buchas de topo em cada lateral (25 e 84,1; mantém 19 da traseira)
TOPO_X   = 18.0;                     // x do eixo do M3 do topo (era 19,0 = PR, o
                                     // ápice; 18,0 = 1,0 para dentro, ainda sob o
                                     // domo: o contrabaixo Ø6 fica 0,26 mm abaixo
                                     // da borda em x 15,0..21,0)
TOPO_CUNHA_X = 3.4;                  // plano da face interna reta (a parede interna em z=26 fica em 3,36)

// --- 4 M3 do topo: cilindro SÓ para dentro da tampa + contrabaixo ------------
// A tampa de cima tem, por baixo do domo, um cilindro Ø8,4 (de z=ZL até a
// casca) com contrabaixo Ø6,0 fundo em z=34,1 para a cabeça Allen DIN 912 M3
// (Ø5,5 × 3,0): a cabeça (topo em 37,1) fica abaixo da borda do furo (o domo
// no círculo do furo Ø6 vai de 37,57 a 38,0 com o eixo em 18,0). O cilindro é cortado pelo
// contorno externo: por fora a tampa é só o domo com a boca do furo Ø6,0.
// Na lateral, a bucha do topo é a TORRE (19/12/2026): coluna Ø8,4 do piso
// (z=FL, 0,5 de embutimento) até z=ZL, no eixo (TOPO_X, TOPO_Y). O piloto
// Ø2,6 desce de z=ZL até z=16,0 (16 mm: 3,3 de furo livre na tampa + 12,7 de
// rosca no M3×16). Antes era uma cunha presa à parede lateral (x 3,4..23,2,
// z 18..32), que obrigava omitir 10 hexágonos por lado na colmeia.
TOPO_BOSS_D = 8.4;     // Ø do cilindro da tampa e da torre (mesmo contorno)
TOPO_CB_D   = 6.0;     // contrabaixo da cabeça Allen DIN 912 M3 (Ø5,5 + 0,25 de cada lado)
TOPO_CB_Z   = 34.1;    // fundo do contrabaixo: cabeça Allen Ø5,5 × 3,0 vai de 34,1 a
                       // 37,1 (a panela DIN 7985 era 1,8: fundo em 35,3)
TORRE_P_FUNDO = 16.0;  // fundo do piloto Ø2,6 na torre (z=16: 12,7 de rosca)

// --- 4 assentos de pé (pés Ø10 × 3,5 separados: TPU ou bumper de borracha) ---
// O fundo é curvo: as linhas de apoio em z=0 ficam em x 19,0 e 118,0 (PR e PW−PR).
// Em x 22 o fundo está ~0,02 mm acima do plano no centro do assento e sobe
// no máximo ~0,4 mm na borda do Ø12 — o assento é uma pastilha rasa de 0,6 mm
// com face plana em z=0. Não projeta abaixo de z=0 de propósito: ressalto para
// baixo seria overhang e pediria suporte em todo o fundo do corpo. A altura do
// pé vem da peça separada (openscad/pe-v1.scad), colada no assento.
PES_X          = [22.0, PW - 22.0];   // centros em x: 22,0 e 123,0 (3,0 dentro das linhas de apoio)
PES_Y          = [15.0, OB_D - 15.0];  // centros em y: 15 da frente e 15 de trás (15 e 104)
PES_ASSENTO_D  = 12.0;                // Ø do assento (pé Ø10 + 1 mm de margem)
PES_ASSENTO_H  = 0.6;                 // topo do cilindro, dentro da casca (fundo ≤ 0,39)

// --- 2 M3 da frente (um por lateral), nas buchas horizontais ----------------
// A bucha Ø5 fica presa à face reta da ponta (x 3,4 / PW−3,4) por uma nervura;
// em 20/12/2026 o eixo saiu de x 5,0 (colado na borda, "tá muito na borda,
// fica estranha a estética") para x 12,0, com 1,2 mm de parede em volta do
// piloto Ø2,6; com PW 145,0 a placota (x 26,925..122,225) fica 12,4 mm longe
// da bucha direita.
// z 17,75 (eixo dos knobs; era z 12 e 23, dois por lado): dentro do trecho de
// face reta (z 8,9..26) e longe do topo (z 26) e do piso (z 6,4); o perfil na
// altura do furo dá ≥ 1,1 mm de chapa entre o furo Ø6 do escareado e a borda
// da tampa. Um M3 por ponta prende a tampa contra a borda frontal do corpo.
FRENTE_X    = 12.0;                  // x do eixo na lateral esquerda (direita: PW − 12,0)
FRENTE_Z    = 17.75;                 // z do único M3 por lateral (linha dos knobs)
FRENTE_B_D  = 5.0;                   // Ø da bucha (piloto 2,6 + 2 × 1,2 de parede)
FRENTE_B_Y  = 7.0;                   // comprimento da bucha a partir da face (y 2,4..9,4)
FRENTE_P_D  = 2.6;                   // piloto M3
FRENTE_P_Y  = 6.0;                   // profundidade do piloto a partir de y=2,3 (fundo em y=8,3)

// --- colmeia passante nas laterais (vazado para ventilação) ------------------
// 16/12: 6 coves rasas · 16..19/12: 6 fendas de 2,0 com teias de 0,9 (frágeis
// na impressão). Em 19/12/2026, a pedido do Angelo, virou colmeia de
// hexágonos regulares ponta para cima: 5,0 entre faces planas, teia 1,5
// (3,75 linhas de 0,4), passo y 6,5 e z 5,63, linhas alternadas de 16 e 15.
// O corte vai em x de -0,5 a 5,2 nas 3 primeiras linhas (atravessa a casca, a face interna reta
// x=3,4 e, abaixo de z=8,93, a parede curva: em z=7,95 ela começa em 4,79).
//   - corpo (lateral): 4 linhas em z 7,95..30,61 (13/12/13/12 colunas, TODAS
//     abertas; a aba até o piso em z 6,4 fica com 1,55 mm); a 4a linha
//     (centro 27,724) entra no domo e corta até x=9,0;
//   - todas as células abertas (padrão aberto/fechado descartado 19/12/2026);
//     teia vertical (entre colunas) 3,0 mm, teia inclinada 1,87 mm;
//   - tampa de cima (z > ZL = 32,0): sem corte; a junta em z 30,61..32,0 é
//     maciça (1,39 mm).
// A torre do M3 do topo (Ø8,4, x 13,8..22,2) fica ATRÁS dos hexágonos, longe
// da parede (a parede vai até x 5,2): não corta nenhum hexágono. Fica visível
// através de 8 hexágonos por lado (as colunas de y 22 e 26 / 98 e 102) —
// antes a cunha obrigava omitir 10 hexágonos por lado nessa faixa. Ver
// docs/conferencia-colmeia.md.
// Todos os hexágonos são ABERTOS (desde 19/12/2026, pedido do Angelo: o
// padrão aberto/fechado foi descartado — "deixa tudo aberto").
COLMEIA     = true;    // false = sem o corte (para medir volume/conferir)
HEX_AF      = 5.0;     // hexágono: distância entre faces planas (mm)
HEX_WEB     = 3.0;     // teia VERTICAL entre colunas (era 1,5: fina/frágil;
                       // 3,0 = 7,5 linhas de 0,4)
HEX_Y0      = 10.0;    // início em y (a bucha M3 da frente acaba em y=9,4)
HEX_Y1      = OB_D - PAR - 3.0;  // fim em y (= 98,1: 3,0 antes da face interna da traseira)
HEX_X0      = -0.5;    // fora da casca
HEX_X1      = 5.2;     // corpo: 0,4 além da parede curva mais funda
HEX_X1_TOPO = 9.0;     // 4a linha (no domo): 1,4 além da parede interna em z=30
HEX_R       = HEX_AF / sqrt(3);          // circunraio (vértice em z)
HEX_DY      = HEX_AF + HEX_WEB;          // passo em y = 8,0 (11/10 colunas)
HEX_DZ      = 5.629165;                  // passo em z entre linhas (mantido:
                                         // 4 linhas cabem em 7,95..30,61);
                                         // teia inclinada resultante 1,87 mm
HEX_ZC      = [10.837, 16.466, 22.095, 27.724];  // centros z das 4 linhas

function hex_y(n, off) =
    let (w = n * HEX_AF + (n - 1) * HEX_WEB)
    [for (i = [0 : n - 1])
        HEX_Y0 + (HEX_Y1 - HEX_Y0 - w) / 2 + off + HEX_AF / 2 + i * HEX_DY];

// prisma hexagonal ao longo de x: hexágono com vértices em z (±HEX_R) e faces
// planas em y (±HEX_AF/2) — cylinder $fn=6 com o primeiro vértice em x local
// (= −z depois de rotate [0,90,0]).
module hex_prisma(cy, cz, x0, x1) {
    translate([x0, cy, cz]) rotate([0, 90, 0])
        cylinder(r = HEX_R, h = x1 - x0, $fn = 6);
}

module colmeia_x(ys, zc, x0, x1) {
    for (s = [0, 1])
        translate([s ? PW : 0, 0, 0]) mirror([s, 0, 0])
            for (y = ys) hex_prisma(y, zc, x0, x1);
}

module colmeia_corpo() {
    if (COLMEIA)
        for (k = [0 : 3])
            colmeia_x([for (y = (k % 2 == 0 ? hex_y(11, 0) : hex_y(10, 0))) y],
                      HEX_ZC[k], HEX_X0,
                      k == 3 ? HEX_X1_TOPO : HEX_X1);
}


module ext_y(d) { translate([0, d, 0]) rotate([90, 0, 0]) linear_extrude(d) children(); }
module dentro(b) { translate([b[0], b[1], b[2]]) cube([b[3], b[4], b[5]]); }

// cavidade: perfil recuado 2,4, piso plano em z = FL
module cavidade() {
    translate([0, PT, 0]) ext_y(OB_D - PT - PAR)
        intersection() {
            perfil_interno(PAR);
            translate([-5, FL]) square([PW + 10, PH]);
        }
}

module casca() {
    difference() {
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
        cavidade();
    }
}

// volume interno sem o corte do piso (para aparar o topo das colunas)
module cavidade_cheia() {
    translate([0, PT, 0]) ext_y(OB_D - PT - PAR) perfil_interno(PAR);
}

// 4 colunas da placa: só até o assento dela (FL+4,0), entrando 1,0 no piso.
// NÃO sobem até o teto: o parafuso do topo tem eixo próprio (buchas nas laterais).
module colunas() {
    // aparadas pelo contorno interno: a coluna da direita (x 102,98, raio 3,2)
    // encostava na parede curva da ponta abaixo de z 7,06 (sobrava ~0,3 mm para
    // fora da cavidade e batia na lateral)
    intersection() {
        for (x = postes_x) for (y = postes_y)
            translate([x, y, FL - 1.0]) cylinder(d = 6.4, h = 5.0);
        cavidade_cheia();
    }
}

module furos_colunas() {
    for (x = postes_x) for (y = postes_y)
        translate([x, y, FL + 4.0 - 3.9]) cylinder(d = 1.9, h = 3.9);   // M2 da placa
}

// 4 assentos planos na face inferior do corpo (face em z=0); ver o bloco de
// PES_* acima. O cilindro vai de z=0 a 0,6 e termina dentro da casca — não
// corta a cavidade de baixo.
module assentos_pes() {
    for (x = PES_X) for (y = PES_Y)
        translate([x, y, 0]) cylinder(d = PES_ASSENTO_D, h = PES_ASSENTO_H);
}

// face interna reta das duas pontas: em vez de o interior da ponta seguir a curva
// do arco (raio 16,5), uma cunha preenche até o plano x = TOPO_CUNHA_X, de ponta a
// ponta (y 2,4..117). O plano fica em 3,4 porque a parede interna em z=26 está em
// 3,36 — mais para fora que isso a casca fica fina demais. A face resultante vai
// de z=8,9 a ~28,0 (onde a cavidade cruza x=3,4) e é a mesma em todo o
// comprimento. (A torre do topo não nasce dela: fica solta no piso.)
module face_interna_reta() {
    for (s = [0, 1])
        translate([s * PW, 0, 0]) mirror([s, 0, 0])
            intersection() {
                cavidade_cheia();
                dentro([-1, PT, -1, TOPO_CUNHA_X + 1, OB_D, ZL - 0.05 + 1]);
            }
}

// Cilindros do topo na tampa de cima: ficam SÓ para dentro (z ZL até a casca);
// o corte com o contorno externo em corpo() apara o que passa do domo.
module bosses_topo() {
    for (x = [TOPO_X, PW - TOPO_X]) for (y = TOPO_Y)
        translate([x, y, ZL]) cylinder(d = TOPO_BOSS_D, h = PH);
}

module corpo() {
    intersection() {
        difference() {
            union() { casca(); colunas(); face_interna_reta(); bosses_topo(); }
            furos_colunas();
            colmeia_corpo();
        }
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();   // nada acima do domo
    }
}

// corpo SEM as colunas da placa: as colunas pertencem à base. Usar corpo() no
// recorte da lateral cortava uma lasca solta de cada coluna (6,4 -> 10,4).
module corpo_lado() {
    difference() {
        union() { casca(); face_interna_reta(); }
        colmeia_corpo();
    }
}

// --- peças ------------------------------------------------------------------
module peca_base() {
    difference() {
        union() {
            // bloco de baixo, oco por baixo: parede 2,4 + placa de piso em FL
            difference() {
                intersection() {
                    translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
                    dentro([-1, -1, -1, PW + 2, OB_D + 2, FL + 1.00]);
                }
                translate([0, PT - 1.0, 0]) ext_y(OB_D - PT - PAR + 1.0)
                    intersection() {
                        perfil_interno(PAR);
                        translate([-5, -1]) square([PW + 10, FL - PAR + 1.2]);
                    }
            }
            colunas();
            assentos_pes();
        }
        furos_colunas();
        // canal para a borda inferior da placota (ela desce 0,3 abaixo do piso)
        translate([MONT_X - 1, PLACA_Y, FL - 0.7]) cube([95.3 + 2, 1.7, 1.01]);
    }
}

// Torre do topo em cada lateral: coluna Ø8,4 do piso (z=FL, 0,5 de
// embutimento) até z=ZL, no eixo do M3 do topo (TOPO_X, TOPO_Y). Substituta
// da cunha presa à parede (19/12/2026): a colmeia fica inteira e o parafuso
// puxa a tampa contra o piso, em compressão. Com PW 145,0 a torre esquerda
// (x 13,8..22,2) fica 4,73 mm antes da placa (x 26,925) e a direita
// (x 122,8..131,2) 0,58 mm depois (a placa acaba em 122,225).
module torres_topo() {
    for (y = TOPO_Y)
        translate([TOPO_X, y, FL - 0.5])
            cylinder(d = TOPO_BOSS_D, h = ZL - FL + 0.5);
}

// uma bucha horizontal na lateral (eixo y): recebe o M3 da tampa frontal
// (a tampa de 2,4 mm fica entre a cabeça escareada e a face da bucha). Desde
// 20/12/2026 o eixo está em FRENTE_X = 12,0, então uma nervura leva a bucha
// até a face interna reta (x 3,4) — antes, em x 5,0, ela encostava na parede.
module buchas_frente() {
    translate([FRENTE_X, PT, FRENTE_Z]) rotate([-90, 0, 0])
        cylinder(d = FRENTE_B_D, h = FRENTE_B_Y);
    translate([TOPO_CUNHA_X - 0.6, PT, FRENTE_Z - FRENTE_B_D / 2])
        cube([FRENTE_X - TOPO_CUNHA_X + 0.6 + FRENTE_B_D / 2,
              FRENTE_B_Y, FRENTE_B_D]);
}

module peca_lado(sinal) {
    // sinal < 0: ponta esquerda em x 0..12 · sinal > 0: ponta direita em
    // x PW-12..PW (espelho da esquerda). A peça é recortada como UM bloco:
    // x 0..12, y PT..OB_D-PAR-CL e z FL..ZL — assim nada sobra fora da junta.
    translate([sinal > 0 ? PW : 0, 0, 0]) mirror([sinal > 0 ? 1 : 0, 0, 0]) {
        difference() {
            intersection() {
                union() {
                    corpo_lado();
                    torres_topo();
                    buchas_frente();
                }
                // NADA fora do perfil externo: acima de z~28 o domo recolhe
                // (em z=32 a casca externa vai até x=5,14); em 19/12/2026
                // este corte aparou a antiga cunha do topo, que saía da casca.
                translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
                dentro([-1, PT, FL, XL + 1, OB_D - PAR - CL - PT, ZL - FL]);
            }
            // piloto do M3 da tampa de cima: de z=16,0 (fundo, dentro da
            // torre) até z=ZL (32,0); 16 mm de profundidade
            for (y = TOPO_Y)
                translate([TOPO_X, y, TORRE_P_FUNDO])
                    cylinder(d = 2.6, h = ZL - TORRE_P_FUNDO + 0.5);
            // piloto do M3 da tampa frontal: cego, fundo em y = 8,3
            translate([FRENTE_X, PT - 0.1, FRENTE_Z]) rotate([-90, 0, 0])
                cylinder(d = FRENTE_P_D, h = FRENTE_P_Y);
        }
    }
}

// Corpo em U: base + as duas laterais numa peça só. As laterais já encostam
// no piso em z = 6,4 (emenda de assento, sem folga); a união fecha a junta.
module peca_corpo() {
    union() {
        peca_base();
        peca_lado(-1);
        peca_lado(1);
    }
}

// Painel traseiro com os recortes dos conectores (layout de 12/12/2026, uma
// linha em z = 19,5). Os offsets são medidos de TRAS_X, que não é MONT_X: o
// conjunto fica CENTRADO no painel (TRAS_X = PW/2 − 47,55); com a placa em
// MONT_X = 26,925 o recorte fica −2,075 em relação à placa:
//   KCD1 19 × 13 em x 6..25 · XT60E-M 16,2 × 8,4 centrado em x 38,1 com 2
//   furos Ø2,7 a 20 mm · 3 RCA Ø8,2 em x 55 / 70 / 85 (L, R, sub).
TRAS_Z   = 19.5;
TRAS_X   = PW / 2 - 47.55;   // centro de KCD1 6 .. RCA 85+4,1 no centro do painel
KCD_W    = 19.0;  KCD_H  = 13.0;  KCD_X  = 6.0;
XT60_W   = 16.2;  XT60_H = 8.4;   XT60_X = 38.1;  XT60_FURO = 2.7; XT60_P = 20.0;
RCA_F    = 8.2;   RCA_X  = [55.0, 70.0, 85.0];

module peca_traseira() {
    difference() {
        intersection() { corpo(); dentro([-1, OB_D - PAR, FL, PW + 2, PAR + 2, PH + 2]); }
        // recortes atravessam a parede de 2,0 (y 117..119)
        translate([TRAS_X + KCD_X, OB_D - PAR - 0.5, TRAS_Z - KCD_H / 2])
            cube([KCD_W, PAR + 1.0, KCD_H]);
        translate([TRAS_X + XT60_X - XT60_W / 2, OB_D - PAR - 0.5, TRAS_Z - XT60_H / 2])
            cube([XT60_W, PAR + 1.0, XT60_H]);
        for (dx = [-XT60_P / 2, XT60_P / 2])
            translate([TRAS_X + XT60_X + dx, OB_D - PAR - 0.5, TRAS_Z])
                rotate([-90, 0, 0]) cylinder(d = XT60_FURO, h = PAR + 1.0);
        for (x = RCA_X)
            translate([TRAS_X + x, OB_D - PAR - 0.5, TRAS_Z])
                rotate([-90, 0, 0]) cylinder(d = RCA_F, h = PAR + 1.0);
    }
}

module peca_tampa_topo() {
    difference() {
        intersection() {
            corpo();
            dentro([-1, PT + CL, ZL, PW + 2, OB_D - PT - PAR - CL, PH + 2]);
        }
        // 4 M3 do topo: furo passante + contrabaixo cilíndrico Ø6,0 com fundo
        // em z TOPO_CB_Z = 34,1 (a cabeça Allen fica escondida; o cilindro é
        // só interno)
        for (x = [TOPO_X, PW - TOPO_X]) for (y = TOPO_Y) {
            translate([x, y, -1]) cylinder(d = 3.4, h = PH + 2);
            translate([x, y, TOPO_CB_Z]) cylinder(d = TOPO_CB_D, h = PH);
        }
        // (o alívio do canto da placota em x 104,4..105,4 saiu em 15/12/2026:
        // a placota termina em x 124,725 com PW 150,0 e o teto ali é 33,6,
        // acima do topo 29,4 — sem interferência)
    }
}

// --- tampa frontal: módulo da tampa-v2.scad, chamado pela frente ou pela CLI --
// _sem_tampa_auto desliga o `tampa();` no fim do tampa-v2.scad (aqui a peça
// só aparece com o checkbox "frente" marcado ou com _parte="tampa").
_sem_tampa_auto = true;
include <tampa-v2.scad>

module frente_montada() {
    // (x, y, z)_local -> (x, z, y)_case: a mesma matriz M_TAMPA do
    // tools/conferir_pecas.py (reflexão que leva a tampa de y 0..2,4 e z 0..35)
    rotate([180, 0, 0]) mirror([0, 1, 1]) tampa();
}

// Placa do YS-S100L (referência, só para ver dentro do case): mesma
// translação do conferir_pecas — x = MONT_X, y = PLACA_Y (face da frente da
// placota; recuada 2,4 da tampa para caber a porca) e z = FL (piso interno).
module placa_ys() {
    // verde de PCB para distinguir da case no preview (o STL exportado não tem cor)
    translate([MONT_X, PLACA_Y, FL]) {
        color([0.10, 0.42, 0.22]) {
            placa_maior();
            placota();
            conjunto_pots();
        }
        // knobs (corpo grafite) com o acabamento prateado na ponta
        if (mostrar_knobs) {
            color([0.13, 0.13, 0.15]) knobs();
            color("Silver") acabamentos();
        }
    }
}

// Zona de exclusão de 17 mm acima da face de cima da placa maior, em vermelho
// translúcido: é o volume que o dissipador ocupa e que a caixa não pode invadir.
module zona_ys() {
    color([0.85, 0.15, 0.10, 0.45])
    translate([MONT_X, PLACA_Y, FL]) zona_alta();
}

// Linha de comando (-D _parte="..."): uma peça só, como antes.
// (_parte vazio = usa os checkboxes do Customizer)
if      (_parte == "corpo")      peca_corpo();
else if (_parte == "traseira")   peca_traseira();
else if (_parte == "tampa_topo") peca_tampa_topo();
else if (_parte == "buchas")     torres_topo();
else if (_parte == "tampa")      frente_montada();
else if (_parte == "montado")    corpo();
else if (_parte == "placa")      placa_ys();
else if (_parte == "zona")       zona_ys();
else if (_parte == "nenhum")     { }
else {
    if (gerar_corpo)   peca_corpo();
    if (gerar_traseira) peca_traseira();
    if (gerar_topo)     peca_tampa_topo();
    if (gerar_frente)   frente_montada();
    if (mostrar_placa)  placa_ys();
    if (mostrar_zona)   zona_ys();
}
