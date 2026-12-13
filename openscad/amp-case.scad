// Gabinete para a placa YS-S100L (2.1, 50+50+100 W)
// Reconstrução paramétrica a partir do case guppyk2 (thing:4743037, CC BY-NC).
//
// z = 0  -> face INTERNA do piso.  Eixo dos pots em elev + placa_h/2 = 16,5.
//
// v3.1 (12/12/2026) — correção dos pilares
//   Torrem precisa de material DENTRO da cavidade para ter rosca. Como a placa
//   ocupava 95 dos 95,9 disponíveis, a torre caía fora da cavidade e sumia no
//   corte. O berço agora tem 3,75 mm à esquerda e 0,9 à direita: as torres ficam
//   centradas na face interna das paredes (prote gem 3,25) e a placa assenta em
//   x0p = 3,75 — 0,5 mm de folga. A cavidade é cortada ANTES de somar as torres.

/* [Modo] */
parte = "montado";              // ["corpo", "tampa", "montado"]

/* [Placa e envelope interno] */
placa_w = 95.0;
placa_h = 25.0;                 // topo da placa em elev + placa_h
placa_d = 71.0;
elev    = 4.0;                  // altura dos postes de fixação
alt_int = elev + placa_h + 1.2; // 30,2 — 1,2 mm de folga para a tampa

galeria = 12.0;                 // fiação atrás da placa
x0p     = 3.75;                 // borda esquerda da placa (= protusão da torre + 0,5)

/* [Paredes] */
parede  = 3.0;
piso    = 2.4;
tampa_t = 2.6;
folga_d = 3.75;                 // simétrica: a torre da direita também come 3,25
folga_p = 0.15;

/* [Frente: 5 pots] */
eixo_z  = elev + placa_h/2;     // eixo dos pots, 16,5
knobs_x = [12.0, 32.0, 50.0, 68.5, 86.3];   // da borda esquerda da placa
furo_d  = 8.4;
spot_d  = 13.0;
spot_p  = 0.0;

/* [Painel traseiro — uma linha em z = banda_z] */
banda_z  = 19.5;
kcd_w    = 19.0;
kcd_h    = 13.0;
kcd_x    = 6.0;                 // da borda esquerda da placa
// XT60E-M de embutir (Amass) — fonte 12 V / 16,7 A
xt60_w    = 16.2;               // recorte (corpo 16,0 x 8,0 + folga)
xt60_h    = 8.4;
xt60_x    = 38.1;               // centro do recorte, da borda esquerda da placa
xt60_furo = 2.7;                // parafusos M2,5, porca por dentro
xt60_p    = 20.0;               // distância entre furos
rca_f = 8.2;                    // RCA de painel com rosca M8 (M9,5 -> trocar para 9.5)
rca_x = [55.0, 70.0, 85.0];     // um por caixa: L, R e sub

/* [Ventilação do topo] */
aro    = 6.0;
hd     = 5.0;
pitch  = 7.6;
hn     = 1.2;
tana   = 0.7;

/* [Fixação M3 roscando no plástico] */
par_d    = 3.4;
par_cs_d = 6.4;
piloto_d = 2.5;
piloto_h = 11.0;
boss_d   = 6.5;
boss_y   = [15.0, 56.0];

/* [Fixação da placa na base: 4 postes com parafuso M2, como na referência] */
m2_d    = 6.4;                  // diâmetro do poste (referência: 6,4)
m2_furo = 1.9;                  // piloto do parafuso autoatarraxante M2
m2_prof = 3.5;                  // profundidade da rosca (referência: 3,0)
m2_pos  = [[5.0, 5.0], [90.0, 5.0], [5.0, 66.0], [90.0, 66.0]];  // PROVISÓRIO: medir na placa

/* [Torres do M3 da tampa: boss curto no topo, apoiado por cunha] */
m3_h    = 11.5;                 // altura do boss, a partir de alt_int
cunha_h = 3.25;                 // perna vertical da cunha (45° com a protusão de r_boss)

$fn = 72;
eps = 0.01;

r_boss = boss_d / 2;
cav_w  = x0p + placa_w + folga_d;
cav_d  = placa_d + galeria;
bossx  = [0, cav_w];            // centro da torre na face interna da parede

