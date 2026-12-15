// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L), 5 peças + a frente
//
// A case INTEIRA tem a forma da frente: o corpo é a silhueta de perfil-v2.scad
// extrudada na profundidade.  Visto de frente não existe linha reta.
//
// Dimensionado pela placa: piso interno plano em FL = 6,4, placa maior em
// 10,4..11,4 (postes de 4,0), placota dos pots de 6,1 a 29,4, teto da cavidade
// em 30,2 (0,8 acima da placota).
//
// Fixação: 8 parafusos M3 (rosca direto no plástico):
//   4 no topo   · no alto do domo (x 17,5), onde o topo é mais plano; a tampa
//                 de cima tem por baixo um cilindro Ø8,4 com contrabaixo Ø6,0
//                 (a cabeça fica escondida, 1,06 mm abaixo da borda do furo) e
//                 o furo no domo é só a boca do furo Ø6,0 (sem nada por cima);
//                 a bucha da lateral encosta na tampa por uma aleta
//   4 na frente · buchas horizontais Ø5 das laterais em (5,0 ; 12) e (5,0 ; 23)
//                 espelhadas; atravessam a tampa frontal (furo Ø3,4 escareado)
// A tampa frontal NÃO é presa pelas porcas dos pots (decidido em 15/12/2026:
// as porcas não seguram): 4 M3 nas buchas Ø5 das laterais, a 5,0 das pontas.
// O grupo de knobs fica CENTRADO no painel (MONT_X = 11,95): a frente cresceu
// 4,15 mm (PW 115,05) para caber bucha à direita da placota (com 110,9 e knobs
// centrados a placota terminava em 105,175 e a face reta em 107,5; um M3 em
// ABS pede ~5,0). Ver docs/versoes.md (seção Fixação).
//
// Peças — no OpenSCAD marque os checkboxes do Customizer ([Peças a gerar]
// abaixo); pela linha de comando use -D _parte="...":
//   "base"        piso (placa de piso em FL, oca por baixo) + 4 colunas
//   "lado_esq"    parede da ponta esquerda, z 6,4..26, com 2 buchas de topo e
//                 2 buchas da frente
//   "lado_dir"    idem à direita
//   "traseira"    parede de trás, y 87..89, com os recortes dos conectores
//   "tampa_topo"  anel de cima (z > 26), largura inteira, com 4 furos M3
//   "montado"     o corpo fechado (conferência)
//   "buchas"      só as 4 buchas de topo (usado pelo conferir_pecas)
// A frente é a tampa-v2.scad (y 0..2,4), incluída aqui como módulo tampa()
// para o checkbox "Frente" e posicionada no case (mesma matriz do
// conferir_pecas: (x,y,z)_local -> (x,z,y)_case).
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade  y 2,4..86,6 · piso plano em z = FL
//   placa     95,3 × 70,4 em x MONT_X..MONT_X+95,3 e y 13,5..83,9
// ---------------------------------------------------------------------------

include <perfil-v2.scad>
use <placa-referencia.scad>   // placa, placota e pots de referência (fantasma)

/* [Peças a gerar] */
// Base: piso + 4 colunas da placa
gerar_base = true;
// Lado esquerdo: parede da ponta esquerda
gerar_lado_esq = true;
// Lado direito: parede da ponta direita
gerar_lado_dir = true;
// Traseira: painel com os recortes dos conectores
gerar_traseira = true;
// Topo: tampa de cima com os 4 furos M3
gerar_topo = true;
// Frente: tampa frontal, na posição montada
gerar_frente = true;

/* [Placa do YS-S100L (referência)] */
// Placa do YS-S100L dentro do case: placa maior + placota dos pots + potenciômetros
// (fantasma de referência, não é peça para imprimir). Fica atrás da frente, na
// posição da montagem (MONT_X, y 2,4, piso FL).
mostrar_placa = false;

/* [Hidden] */
// Tudo daqui para baixo não aparece no Customizer. _parte é a seleção da linha
// de comando (-D _parte="base"): vazio usa os checkboxes acima.
$fn    = 48;     // cilindros e furos lisos (antes: furo Ø3,4 saía hexágono e Ø2,6 pentágono)
_parte = "";

