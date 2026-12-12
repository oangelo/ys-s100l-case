// Gabinete para a placa YS-S100L (2.1, 50+50+100 W)
// Reconstrução paramétrica a partir do case guppyk2 (thing:4743037, CC BY-NC).
//
// z = 0  -> face INTERNA do piso.  A placa assenta em elev, encostada na parede
// frontal (y=0) e na parede esquerda (x=0).  Eixo dos pots em alt_int/2 = 13,7.
//
// v3 (12/12/2026)
//  - traseira FECHADA: galeria de fiação de 12 mm atrás da placa, painel liso
//  - painel traseiro em uma linha só (z = banda_z): tecla KCD1, DC jack, 4 bananas
//  - tampa lisa com ventilação em colmeia (sem nervuras aparentes)
//  - torre de parafuso dentro da caixa, meia-lua crescendo da parede, só até o eixo

/* [Modo] */
parte = "montado";              // ["corpo", "tampa", "montado"]

/* [Placa e envelope interno] */
placa_w = 95.0;                 // borda esquerda da placa = x 0
placa_d = 71.0;                 // borda frontal da placa = y 0
alt_int = 27.4;                 // piso interno -> face inferior da tampa
elev    = 1.2;                  // placa acima do piso
galeria = 12.0;                 // fiação atrás da placa (0 = colar na placa)

/* [Paredes] */
parede  = 3.0;
piso    = 2.4;
tampa_t = 2.6;
folga_l = 0.9;                  // folga à direita dentro do berço
folga_p = 0.15;                 // folga entre batente e placa

/* [Frente: 5 pots] */
eixo_z  = 13.7;
knobs_x = [12.0, 32.0, 50.0, 68.5, 86.3];   // da borda esquerda da placa
furo_d  = 8.4;                  // rosca (A) + 0,4 — A ainda não medido
spot_d  = 13.0;
spot_p  = 0.0;

/* [Painel traseiro — uma linha em z = banda_z] */
banda_z  = 19.5;                // acima dos bornes da placa (topo ~12)
kcd_w    = 19.0;                // recorte da tecla KCD1 (corpo 21 x 15)
kcd_h    = 13.0;
kcd_x    = 5.0;                 // borda esquerda do recorte
dc_d     = 11.0;                // furo do DC jack de painel (DC-099 = 11)
dc_x     = 34.0;                // centro
banana_f = 8.2;                 // furo da banana 4 mm
banana_x = [50.0, 62.0, 74.0, 86.0];   // centros, passo 12

/* [Ventilação do topo] */
aro    = 6.0;                   // material entre o último furo e a borda
hd     = 5.0;                   // Ø dos furos
pitch  = 7.6;                   // passo da colmeia
hn     = 1.2;                   // profundidade do chanfro
tana   = 0.7;                   // tan(45)/2 do chanfro em V

/* [Fixação M3 roscando no plástico] */
par_d    = 3.4;
par_cs_d = 6.4;
piloto_d = 2.5;
piloto_h = 11.0;
boss_d   = 6.5;
boss_ins = 1.2;
boss_y   = [15.0, 56.0];

$fn = 72;
eps = 0.01;

cav_w  = placa_w + folga_l;
cav_d  = placa_d + galeria;     // a galeria é interna: a parede traseira recua
bossx  = [-boss_ins, cav_w + boss_ins];
r_boss = boss_d / 2;

function kw(i) = knobs_x[i];

module planta(h) {
  linear_extrude(h) offset(r = parede) square([cav_w, cav_d]);
}

module torres() {               // meia-lua encostada na parede, até a altura do eixo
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
      // batente traseiro baixo: empurra a placa para a frente sem tocar nos bornes
      translate([-0.3, placa_d + folga_p, elev]) cube([cav_w + 0.6, 0.6, 1.4]);
      // batente lateral direito
      translate([placa_w + folga_p, -0.3, elev])
        cube([folga_l - folga_p + 0.3, cav_d + 0.6, alt_int - elev]);
      // apoio da placa: duas ripas rentes às paredes
      for (x = [-0.6, placa_w - 2.4]) translate([x, 2, -0.4]) cube([3.0, placa_d - 4, elev + 0.4]);
    }
    translate([0, 0, -eps]) cube([cav_w, cav_d, alt_int + 2*eps]);          // cavidade
    for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z]) rotate([-90, 0, 0])
      cylinder(d = furo_d, h = parede + 2*eps);                            // furo do pot
    if (spot_p > 0) for (i = [0:4]) translate([kw(i), -parede - eps, eixo_z])
      rotate([-90, 0, 0]) cylinder(d = spot_d, h = spot_p + eps);
    // --- painel traseiro ---
    translate([kcd_x, cav_d - eps, banda_z - kcd_h/2])                      // tecla KCD1
      cube([kcd_w, parede + 2*eps, kcd_h]);
    translate([dc_x, cav_d + parede + eps, banda_z]) rotate([90, 0, 0])     // DC jack
      cylinder(d = dc_d, h = parede + 2*eps);
    for (x = banana_x) translate([x, cav_d + parede + eps, banda_z]) rotate([90, 0, 0])
      cylinder(d = banana_f, h = parede + 2*eps);                           // bananas
    for (bx = bossx, by = boss_y) translate([bx, by, piso])
      cylinder(d = piloto_d, h = piloto_h - piso + eps);                    // piloto M3
  }
}

// ---- ventilação do topo: colmeia com chanfro
module holes() {
  e = aro;
  for (y = [e + hd/2 : pitch : cav_d - e - hd/2])
    for (x0 = [e + hd/2 : pitch : cav_w - e - hd/2])
      translate([x0 + ((round((y - e - hd/2) / pitch) % 2) * pitch/2), y, -1])
        if ($children == 0) {
          cylinder(d = hd, h = tampa_t + 2, $fn = 32);
          translate([0, 0, tampa_t - hn]) cylinder(d1 = hd, d2 = hd + 2*tana, h = hn + eps, $fn = 32);
        }
}

module tampa() {
  translate([0, 0, alt_int]) difference() {
    planta(tampa_t);
    holes();
    for (bx = bossx, by = boss_y) {
      translate([bx, by, -1]) cylinder(d = par_d, h = tampa_t + 3);
      translate([bx, by, tampa_t - 1.7]) cylinder(d1 = par_d, d2 = par_cs_d, h = 1.7 + eps);
    }
  }
}

if (parte == "corpo") corpo();
else if (parte == "tampa") tampa();
else { corpo(); tampa(); }
