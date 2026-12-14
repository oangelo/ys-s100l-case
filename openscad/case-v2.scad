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
// Fixação com 8 parafusos M3 (rosca direto no plástico, sem inserto):
//   4 na frente · (6,5 ; 9) (6,5 ; 26) e espelhados · atravessam a tampa
//                 frontal e rosqueiam em buchas horizontais das laterais
//   4 no topo   · sobre as 4 colunas da placa · a tampa de cima puxa o corpo
//                 contra a base, apertando as laterais no meio
//
// Peças (parte = ...):
//   "base"        piso (placa de 2,4 em FL, oca por baixo) + 4 colunas
//   "lado_esq"    anel da ponta esquerda até z 26, com as 2 buchas da frente
//   "lado_dir"    idem à direita
//   "traseira"    parede de trás, y 86,6..89
//   "tampa_topo"  anel de cima (z > 26), largura inteira, com 4 furos M3
//   "montado"     o corpo fechado (conferência)
// A frente é a tampa-v2.scad (y 0..2,4), com 4 furos M3 e escareador.
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade  y 2,4..86,6 · piso plano em z = FL
//   placa     95,3 × 70,4 em x MONT_X..MONT_X+95,3 e y 13,5..83,9
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

parte  = "montado";

OB_D   = 89.0;   // profundidade externa
PT     = 2.4;    // espessura da tampa frontal
// PAR (parede) vem de perfil-v2.scad = 2,0
XL     = 12.0;   // largura das peças laterais
ZL     = 26.0;   // onde as laterais terminam e a tampa de cima começa
CL     = 0.15;   // folga nas junções

MONT_X   = 9.875;                    // x da borda esquerda da placa/placota
postes_x = [MONT_X + 2.2, MONT_X + 93.1];
postes_y = [13.5 + 7.6, 13.5 + 68.4];

FRENTE_Z = [9.0, 26.0];              // altura dos parafusos da frente
FRENTE_X = 6.5;                      // e o x deles nas duas pontas
TOPO_Y   = [25.0, 70.0];             // y das 2 buchas de topo em cada lateral
TOPO_X   = 4.0;                      // x delas: a bucha Ø7 encosta na parede da ponta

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
    for (x = postes_x) for (y = postes_y)
        translate([x, y, FL - 1.0]) cylinder(d = 6.4, h = 5.0);
}

module furos_colunas() {
    for (x = postes_x) for (y = postes_y)
        translate([x, y, FL + 4.0 - 3.9]) cylinder(d = 1.9, h = 3.9);   // M2 da placa
}

module corpo() {
    difference() {
        union() { casca(); colunas(); }
        furos_colunas();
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
                    dentro([-1, -1, -1, PW + 2, OB_D + 2, FL + 0.01]);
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

// duas buchas horizontais na lateral esquerda (x 6,5), y de PT a PT+6,5
module buchas_frente() {
    for (z = FRENTE_Z)
        translate([FRENTE_X, PT, z]) rotate([-90, 0, 0]) cylinder(d = 7.0, h = 6.5);
}

// duas buchas verticais no topo de cada lateral: recebem os M3 da tampa de cima
module buchas_topo() {
    for (y = TOPO_Y)
        translate([TOPO_X, y, ZL - 8.0]) cylinder(d = 7.0, h = 8.0);
}

module peca_lado(sinal) {
    mirror([sinal < 0 ? 1 : 0, 0, 0]) {
        difference() {
            union() {
                intersection() {
                    corpo();
                    dentro([-1, PT, FL, XL + 1, OB_D, ZL - FL + 1]);
                }
                buchas_frente();
                buchas_topo();
            }
            for (z = FRENTE_Z)
                translate([FRENTE_X, PT - 0.1, z]) rotate([-90, 0, 0]) cylinder(d = 2.6, h = 7.0);
            for (y = TOPO_Y)
                translate([TOPO_X, y, ZL - 7.5]) cylinder(d = 2.6, h = 8.0);
        }
    }
}

module peca_traseira() {
    intersection() { corpo(); dentro([-1, OB_D - PAR, FL, PW + 2, PAR + 2, PH + 2]); }
}

module peca_tampa_topo() {
    difference() {
        intersection() {
            corpo();
            dentro([-1, PT + CL, ZL, PW + 2, OB_D - PT - PAR - CL, PH + 2]);
        }
        // só o furo: o topo é curvo, cabeça de M3 assentada direto
        for (x = [TOPO_X, PW - TOPO_X]) for (y = TOPO_Y)
            translate([x, y, -1]) cylinder(d = 3.4, h = PH + 2);
    }
}

if      (parte == "base")       peca_base();
else if (parte == "traseira")   peca_traseira();
else if (parte == "lado_esq")   peca_lado(-1);
else if (parte == "lado_dir")   peca_lado(1);
else if (parte == "tampa_topo") peca_tampa_topo();
else                            corpo();
