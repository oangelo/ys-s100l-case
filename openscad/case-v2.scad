// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L), em 5 peças + a frente
//
// A case INTEIRA tem a forma da frente: o corpo é a silhueta de perfil-v2.scad
// extrudada na profundidade, casca de 2,4.  Visto de frente não existe linha
// reta — a borda de baixo é a curva da frente, e a de cima também.
//
// Peças (parte = ...):
//   "base"        faixa de baixo (piso 2,4) + os 4 postes da placa
//   "lado_esq"    parede da ponta esquerda, de x 0 a 12
//   "lado_dir"    parede da ponta direita, de x 95,9 a 107,9
//   "traseira"    parede de trás, y 86,6 a 89
//   "tampa_topo"  faixa de cima (o teto), com 0,15 de folga em volta
//   "montado"     o corpo fechado (conferência)
// A frente é a tampa-v2.scad (y 0..2,4), que fecha o vão da frente.
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   cavidade       y 2,4..86,6 · piso interno plano em z 2,4
//   placa          95,3 × 70,4 em z 6,4..7,4 (postes de 4,0 sobre o piso)
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

parte  = "montado";

OB_D   = 89.0;   // profundidade externa
HB     = 2.4;    // parede e piso
PT     = 2.4;    // espessura da tampa frontal
PAR    = 2.4;    // parede da casca
XL     = 12.0;   // onde a ponta esquerda é cortada
CL     = 0.15;   // folga nas junções

PLACA_Y0 = 13.5;   // borda frontal da placa maior (provisório)

postes_x = [8.675 + 2.2, 8.675 + 93.1];
postes_y = [PLACA_Y0 + 7.6, PLACA_Y0 + 68.4];

// extruda um desenho do plano x-z ao longo de y (0..d)
module ext_y(d) {
    translate([0, d, 0]) rotate([90, 0, 0]) linear_extrude(d) children();
}

// casca: perfil extrudado, oco por dentro com piso plano; a frente fica aberta
module casca() {
    difference() {
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
        translate([0, PT, 0]) ext_y(OB_D - PT - PAR)
            intersection() {
                offset(r = -PAR) perfil();
                translate([-5, HB]) square([PW + 10, PH + 5]);
            }
    }
}

module corpo() {
    difference() {
        union() {
            casca();
            for (x = postes_x) for (y = postes_y)
                translate([x, y, HB]) cylinder(d = 6.4, h = 4.0);
        }
        for (x = postes_x) for (y = postes_y)
            translate([x, y, HB + 0.5]) cylinder(d = 1.9, h = 3.6);
    }
}

module dentro(b) {   // caixa de recorte, com folga opcional
    translate([b[0], b[1], b[2]]) cube([b[3], b[4], b[5]]);
}

module peca_base() {
    difference() {
        union() {
            // faixa de baixo: só a casca externa, sem a cavidade (piso plano em HB)
            intersection() {
                translate([0, PT, 0]) ext_y(OB_D - PT) perfil();
                dentro([-1, -1, -1, PW + 2, OB_D + 2, HB + 1]);
            }
            for (x = postes_x) for (y = postes_y)
                translate([x, y, HB]) cylinder(d = 6.4, h = 4.0);
        }
        for (x = postes_x) for (y = postes_y)
            translate([x, y, HB + 0.5]) cylinder(d = 1.9, h = 3.6);
    }
}
module peca_traseira()   { intersection() { corpo(); dentro([-1, OB_D-PAR, HB, PW+2, PAR+2, PH+2]); } }
module peca_lado_esq()   { intersection() { corpo(); dentro([-1, PT, HB, XL+1, OB_D, PH+2]); } }
module peca_lado_dir()   { intersection() { corpo(); dentro([PW-XL, PT, HB, XL+1, OB_D, PH+2]); } }
module peca_tampa_topo() {
    intersection() {
        corpo();
        dentro([XL+CL, PT+CL, HB+CL, PW-2*XL-2*CL, OB_D-PT-PAR-CL, PH]);
    }
}

if      (parte == "base")       peca_base();
else if (parte == "traseira")   peca_traseira();
else if (parte == "lado_esq")   peca_lado_esq();
else if (parte == "lado_dir")   peca_lado_dir();
else if (parte == "tampa_topo") peca_tampa_topo();
else                            corpo();
