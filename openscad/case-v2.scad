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
// eixo dos 4 M3 do topo fica em x 19,0 (PR); as cunhas vão até x 23,2 e a
// placa começa em x 29,425 (MONT_X) — nada da caixa dentro da zona de
// exclusão de 17 mm sobre a placa. O teto subiu 3,0 (folga sobre a zona 5,2).
//
// Fixação: 6 parafusos M3 (rosca direto no plástico):
//   4 no topo   · no alto do domo (x 19,0 = PR); a tampa de cima tem por baixo
//                 um cilindro Ø8,4 com contrabaixo Ø6,0 fundo em z 35,3
//                 (a cabeça fica escondida, 0,9 mm abaixo da borda do furo) e
//                 o furo no domo é só a boca do furo Ø6,0 (sem nada por cima);
//                 parafuso M3×16 (era M3×10). Na lateral, a bucha é um bloco
//                 reto (sem o 45°) até a face interna reta.
//   2 na frente · um em cada ponta, bucha horizontal Ø5 das laterais em
//                 (5,0 ; 17,75) e (145,0 ; 17,75), na linha dos knobs;
//                 atravessam a tampa frontal (furo Ø3,4 escareado)
// A tampa frontal NÃO é presa pelas porcas dos pots (decidido em 15/12/2026:
// as porcas não seguram): 2 M3 nas buchas Ø5 das laterais, a 5,0 das pontas
// (eram 4 M3, em z 12 e 23; em 16/12/2026 ficou 1 por lado, em z 17,75).
// O grupo de knobs fica CENTRADO no painel (MONT_X = PW/2 − 45,575 = 29,425
// com PW 150,0). Ver docs/versoes.md (seções Fixação e 19/12/2026).
//
// Peças — no OpenSCAD marque os checkboxes do Customizer ([Peças a gerar]
// abaixo); pela linha de comando use -D _parte="...":
//   "corpo"       U de uma peça só: base (piso + 4 colunas) + as duas laterais
//                 (as laterais agora são o prolongamento do piso; junta só com
//                 a traseira e as tampas)
//   "traseira"    parede de trás, y 117..119, com os recortes dos conectores
//   "tampa_topo"  anel de cima (z > 26), largura inteira, com 4 furos M3
//   "montado"     o corpo fechado (conferência)
//   "buchas"      só as 4 buchas de topo (usado pelo conferir_pecas)
// A frente é a tampa-v2.scad (y 0..2,4), incluída aqui como módulo tampa()
// para o checkbox "Frente" e posicionada no case (mesma matriz do
// conferir_pecas: (x,y,z)_local -> (x,z,y)_case).
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade  y 2,4..117,0 · piso plano em z = FL
//   placa     95,3 × 70,4 em x MONT_X..MONT_X+95,3 e y 15,9..86,3 (PLACA_Y 4,8)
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
// posição da montagem (MONT_X, y 4,8 [face da placota], piso FL; a placa maior
// fica em y 15,9..86,3).
mostrar_placa = false;
// Zona de exclusão de 17 mm sobre a placa maior (altura do dissipador, peça
// mais alta): paralelepípedo que NENHUMA peça da caixa pode ocupar.
mostrar_zona = false;

/* [Hidden] */
// Tudo daqui para baixo não aparece no Customizer. _parte é a seleção da linha
// de comando (-D _parte="base"): vazio usa os checkboxes acima.
$fn    = 48;     // cilindros e furos lisos (antes: furo Ø3,4 saía hexágono e Ø2,6 pentágono)
_parte = "";

OB_D   = 119.0;  // profundidade externa (era 89,0; +30,0 em 16/12/2026 para os conectores da traseira)
PT     = 2.4;    // espessura da tampa frontal
// PAR (parede) vem de perfil-v2.scad = 2,0
XL     = 24.0;   // largura das peças laterais (a cunha do topo vai até x 23,2)
ZL     = 26.0;   // onde as laterais terminam e a tampa de cima começa
CL     = 0.15;   // folga nas junções

