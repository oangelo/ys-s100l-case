// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L)
//
// A case INTEIRA tem a forma da frente: o corpo é a silhueta de perfil-v2.scad
// extrudada na profundidade, com casca de 2,4.  Visto de frente não existe
// linha reta — a borda de baixo é a curva da frente, e a de cima também.
// O fundo acompanha a curva e a caixa apoia nas duas pontas da curva.
//
// Referencial: y = 0 é a face externa da frente; z = 0 é o ponto mais baixo.
//   tampa frontal  y 0..2,4  · a mesma silhueta, 2,4 de espessura
//   casca          parede e piso 2,4 · piso interno plano em z 2,4
//   placa          95,3 × 70,4 em z 6,4..7,4 (postes de 4,0 sobre o piso)
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

OB_D   = 89.0;   // profundidade externa
HB     = 2.4;    // parede e piso
PT     = 2.4;    // espessura da tampa frontal
PAR    = 2.4;    // parede da casca
HTOP   = PH;     // topo = topo do perfil

PLACA_Y0 = 13.5;   // borda frontal da placa maior (provisório)

postes_x = [8.675 + 2.2, 8.675 + 93.1];
postes_y = [PLACA_Y0 + 7.6, PLACA_Y0 + 68.4];

// extruda um desenho do plano x-z ao longo de y (0..d)
module ext_y(d) {
    translate([0, d, 0]) rotate([90, 0, 0]) linear_extrude(d) children();
}

module casca() {
    difference() {
        translate([0, PT, 0]) ext_y(OB_D - PT) perfil();

        // cavidade: perfil recuado 2,4, com piso plano em z = HB
        translate([0, PT + PAR, 0]) ext_y(OB_D - PT - 2*PAR)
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

corpo();