OB_D   = 89.0;   // profundidade externa
PT     = 2.4;    // espessura da tampa frontal
// PAR (parede) vem de perfil-v2.scad = 2,0
XL     = 21.0;   // largura das peças laterais (a bucha do topo agora é em x 17,5)
ZL     = 26.0;   // onde as laterais terminam e a tampa de cima começa
CL     = 0.15;   // folga nas junções

MONT_X   = 11.95;                    // x da borda esquerda da placa/placota
                                     // knobs centrados: 57,525 - 45,575 (PW 115,05)
postes_x = [MONT_X + 2.2, MONT_X + 93.1];
postes_y = [13.5 + 7.6, 13.5 + 68.4];

TOPO_Y   = [25.0, 70.0];             // y das 2 buchas de topo em cada lateral
TOPO_X   = 17.5;                     // x do eixo: no alto do domo (centro da ponta, x = PR), onde o domo é quase plano (varia 0,24 mm em 6 mm)
TOPO_CUNHA_X = 3.4;                  // plano da face interna reta (a parede interna em z=26 fica em 3,36)

// --- 4 M3 do topo: cilindro SÓ para dentro da tampa + contrabaixo ------------
// A tampa de cima tem, por baixo do domo, um cilindro Ø8,4 (de z=26 até a
// casca) com contrabaixo Ø6,0 fundo em z=31,9 para a cabeça panela DIN 7985
// (Ø5,6 × 1,8): a cabeça fica 1,06 mm abaixo da borda do furo (o domo no
// círculo do furo vai de 34,76 a 35,0). O cilindro é cortado pelo contorno
// externo: por fora a tampa é só o domo com a boca do furo Ø6,0 (nada acima).
// A bucha Ø7 da lateral fica em x=17,5 (não há parede atrás nessa altura) e é
// presa por uma aleta de 2,4 mm que sai da face reta x=3,4.
TOPO_BOSS_D = 8.4;     // Ø do cilindro da tampa (parede 1,2 em volta do contrabaixo)
TOPO_CB_D   = 6.0;     // contrabaixo da cabeça (cabeça Ø5,6 + 0,2 de cada lado)
TOPO_CB_Z   = 31.9;    // fundo do contrabaixo (a cabeça vai de 31,9 a 33,7)
FIN_T       = 2.4;     // espessura (y) da aleta que prende a bucha à face reta
FIN_Z0      = 24.0;    // z do plano a 45° da aleta no eixo da bucha

// --- 4 M3 da frente, nas buchas horizontais das laterais --------------------
// A bucha Ø5 fica entre a placota (x 7,8..103,1) e a face reta (3,4 / 107,5):
// folga de 0,3 mm para a placota e 1,2 mm de parede em volta do piloto Ø2,6.
// z 12 e 23: dentro do trecho de face reta (z 8,9..26) e longe do topo (z 26)
// e do piso (z 6,4); o perfil na altura desses furos ainda dá ≥ 1,1 mm de
// chapa entre o furo Ø6 do escareado e a borda da tampa.
FRENTE_X    = 5.0;                   // x do eixo na lateral esquerda (direita: PW - 5,0)
FRENTE_Z    = [12.0, 23.0];
FRENTE_B_D  = 5.0;                   // Ø da bucha (piloto 2,6 + 2 × 1,2 de parede)
FRENTE_B_Y  = 7.0;                   // comprimento da bucha a partir da face (y 2,4..9,4)
FRENTE_P_D  = 2.6;                   // piloto M3
FRENTE_P_Y  = 6.0;                   // profundidade do piloto a partir de y=2,3 (fundo em y=8,3)