// MONT_X (= 29,425) vem de perfil-v2.scad: PW/2 − 45,575, knobs centrados.
// y da face frontal da placa/placota (a face de encosto das porcas dos pots).
// Era PT = 2,4 (encostada na tampa); recuada 2,4 em 17/12/2026 para as porcas
// (AF10 x 2,3, encostadas na placota) ficarem atrás da tampa com 0,1 de folga:
// a porca ocupa y 2,5..4,8 e a tampa (y 0..2,4) fica intacta, sem recesso.
PLACA_Y  = PT + 2.4;                 // = 4,8
postes_x = [MONT_X + 2.2, MONT_X + 93.1];
// os furos M2 ficam em y = frente da placa maior (PLACA_Y + 11,1 = 15,9) + 7,6
// e + 68,4. O "+ 11,1" faltava (commit de 17/12): as colunas estavam em
// y 12,4/73,2, 11,1 mm à frente dos furos da placa; corrigido em 19/12/2026.
postes_y = [PLACA_Y + 11.1 + 7.6, PLACA_Y + 11.1 + 68.4];

TOPO_Y   = [25.0, OB_D - 19.0];      // y das 2 buchas de topo em cada lateral (25 e 100; mantém 19 da traseira)
TOPO_X   = 19.0;                     // x do eixo: no alto do domo (centro da ponta, x = PR = 19,0)
TOPO_CUNHA_X = 3.4;                  // plano da face interna reta (a parede interna em z=26 fica em 3,36)

// --- 4 M3 do topo: cilindro SÓ para dentro da tampa + contrabaixo ------------
// A tampa de cima tem, por baixo do domo, um cilindro Ø8,4 (de z=26 até a
// casca) com contrabaixo Ø6,0 fundo em z=35,3 para a cabeça panela DIN 7985
// (Ø5,6 × 1,8): a cabeça fica 0,7..0,9 mm abaixo da borda do furo (o domo no
// círculo do furo Ø6 vai de 37,76 a 38,0). O cilindro é cortado pelo contorno
// externo: por fora a tampa é só o domo com a boca do furo Ø6,0 (nada acima).
// Na lateral, a bucha do topo é um bloco RETO (desde 19/12/2026): em x de
// 3,4 até o eixo x=19,0 (largura 8,4 em y, ponta arredondada Ø8,4), topo em
// z=26 e fundo reto em CUNHA_Z0=18,0 — sem o plano a 45°, que só fazia
// sentido imprimindo o corpo com o fundo na mesa (a base é impressa com a
// FACE FRONTAL na mesa; o 45° não evitava suporte nenhum nessa orientação).
// O piloto Ø2,6 é furado nela (z 19,0..26: 7,0 mm de rosca, parede 1,0
// abaixo) e o topo recebe o cilindro Ø8,4 da tampa. O parafuso do topo é
// M3×16 (era M3×10): 8,9 mm de furo livre + 6,7 mm de rosca.
TOPO_BOSS_D = 8.4;     // Ø do cilindro da tampa e largura da cunha (mesmo contorno)
TOPO_CB_D   = 6.0;     // contrabaixo da cabeça (cabeça Ø5,6 + 0,2 de cada lado)
TOPO_CB_Z   = 35.3;    // fundo do contrabaixo (= PH − 2,7; a cabeça vai de 35,3 a 37,1)
CUNHA_Z0    = 18.0;    // fundo RETO da cunha (1,0 de parede abaixo do piloto, que acaba em 19,0)

// --- 4 assentos de pé (pés Ø10 × 3,5 separados: TPU ou bumper de borracha) ---
// O fundo é curvo: as linhas de apoio em z=0 ficam em x 19,0 e 131,0 (PR).
// Em x 22 o fundo está ~0,02 mm acima do plano no centro do assento e sobe
// no máximo ~0,4 mm na borda do Ø12 — o assento é uma pastilha rasa de 0,6 mm
// com face plana em z=0. Não projeta abaixo de z=0 de propósito: ressalto para
// baixo seria overhang e pediria suporte em todo o fundo do corpo. A altura do
// pé vem da peça separada (openscad/pe-v1.scad), colada no assento.
PES_X          = [22.0, PW - 22.0];   // centros em x: 22,0 e 128,0 (3,0 dentro das linhas de apoio)
PES_Y          = [15.0, OB_D - 15.0];  // centros em y: 15 da frente e 15 de trás (15 e 104)
PES_ASSENTO_D  = 12.0;                // Ø do assento (pé Ø10 + 1 mm de margem)
PES_ASSENTO_H  = 0.6;                 // topo do cilindro, dentro da casca (fundo ≤ 0,39)