function kw(i) = x0p + knobs_x[i];

module planta(h) {
  linear_extrude(h) offset(r = parede) square([cav_w, cav_d]);
}

module vazada() {               // paredes + piso, já escavados
  difference() {
    translate([0, 0, -piso]) planta(alt_int + piso);
    translate([0, 0, -eps]) cube([cav_w, cav_d, alt_int + 2*eps]);
  }
}

module torres() {               // boss cilíndrico, pé cortado em rampa de 45° até a parede
  for (bx = bossx, by = boss_y) translate([bx, by, alt_int - m3_h])
    intersection() {
      translate([0, 0, -cunha_h]) cylinder(d = boss_d, h = m3_h + cunha_h + eps);
      // rampa: material acima da linha de 45° que sobe para dentro da cavidade
      translate([0, r_boss, 0]) rotate([90, 0, 0]) linear_extrude(height = boss_d)
        polygon(bx > 0 ? [[0, -cunha_h], [-60, 60], [0, 60]]
                       : [[0, -cunha_h], [60, 60], [0, 60]]);
      // meia-lua: só a metade que entra na cavidade
      translate([bx > 0 ? -r_boss : 0, -r_boss, -cunha_h - 1])
        cube([r_boss, boss_d, m3_h + cunha_h + 2]);
    }
}

module corpo() {
  difference() {
    union() {
      vazada();
      torres();
      // 4 postes de fixação da placa (parafuso M2 por cima)
      for (p = m2_pos) translate([x0p + p[0], p[1], -0.3]) cylinder(d = m2_d, h = elev + 0.3);
    }
    for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z]) rotate([-90, 0, 0])
      cylinder(d = furo_d, h = parede + 2*eps);
    if (spot_p > 0) for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z])
      rotate([-90, 0, 0]) cylinder(d = spot_d, h = spot_p + eps);
    // --- painel traseiro ---
    translate([x0p + kcd_x, cav_d - eps, banda_z - kcd_h/2])
      cube([kcd_w, parede + 2*eps, kcd_h]);
    translate([x0p + xt60_x - xt60_w/2, cav_d - eps, banda_z - xt60_h/2])
      cube([xt60_w, parede + 2*eps, xt60_h]);                               // XT60
    for (dx = [-xt60_p/2, xt60_p/2])
      translate([x0p + xt60_x + dx, cav_d + parede + eps, banda_z]) rotate([90, 0, 0])
        cylinder(d = xt60_furo, h = parede + 2*eps);
    for (x = rca_x) translate([x0p + x, cav_d + parede + eps, banda_z]) rotate([90, 0, 0])
      cylinder(d = rca_f, h = parede + 2*eps);          // 3 RCA: L, R e sub
    for (bx = bossx, by = boss_y) translate([bx, by, alt_int - piloto_h])
      cylinder(d = piloto_d, h = piloto_h + eps);         // piloto aberto no topo da torre
    for (p = m2_pos) translate([x0p + p[0], p[1], elev - m2_prof])
      cylinder(d = m2_furo, h = m2_prof + eps);            // rosca do M2 no poste
  }
}

module holes() {
  e = aro;
  for (y = [e + hd/2 : pitch : cav_d - e - hd/2])
    for (x0 = [e + hd/2 : pitch : cav_w - e - hd/2])
      translate([x0 + ((round((y - e - hd/2) / pitch) % 2) * pitch/2), y, -1]) {
        cylinder(d = hd, h = tampa_t + 2, $fn = 32);
        translate([0, 0, tampa_t - hn]) cylinder(d1 = hd, d2 = hd + 2*tana, h = hn + eps, $fn = 32);
      }
}

module tampa() {
  translate([0, 0, alt_int]) {
    difference() {
      planta(tampa_t);
      holes();
      for (bx = bossx, by = boss_y) {
        translate([bx, by, -1]) cylinder(d = par_d, h = tampa_t + 3);
        translate([bx, by, tampa_t - 1.7]) cylinder(d1 = par_d, d2 = par_cs_d, h = 1.7 + eps);
      }
    }
  }
}

if (parte == "corpo") corpo();
else if (parte == "tampa") tampa();
else { corpo(); tampa(); }