// --- cavidades lineares nas laterais (referência de design) -----------------
// Cove rasa ao longo de y nas pontas arredondadas. Profundidade = raio menos
// 0,02: a parede de 2,0 fica com 1,32. A faixa é centrada no eixo da ponta
// (z = PZC), então as 6 coves ficam 3 acima e 3 abaixo da linha do meio; a mais
// alta fica em z 23,6, a 3,0 do eixo da bucha de topo (x 3,0..10,0 em z 18..26).
COVE_R    = 0.7;     // raio da cove
COVE_PITCH = 2.5;    // passo medido no arco
COVE_N    = 6;       // coves por lateral
COVE_ZC   = 17.5;    // centro da faixa em z: no eixo da ponta (simétrico)
COVE_Y0   = 10.0;    // início em y
COVE_Y1   = 84.0;    // fim em y: 2,6 antes da face da traseira (86,6)

// coves da ponta esquerda (a peça direita é o espelho desta)
module coves_laterais() {
    am = 180 + asin((PZC - COVE_ZC) / PR);          // ângulo do centro da faixa (grau)
    dp = COVE_PITCH / PR * 180 / PI;                // passo convertido em grau
    for (i = [0 : COVE_N - 1]) {
        a  = am + (i - (COVE_N - 1) / 2) * dp;
        px = PR + (PR + 0.02) * cos(a);
        pz = PZC + (PR + 0.02) * sin(a);
        translate([0, COVE_Y1 - COVE_R, 0]) rotate([90, 0, 0])
            translate([px, pz])
                cylinder(r = COVE_R, h = COVE_Y1 - COVE_Y0 - 2 * COVE_R, $fn = 32);
        for (yy = [COVE_Y0 + COVE_R, COVE_Y1 - COVE_R])
            translate([px, yy, pz]) sphere(r = COVE_R, $fn = 24);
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

// face interna reta das duas pontas: em vez de o interior da ponta seguir a curva
// do arco (raio 16,5), uma cunha preenche até o plano x = TOPO_CUNHA_X, de ponta a
// ponta (y 2,4..87). O plano fica em 3,4 porque a parede interna em z=26 está em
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
            coves_laterais();
        }
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();   // nada acima do domo
    }
}

// corpo SEM as colunas da placa: as colunas pertencem à base. Usar corpo() no
// recorte da lateral cortava uma lasca solta de cada coluna (6,4 -> 10,4).
module corpo_lado() {
    difference() {
        union() { casca(); face_interna_reta(); }
        coves_laterais();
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
        }
        furos_colunas();
        // canal para a borda inferior da placota (ela desce 0,3 abaixo do piso)
        translate([MONT_X - 1, PT, FL - 0.7]) cube([95.3 + 2, 1.7, 1.01]);
    }
}

// plano de corte a 45° da base das buchas de topo (passa pelo eixo em z=18)
module corte45_topo(y) {
    translate([TOPO_X, y, ZL - 8.0]) rotate([0, -45, 0])
        translate([-30, -30, 0]) cube([60, 60, 60]);
}

// duas buchas verticais no topo de cada lateral: recebem os M3 da tampa de cima.
// A bucha é reta e nasce da face interna reta (ver face_interna_reta): o eixo fica
// em x=6,5 porque o furo Ø2,6 precisa de 1,80 mm de material até o plano x=3,4.
// A base é cortada por um plano a 45° que passa pelo eixo em z=18: o cilindro
// desce até z=14,5 do lado da parede e termina em z=21,5 do lado de fora. Assim a
// base vira uma elipse inclinada (nada de disco horizontal no ar, nada de bloco).
module buchas_topo() {
    for (y = TOPO_Y)
        intersection() {
            translate([TOPO_X, y, ZL - 11.5]) cylinder(d = 7.0, h = 11.5);
            corte45_topo(y);
        }
}

// Aleta que prende a bucha do topo (x=17,5, sem parede atrás) à face reta
// x=3,4: placa em x-z, 2,4 de espessura em y, com a base a 45° (plano
// z = FIN_Z0 + x - TOPO_X) para imprimir sem suporte.
module corte_fin(y) {
    translate([TOPO_X, y, FIN_Z0]) rotate([0, -45, 0])
        translate([-30, -30, 0]) cube([60, 60, 60]);
}
module fins_topo() {
    for (y = TOPO_Y)
        translate([0, y + FIN_T/2, 0]) rotate([90, 0, 0]) linear_extrude(FIN_T)
            polygon([[TOPO_CUNHA_X, FIN_Z0 + TOPO_CUNHA_X - TOPO_X], [TOPO_X, FIN_Z0],
                     [TOPO_X, ZL], [TOPO_CUNHA_X, ZL]]);
}

