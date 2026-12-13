// ---------------------------------------------------------------------------
// case-v2.scad — corpo da case v2 (YS-S100L)
//
// Método: a frente é UMA silhueta (perfil-v2.scad). A tampa frontal é essa
// silhueta em 2,4 de espessura; a base, as laterais e a tampa de cima são
// cortadas pelo mesmo contorno, então a frente fecha sem degrau.
//
// Referencial: y = 0 é a face externa da frente; z = 0 é a face externa de baixo.
//   tampa frontal  y 0..2,4   · perfil de z 2,1 a 25,4
//   base           y 0..89    · 2,4 de espessura
//   parede         4,0
//   placa          95,3 × 70,4 em z 6,4..7,4 (postes de 4,0 sobre o piso 2,4)
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

OB_W = 108.5;   // largura externa
OB_D = 89.0;    // profundidade externa
HB   = 2.4;     // espessura da base
PT   = 2.4;     // espessura da tampa frontal
PAR  = 4.0;     // espessura das paredes
HTOP = 25.4;    // topo do corpo (= 2,1 + 23,3)

PLACA_Y0 = 13.5;   // borda frontal da placa maior (provisório)

postes_x = [8.675 + 2.2, 8.675 + 93.1];
postes_y = [PLACA_Y0 + 7.6, PLACA_Y0 + 68.4];

// --- 2D: faixa da frente abaixo do perfil (o que a base preenche) -----------
function zfundo(x) =
    (x <= PR)      ? PZC - sqrt(max(PR*PR - (x - PR)*(x - PR), 0))
  : (x >= PW - PR) ? PZC - sqrt(max(PR*PR - (x - PW + PR)*(x - PW + PR), 0))
  : pbot(x);

module faixa_frente() {
    N = 480;
    curva = [for (i = [0:N]) let (x = PW * i / N) [x, zfundo(x) + PZ0]];
    polygon(points = concat([[0, 0]], curva, [[PW, 0]]));
}

// extruda um desenho feito no plano x-z ao longo de y (0..d)
module ext_y(d) {
    translate([0, d, 0]) rotate([90, 0, 0]) linear_extrude(d) children();
}

module placa_arredondada(w, d, r) {
    hull() for (x = [r, w - r]) for (y = [r, d - r]) translate([x, y]) circle(r);
}

// --- base -------------------------------------------------------------------
module concha_base() {
    difference() {
        union() {
            translate([0, PT, 0])
                linear_extrude(HB) placa_arredondada(OB_W, OB_D - PT, 3);
            ext_y(PT + 0.2) faixa_frente();   // 0,2 de sobreposição para a união
        }
        // canaletas (2 de largura, 2 de profundidade)
        for (x = [1.0, OB_W - 3.0])
            translate([x, PT, HB - 2]) cube([2, OB_D - PT - 1, 2.01]);
        translate([1, OB_D - 3, HB - 2]) cube([OB_W - 2, 2, 2.01]);
    }
}

module base() {
    difference() {
        union() {
            concha_base();
            for (x = postes_x) for (y = postes_y)
                translate([x, y, HB]) cylinder(d = 6.4, h = 4.0);
        }
        for (x = postes_x) for (y = postes_y)
            translate([x, y, HB + 0.5]) cylinder(d = 1.9, h = 3.6);
    }
}

base();