// --- 2 M3 da frente (um por lateral), nas buchas horizontais ----------------
// A bucha Ø5 fica na face reta da ponta (x 3,4 / PW−3,4), a 5,0 da borda
// externa, com 1,2 mm de parede em volta do piloto Ø2,6; com PW 150,0 a
// placota (x 29,425..124,725) fica 17,8 mm longe da bucha direita.
// z 17,75 (eixo dos knobs; era z 12 e 23, dois por lado): dentro do trecho de
// face reta (z 8,9..26) e longe do topo (z 26) e do piso (z 6,4); o perfil na
// altura do furo dá ≥ 1,1 mm de chapa entre o furo Ø6 do escareado e a borda
// da tampa. Um M3 por ponta prende a tampa contra a borda frontal do corpo.
FRENTE_X    = 5.0;                   // x do eixo na lateral esquerda (direita: PW - 5,0)
FRENTE_Z    = 17.75;                 // z do único M3 por lateral (linha dos knobs)
FRENTE_B_D  = 5.0;                   // Ø da bucha (piloto 2,6 + 2 × 1,2 de parede)
FRENTE_B_Y  = 7.0;                   // comprimento da bucha a partir da face (y 2,4..9,4)
FRENTE_P_D  = 2.6;                   // piloto M3
FRENTE_P_Y  = 6.0;                   // profundidade do piloto a partir de y=2,3 (fundo em y=8,3)

// --- 6 fendas passantes nas laterais (vazado para ventilação) ----------------
// Até 16/12/2026 eram 6 coves rasas (Ø1,4, 0,68 de profundidade), decorativas.
// Agora são 6 fendas passantes por lateral, retangulares com pontas
// arredondadas (r 1,0), ao longo de y 10..114, altura 2,0 e 0,9 de parede
// entre fendas. O corte vai de x=-0,5 até 3,45: atravessa a casca e a face
// interna reta em x=3,4 (0,05 além), abrindo na cavidade. Banda em z
// 9,0..25,5:
//   - acima de 25,5 (0,5 abaixo de z=26) para não invadir a junta da tampa de
//     cima (z=26), que é outra peça;
//   - abaixo de 9,0 a face interna reta (x=3,4) já virou curva (começa em
//     z=8,93, onde o perfil interno cruza x=3,4) e a chapa fica com 1,0 a 1,2;
//     a fenda deixaria a aba de baixo fina.
// Atrás das fendas, nas faixas y 20,8..29,2 e 95,8..104,2, ficam as cunhas dos
// M3 do topo (maciças de x=3,4 a 17,5), acrescentadas depois do corte em
// peca_lado: a fenda está aberta na parede, mas essas faixas são fechadas
// pela cunha rente à face interna (x=3,4). Só 87,2 dos 104 mm de cada linha
// têm passagem livre para a cavidade; ver docs/conferencia-fendas.md.
FENDA_H     = 2.0;     // altura da fenda (vertical)
FENDA_N     = 6;       // fendas por lateral
FENDA_WEB   = 0.9;     // parede entre fendas
FENDA_ZTOP  = 25.5;    // topo da fenda mais alta
FENDA_Y0    = 10.0;    // início em y (a bucha M3 da frente acaba em y=9,4)
FENDA_Y1    = OB_D - PAR - 3.0;   // fim em y (3,0 antes da face interna da traseira: 114,0)
FENDA_X0    = -0.5;    // fora da casca
FENDA_X1    = 3.45;    // 0,05 além da face interna reta (x=3,4)

