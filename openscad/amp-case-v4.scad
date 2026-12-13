// Gabinete YS-S100L — v4 "chassi" (6 peças), 13/12/2026
// Divisão: base + 2 laterais + frente + traseira + tampa (+ 5 knobs + 4 pés).
//
// eixos: x = largura, y = profundidade (0 = FACE FRONTAL), z = altura (0 = piso)
//
// Regra de montagem (tudo começa em y = TF, a chapa frontal fecha a frente):
//   frente  -> chapa 2,4 mm = face frontal; 4 M2 nos topos das laterais
//   laterais-> painel de 4 mm com aletas na face externa; entram nas canaletas
//              de 1,2 mm da base e da tampa
//   traseira-> painel de 3 mm entre as laterais, nas mesmas canaletas
//   base    -> piso com os 4 postes da placa e os rebaixos dos pés
//   tampa   -> fendas de ventilação + 4 M3 nas arestas das laterais
//
// Peças: parte = "base" | "lado_esq" | "lado_dir" | "frente" | "traseira" |
//                "tampa" | "knob" | "pe" | "montado"

parte = "montado";

/* [Envelope] */
W  = 108.5;   // largura externa
D  = 89.0;    // profundidade externa
HB = 32.6;    // altura do corpo (sem tampa)
TL = 2.6;     // tampa
TB = 2.4;     // piso
TS = 4.0;     // lateral
TK = 3.0;     // traseira
TF = 2.4;     // chapa frontal
GR = 1.2;     // profundidade da canaleta
CL = 0.15;    // folga da canaleta

/* [Placa] */
placa_w = 95.3;   // medido 13/12
placa_h = 25.0;   // provisório (falta a altura com dissipador)
placa_d = 70.4;   // medido 13/12
elev    = 4.0;
furo_pl = 1.9;
// medido 13/12 (periferia a periferia): 88,9 na largura e 58,8 na profundidade;
// 1,0 mm da periferia à borda traseira da placa. Com furo Ø2:
//   X: centros a 90,9 -> 2,2 de cada borda lateral
//   Y: centros a 60,8 -> 68,4 da borda frontal (traseira) e 7,6 da frontal
m2_pos  = [[2.2, 7.6], [93.1, 7.6], [2.2, 68.4], [93.1, 68.4]];

xi0 = TS + 0.05;               // face interna da lateral esquerda
xf  = W - TS - 0.05;
yb  = D - TK;
yi0 = TF;
cav_w = xf - xi0;              // 100,4
cav_d = yb - yi0;              // 83,6

placa_x = xi0 + (cav_w - placa_w)/2;   // 6,75
placa_y = yi0 + 0.6;                   // 3,0
eixo_z  = TB + elev + placa_h/2;       // 18,9

/* [Frente] */
knobs_x = [12.0, 32.0, 50.0, 68.5, 86.3];  // da borda esquerda da PLACA
furo_d  = 8.4;
spot_d  = 13.0;

/* [Traseira] */
banda_z = TB + 17.1;
kcd_w = 19.0; kcd_h = 13.0; kcd_x = 6.0;
xt60_w = 16.2; xt60_h = 8.4; xt60_x = 38.1; xt60_furo = 2.7; xt60_p = 20.0;
rca_f = 8.2; rca_x = [55.0, 70.0, 85.0];

/* [Aletas] */
aleta_w = 2.0;
aleta_p = 3.5;
aleta_d = 1.2;
aleta_y0 = 8.0;
aleta_y1 = 81.0;

/* [Ventilação: fendas] */
fenda_w = 3.0;
fenda_l = 22.0;
fenda_g = 9.0;      // passo dentro do grupo
fenda_s = 26.0;     // passo entre grupos

/* [Knob] */
knob_d = 15.0;
knob_h = 11.0;
knob_furo = 6.15;
knob_flat = 0.6;

/* [Pés] */
pe_d = 12.0;
pe_h = 3.0;
pe_pos = [[8, 8], [W - 8, 8], [8, D - 8], [W - 8, D - 8]];

/* [Parafusos] */
par_frente_x = [3.0, W - 3.0];
par_frente_z = [6.5, HB - 6.5];
par_tampa_y  = [14.0, D - 14.0];

$fn = 64;
eps = 0.01;

/* ---------------------------------------------------------------- base */
module base() {
  difference() {
    union() {
      translate([0, TF, 0]) cube([W, D - TF, TB]);
      for (p = m2_pos) translate([placa_x + p[0], placa_y + p[1], TB - 0.3])
        cylinder(d = 6.4, h = elev + 0.3);
    }
    // canaletas das laterais e da traseira (abertas na face de cima)
    translate([-eps, TF, TB - GR]) cube([TS + CL, D - TF + eps, GR + eps]);
    translate([W - TS - CL, TF, TB - GR]) cube([TS + CL + eps, D - TF + eps, GR + eps]);
    translate([0, yb - CL, TB - GR]) cube([W, TK + CL + eps, GR + eps]);
    // piloto M2 nos postes
    for (p = m2_pos) translate([placa_x + p[0], placa_y + p[1], TB + elev - 3.5])
      cylinder(d = furo_pl, h = 3.5 + eps);
    // rebaixo dos pés (1 mm)
    for (p = pe_pos) translate([p[0], p[1], -eps]) cylinder(d = pe_d, h = 1.0 + eps);
  }
}

