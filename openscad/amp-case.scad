// Gabinete para a placa YS-S100L (2.1, 50+50+100 W)
// Reconstrução paramétrica a partir do case guppyk2 (thing:4743037, CC BY-NC):
// mesma linguagem (cantos arredondados, tampa parafusada, nervuras no topo), envelope novo.
//
// z = 0 é a face INTERNA do piso. A placa assenta em elev, encostada na parede
// frontal e na parede esquerda. O eixo dos pots fica em alt_int/2.
//
// v2: torre de parafuso DENTRO da caixa (crescendo da parede, meia-lua, só até a
// altura do eixo dos knobs). Nada de boss aparecendo por fora.

/* [Modo] */
parte = "montado";              // ["corpo", "tampa", "montado"]

/* [Placa e envelope interno] */
placa_w = 95.0;                 // borda esquerda da placa = x 0
placa_d = 71.0;                 // borda frontal da placa = y 0
alt_int = 27.4;                 // piso interno -> face inferior da tampa
elev    = 1.2;                  // placa acima do piso (= folga da tampa)

/* [Paredes] */
parede  = 3.0;
piso    = 2.4;
tampa_t = 2.6;
folga_l = 0.9;                  // folga atrás/direita, tomada pelos batentes
folga_p = 0.15;                 // folga entre batente e placa

/* [Frente: 5 pots] */
eixo_z  = 13.7;
knobs_x = [12.0, 32.0, 50.0, 68.5, 86.3];   // da borda esquerda da placa
furo_d  = 8.4;                  // rosca (A) + 0,4 — A ainda não medido
spot_d  = 13.0;                 // spot-face da porca AF10
spot_p  = 0.0;                  // profundidade do spot-face (0 = face plana)

/* [Traseira — medidas da troca, a conferir com o conector na mão] */
janela     = [6.0, 78.0, 1.0, 13.2];  // x0, x1, z0, z1 — conectores da placa
gx12_d     = 12.2;              // furo do GX12 (Ø12 + folga)
gx12_x     = 87.0;
gx12_z     = 18.0;
banana_f   = 8.2;               // furo da banana 4 mm
banana_p   = 14.0;              // passo entre as duas bananas
banana_x   = [6.0, 6.0 + 14.0, 6.0 + 2*14.0, 6.0 + 3*14.0];
banana_z   = 6.0;

/* [Fixação M3 roscando no plástico] */
par_d    = 3.4;
par_cs_d = 6.4;
piloto_d = 2.5;
piloto_h = 11.0;                // da parede do piso até o topo do piloto
boss_d   = 6.5;
boss_ins = 1.2;                 // centro do boss para dentro da cavidade
boss_y   = [15.0, 56.0];

$fn = 72;
eps = 0.01;

cav_w = placa_w + folga_l;
cav_d = placa_d + folga_l;
bossx = [-boss_ins, cav_w + boss_ins];
r_boss = boss_d / 2;

function kw(i) = knobs_x[i];

module planta(h) {              // contorno externo: retângulo + parede
  linear_extrude(h) offset(r = parede) square([cav_w, cav_d]);
}

module torres() {               // torre meia-lua apoiada na parede lateral
  for (bx = bossx, by = boss_y) translate([bx, by, 0])
    intersection() {
      cylinder(d = boss_d, h = eixo_z);
      translate([bx > 0 ? -r_boss : 0, -r_boss, 0]) cube([r_boss, boss_d, 50]);
    }
}

module corpo() {
  difference() {
    union() {
      translate([0, 0, -piso]) planta(alt_int + piso);
      torres();
      // batentes que posicionam a placa: direita e traseira (entram 0,3 na parede)
      translate([placa_w + folga_p, -0.3, elev])
        cube([folga_l - folga_p + 0.3, cav_d + 0.6, alt_int - elev]);
      translate([-0.3, placa_d + folga_p, elev])
        cube([cav_w + 0.6, folga_l - folga_p + 0.3, alt_int - elev]);
      // apoio da placa: duas ripas rentes às paredes
      for (x = [-0.6, placa_w - 2.4]) translate([x, 2, -0.4]) cube([3.0, placa_d - 4, elev + 0.4]);
    }
    translate([0, 0, -eps]) cube([cav_w, cav_d, alt_int + 2*eps]);          // cavidade
    for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z]) rotate([-90, 0, 0])
      cylinder(d = furo_d, h = parede + 2*eps);                            // furo do pot
    if (spot_p > 0) for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z])
      rotate([-90, 0, 0]) cylinder(d = spot_d, h = spot_p + eps);
    translate([janela[0], cav_d - eps, janela[2]])                          // janela traseira
      cube([janela[1] - janela[0], parede + 2*eps, janela[3] - janela[2]]);
    translate([gx12_x, cav_d + parede + eps, gx12_z]) rotate([90, 0, 0])    // GX12 (fonte)
      cylinder(d = gx12_d, h = parede + 2*eps);
    for (x = banana_x) translate([x, cav_d + parede + eps, banana_z]) rotate([90, 0, 0])
      cylinder(d = banana_f, h = parede + 2*eps);                           // bananas
    for (bx = bossx, by = boss_y) translate([bx, by, piloto_h - (piloto_h - piso) + 0])
      cylinder(d = piloto_d, h = piloto_h - piso + eps);                    // piloto M3
  }
}

module tampa() {
  translate([0, 0, alt_int]) difference() {
    union() {
      planta(tampa_t);
      for (y = [10 : 10 : cav_d - 10])                       // nervuras do topo
        translate([0, y, tampa_t - eps]) cube([cav_w, 3.0, 2.4 + eps]);

    }
    translate([5, 5, tampa_t - 0.7]) cube([cav_w - 10, cav_d - 10, 1.4]);   // painel rebaixado
    for (bx = bossx, by = boss_y) {
      translate([bx, by, -1]) cylinder(d = par_d, h = tampa_t + 3);
      translate([bx, by, tampa_t - 1.7]) cylinder(d1 = par_d, d2 = par_cs_d, h = 1.7 + eps);
    }
  }
}

if (parte == "corpo") corpo();
else if (parte == "tampa") tampa();
else { corpo(); tampa(); }