// duas buchas horizontais na lateral esquerda (eixo y): recebem os M3 da tampa
// frontal; a tampa de 2,4 mm fica entre a cabeça escareada e a face da bucha.
module buchas_frente() {
    for (z = FRENTE_Z)
        translate([FRENTE_X, PT, z]) rotate([-90, 0, 0])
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
                    buchas_topo();
                    buchas_frente();
                    fins_topo();
                }
                dentro([-1, PT, FL, XL + 1, OB_D - PAR - CL - PT, ZL - FL]);
            }
            // piloto do M3 da tampa de cima: 6,4 mm de rosca até z=26
            for (y = TOPO_Y)
                translate([TOPO_X, y, ZL - 6.4]) cylinder(d = 2.6, h = 8.0);
            // pilotos dos 4 M3 da frente: cegos, fundo em y = 8,3
            for (z = FRENTE_Z)
                translate([FRENTE_X, PT - 0.1, z]) rotate([-90, 0, 0])
                    cylinder(d = FRENTE_P_D, h = FRENTE_P_Y);
        }
    }
}

// Painel traseiro com os recortes dos conectores (layout de 12/12/2026, uma
// linha em z = 19,5). Os offsets são medidos de TRAS_X, que não é MONT_X: o
// conjunto fica CENTRADO no painel (TRAS_X = PW/2 − 47,55; em 15/12/2026, com
// a placa em MONT_X = 11,95, isso desloca o recorte −2,075 em relação à placa):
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
        // recortes atravessam a parede de 2,0 (y 87..89)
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
        // em z 31,9 (a cabeça panela fica escondida; o cilindro é só interno)
        for (x = [TOPO_X, PW - TOPO_X]) for (y = TOPO_Y) {
            translate([x, y, -1]) cylinder(d = 3.4, h = PH + 2);
            translate([x, y, TOPO_CB_Z]) cylinder(d = TOPO_CB_D, h = PH);
        }
        // (o alívio do canto da placota em x 104,4..105,4 saiu em 15/12/2026:
        // com PW 115,05 a placota vai até 107,25 e a casca interna ali está em
        // z 30,85, acima do topo 29,4 — sem interferência)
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
// translação do conferir_pecas — x = MONT_X, y = PT (face da frente da
// placota atrás da tampa) e z = FL (piso interno).
module placa_ys() {
    // verde de PCB para distinguir da case no preview (o STL exportado não tem cor)
    color([0.10, 0.42, 0.22])
    translate([MONT_X, PT, FL]) {
        placa_maior();
        placota();
        conjunto_pots();
    }
}

// Linha de comando (-D _parte="..."): uma peça só, como antes.
// (_parte vazio = usa os checkboxes do Customizer)
if      (_parte == "base")       peca_base();
else if (_parte == "traseira")   peca_traseira();
else if (_parte == "lado_esq")   peca_lado(-1);
else if (_parte == "lado_dir")   peca_lado(1);
else if (_parte == "tampa_topo") peca_tampa_topo();
else if (_parte == "buchas")     buchas_topo();
else if (_parte == "tampa")      frente_montada();
else if (_parte == "montado")    corpo();
else if (_parte == "placa")      placa_ys();
else if (_parte == "nenhum")     { }
else {
    if (gerar_base)     peca_base();
    if (gerar_lado_esq) peca_lado(-1);
    if (gerar_lado_dir) peca_lado(1);
    if (gerar_traseira) peca_traseira();
    if (gerar_topo)     peca_tampa_topo();
    if (gerar_frente)   frente_montada();
    if (mostrar_placa)  placa_ys();
}