/* ------------------------------------------------------------- laterais */
module lado(sinal) {
  x0 = sinal < 0 ? 0 : W - TS;
  difference() {
    union() {
      translate([x0, TF, TB - GR]) cube([TS, D - TF, HB - TB + GR]);
    }
    // aletas na face externa
    for (z = [TB + 3.0 : aleta_p : HB - 4.0])
      translate([sinal < 0 ? -eps : W - aleta_d, aleta_y0, z])
        cube([aleta_d + eps, aleta_y1 - aleta_y0, aleta_w]);
    // 4 pilotos M2 (chapa frontal) no topo dianteiro
    for (z = par_frente_z)
      translate([sinal < 0 ? par_frente_x[0] : W - par_frente_x[0], TF - 8, z])
        rotate([-90, 0, 0]) cylinder(d = 1.7, h = 8 + eps);
    // 2 pilotos M3 (tampa) na aresta superior
    for (y = par_tampa_y)
      translate([sinal < 0 ? TS/2 : W - TS/2, y, HB - 8]) cylinder(d = 2.5, h = 8 + eps);
  }
}

/* ---------------------------------------------------------------- frente */
module frente() {
  difference() {
    translate([0.3, 0, 0.3]) cube([W - 0.6, TF, HB - 0.6]);
    for (i = [0:4]) {
      translate([placa_x + knobs_x[i], -eps, eixo_z]) rotate([-90, 0, 0])
        cylinder(d = furo_d, h = TF + 2*eps);
      translate([placa_x + knobs_x[i], -eps, eixo_z]) rotate([-90, 0, 0])
        cylinder(d1 = spot_d, d2 = furo_d, h = min(1.2, TF - 0.4));
    }
    for (z = par_frente_z, x = par_frente_x)
      translate([x, -eps, z]) rotate([-90, 0, 0]) cylinder(d = 2.3, h = TF + 2*eps);
  }
}

/* -------------------------------------------------------------- traseira */
module traseira() {
  difference() {
    translate([xi0, yb, TB]) cube([cav_w, TK, HB - TB]);
    translate([placa_x + kcd_x, yb - eps, banda_z - kcd_h/2])
      cube([kcd_w, TK + 2*eps, kcd_h]);
    translate([placa_x + xt60_x - xt60_w/2, yb - eps, banda_z - xt60_h/2])
      cube([xt60_w, TK + 2*eps, xt60_h]);
    for (dx = [-xt60_p/2, xt60_p/2])
      translate([placa_x + xt60_x + dx, yb - eps, banda_z]) rotate([-90, 0, 0])
        cylinder(d = xt60_furo, h = TK + 2*eps);
    for (x = rca_x) translate([placa_x + x, yb - eps, banda_z]) rotate([-90, 0, 0])
      cylinder(d = rca_f, h = TK + 2*eps);
  }
}

/* ----------------------------------------------------------------- tampa */
module tampa() {
  difference() {
    translate([0, TF, HB]) cube([W, D - TF, TL]);
    // canaletas de encaixe
    translate([-eps, TF, HB - eps]) cube([TS + CL, D - TF + eps, GR + eps]);
    translate([W - TS - CL, TF, HB - eps]) cube([TS + CL + eps, D - TF + eps, GR + eps]);
    translate([0, yb - CL, HB - eps]) cube([W, TK + CL + eps, GR + eps]);
    // fendas de ventilação: 3 grupos de 3
    for (g = [0:2]) for (i = [0:2])
      translate([16 + g*fenda_s + i*fenda_g, (D - fenda_l)/2, HB - eps])
        cube([fenda_w, fenda_l, TL + 2*eps]);
    // 4 M3 escareados nas arestas das laterais
    for (x = [TS/2, W - TS/2], y = par_tampa_y) {
      translate([x, y, HB - eps]) cylinder(d = 3.4, h = TL + 2*eps);
      translate([x, y, HB + TL - 1.7]) cylinder(d1 = 3.4, d2 = 6.4, h = 1.7 + eps);
    }
  }
}

/* ------------------------------------------------------------------ knob */
module knob() {
  difference() {
    union() {
      cylinder(d = knob_d, h = knob_h - 1.2);
      translate([0, 0, knob_h - 1.2]) cylinder(d1 = knob_d, d2 = knob_d - 2.4, h = 1.2 + eps);
    }
    translate([0, 0, -eps]) cylinder(d = knob_furo, h = knob_h + 2*eps);
    translate([0, knob_furo/2 - knob_flat, -eps])
      cube([knob_furo, 2, knob_h + 2*eps], center = false);
    // linha indicadora: entalhe na saia
    translate([-0.6, knob_d/2 - 1.3, 1.4]) cube([1.2, 1.4, knob_h - 3.0]);
  }
}

module pe() {
  difference() {
    union() {
      cylinder(d = pe_d, h = pe_h);
      translate([0, 0, pe_h - eps]) cylinder(d = 10.0, h = 1.0 + eps);
    }
    translate([0, 0, -eps]) cylinder(d = 2.2, h = pe_h + 2*eps);
  }
}

/* --------------------------------------------------------------- montado */
module montado() {
  base();
  lado(-1);
  lado(1);
  frente();
  traseira();
  tampa();
  for (i = [0:4]) translate([placa_x + knobs_x[i], 0, eixo_z])
    rotate([90, 0, 0]) knob();
  for (p = pe_pos) translate([p[0], p[1], 0]) pe();
  color("SteelBlue") translate([placa_x, placa_y, TB + elev]) cube([placa_w, placa_d, placa_h]);
}

if      (parte == "base")     base();
else if (parte == "lado_esq") lado(-1);
else if (parte == "lado_dir") lado(1);
else if (parte == "frente")   frente();
else if (parte == "traseira") traseira();
else if (parte == "tampa")    tampa();
else if (parte == "knob")     knob();
else if (parte == "pe")       pe();
else montado();
