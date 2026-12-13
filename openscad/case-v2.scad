// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L), em 5 peças + a frente
//
// A case INTEIRA tem a forma da frente: o corpo é a silhueta de perfil-v2.scad
// extrudada na profundidade, casca de 2,4.  Visto de frente não existe linha
// reta — a borda de baixo é a curva da frente, e a de cima também.
//
// Fixação com 8 parafusos M3 (rosca direto no plástico, sem inserto):
//   4 na frente · (6,5 ; 9) (6,5 ; 21) e espelhados · atravessam a tampa
//                 frontal e rosqueiam em buchas horizontais das laterais
//   4 no topo   · sobre as 4 colunas da placa · a tampa de cima puxa o corpo
//                 contra a base, apertando as laterais no meio
//
// Peças (parte = ...):
//   "base"        faixa de baixo + 4 colunas (pino M2 da placa em cima,
//                 piloto M3 de baixo para cima)
//   "lado_esq"    anel da ponta esquerda até z 14, com as 2 buchas da frente
//   "lado_dir"    idem à direita
//   "traseira"    parede de trás, y 86,6..89
//   "tampa_topo"  anel de cima (z > 14), largura inteira, com 4 furos M3
//   "montado"     o corpo fechado (conferência)
// A frente é a tampa-v2.scad (y 0..2,4), com 4 furos M3 e escareador.
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade       y 2,4..86,6 · piso interno plano em z 2,4
//   placa          95,3 × 70,4, furos M2 em (10,875 ; 21,1) (101,775 ; 21,1)
//                  (10,875 ; 81,9) (101,775 ; 81,9)
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

parte  = "montado";

OB_D   = 89.0;   // profundidade externa
HB     = 2.4;    // parede e piso
PT     = 2.4;    // espessura da tampa frontal
PAR    = 2.4;    // parede da casca
XL     = 12.0;   // largura das peças laterais
ZL     = 22.0;   // onde as laterais terminam e a tampa de cima começa
CL     = 0.15;   // folga nas junções

PLACA_Y0 = 13.5;
postes_x = [8.675 + 2.2, 8.675 + 93.1];
postes_y = [PLACA_Y0 + 7.6, PLACA_Y0 + 68.4];

FRENTE_Z = [9.0, 21.0];        // altura dos parafusos da frente
FRENTE_X = 6.5;                // e o x deles nas duas pontas

// extruda um desenho do plano x-z ao longo de y (0..d)
module ext_y(d) {
    translate([0, d, 0]) rotate([90, 0, 0]) linear_extrude(d) children();
}

module dentro(b) { translate([b[0], b[1], b[2]]) cube([b[3], b[4], b[5]]); }

// cavidade: perfil recuado 2,4, piso plano em z = HB
module cavidade() {
    translate([0, PT, 0]) ext_y(OB_D - PT - PAR)
        intersection() {
            offset(r = -PAR) perfil();
            translate([-5, HB]) square([PW + 10, PH + 5]);
        }
}

module casca() {
    difference() {
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
        cavidade();
    }
}

// 4 colunas da placa, aparadas no teto da cavidade
module colunas() {
    intersection() {
        union() for (x = postes_x) for (y = postes_y)
            translate([x, y, HB]) cylinder(d = 6.4, h = 40);
        cavidade();
    }
}

module corpo() {
    difference() {
        union() { casca(); colunas(); }
        for (x = postes_x) for (y = postes_y) {
            translate([x, y, HB + 0.2]) cylinder(d = 1.9, h = 4.2);   // M2 da placa
            translate([x, y, 60]) cylinder(d = 2.6, h = 40);          // piloto M3 de cima
        }
    }
}

// --- peças ------------------------------------------------------------------
module peca_base() {
    difference() {
        union() {
            intersection() {
                translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
                dentro([-1, -1, -1, PW + 2, OB_D + 2, HB + 1]);
            }
            colunas();
        }
        for (x = postes_x) for (y = postes_y) {
            translate([x, y, HB + 0.2]) cylinder(d = 1.9, h = 4.2);
            translate([x, y, 60]) cylinder(d = 2.6, h = 40);
        }
    }
}

// duas buchas horizontais na lateral esquerda (x 6,5), y de PT a PT+6
module buchas_frente() {
    for (z = FRENTE_Z)
        translate([FRENTE_X, PT, z]) rotate([-90, 0, 0]) cylinder(d = 7.0, h = 6.5);
}

module peca_lado(sinal) {
    mirror([sinal < 0 ? 1 : 0, 0, 0]) {
        difference() {
            union() {
                intersection() {
                    corpo();
                    dentro([-1, PT, HB, XL + 1, OB_D, ZL - HB + 1]);
                }
                buchas_frente();
            }
            for (z = FRENTE_Z)
                translate([FRENTE_X, PT - 0.1, z]) rotate([-90, 0, 0]) cylinder(d = 2.6, h = 7.0);
        }
    }
}

module peca_traseira() { intersection() { corpo(); dentro([-1, OB_D - PAR, HB, PW + 2, PAR + 2, PH + 2]); } }

module peca_tampa_topo() {
    difference() {
        intersection() {
            corpo();
            dentro([-1, PT + CL, ZL, PW + 2, OB_D - PT - PAR - CL, PH + 2]);
        }
        // só o furo: o topo é curvo, cabeça de M3 assentada direto
        for (x = postes_x) for (y = postes_y)
            translate([x, y, -1]) cylinder(d = 3.4, h = PH + 2);
    }
}

if      (parte == "base")       peca_base();
else if (parte == "traseira")   peca_traseira();
else if (parte == "lado_esq")   peca_lado(-1);
else if (parte == "lado_dir")   peca_lado(1);
else if (parte == "tampa_topo") peca_tampa_topo();
else                            corpo();