module fendas_laterais() {
    for (i = [0 : FENDA_N - 1]) {
        zc = FENDA_ZTOP - FENDA_H / 2 - i * (FENDA_H + FENDA_WEB);
        hull() {
            translate([FENDA_X0, FENDA_Y0 + FENDA_H / 2, zc])
                rotate([0, 90, 0])
                    cylinder(d = FENDA_H, h = FENDA_X1 - FENDA_X0, $fn = 32);
            translate([FENDA_X0, FENDA_Y1 - FENDA_H / 2, zc])
                rotate([0, 90, 0])
                    cylinder(d = FENDA_H, h = FENDA_X1 - FENDA_X0, $fn = 32);
        }
    }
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
// 3,36 — mais para fora que isso a casca fica fina demais. A face resultante vai de
// z=8,9 a z=26 e é a mesma em todo o comprimento; as buchas de topo nascem dela.
module face_interna_reta() {
    for (s = [0, 1])
        translate([s * PW, 0, 0]) mirror([s, 0, 0])
            intersection() {
                cavidade_cheia();
                dentro([-1, PT, -1, TOPO_CUNHA_X + 1, OB_D, ZL - 0.05 + 1]);
            }
}

// Cilindros do topo na tampa de cima: ficam SÓ para dentro (z 26 até a casca);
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
            fendas_laterais();
        }
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();   // nada acima do domo
    }
}

// corpo SEM as colunas da placa: as colunas pertencem à base. Usar corpo() no
// recorte da lateral cortava uma lasca solta de cada coluna (6,4 -> 10,4).
module corpo_lado() {
    difference() {
        union() { casca(); face_interna_reta(); }
        fendas_laterais();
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

// Cunha do topo em cada lateral: bloco RETO que vai da face interna reta
// (x=3,4) até o eixo em x=19,0, com o mesmo contorno da base do cilindro
// Ø8,4 da tampa (largura 8,4 em y e ponta arredondada Ø8,4 em x=19,0), topo
// plano em z=26, fundo plano em z=18,0 (CUNHA_Z0) — sem o plano a 45°, que
// desde 19/12/2026 não serve: o corpo é impresso com a face frontal na mesa.
// A cunha É a bucha (não há cilindro separado). Com PW 150,0 ela acaba em
// x 23,2, antes da placa (x 29,425): fora da zona de exclusão de 17 mm.
module cunhas_topo() {
    for (y = TOPO_Y)
        intersection() {
            translate([0, y, 0]) linear_extrude(ZL + 1)
                hull() {
                    translate([TOPO_CUNHA_X, -TOPO_BOSS_D/2])
                        square([TOPO_X - TOPO_CUNHA_X, TOPO_BOSS_D]);
                    translate([TOPO_X, 0]) circle(d = TOPO_BOSS_D);
                }
            translate([-1, -1, CUNHA_Z0]) cube([PW + 2, OB_D + 2, PH + 2]);
        }
}

// uma bucha horizontal na lateral (eixo y): recebe o M3 da tampa frontal
// (a tampa de 2,4 mm fica entre a cabeça escareada e a face da bucha).
module buchas_frente() {
    translate([FRENTE_X, PT, FRENTE_Z]) rotate([-90, 0, 0])
        cylinder(d = FRENTE_B_D, h = FRENTE_B_Y);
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
                    cunhas_topo();
                    buchas_frente();
                }
                dentro([-1, PT, FL, XL + 1, OB_D - PAR - CL - PT, ZL - FL]);
            }
            // piloto do M3 da tampa de cima: 7,0 mm de rosca até z=26
            // (fundo em z=19,0; 1,0 de parede até o fundo da cunha em 18,0)
            for (y = TOPO_Y)
                translate([TOPO_X, y, ZL - 7.0]) cylinder(d = 2.6, h = 8.6);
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
// conjunto fica CENTRADO no painel (TRAS_X = PW/2 − 47,55; com a placa em
// MONT_X = 29,425 isso desloca o recorte −2,075 em relação à placa):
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
        // em z TOPO_CB_Z = 35,3 (a cabeça panela fica escondida; o cilindro é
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
    color([0.10, 0.42, 0.22])
    translate([MONT_X, PLACA_Y, FL]) {
        placa_maior();
        placota();
        conjunto_pots();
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
else if (_parte == "buchas")     cunhas_topo();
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
