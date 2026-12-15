// ---------------------------------------------------------------------------
// placa-referencia.scad — modelo 3D da placa do YS-S100L para servir de
// referência ao gabinete (v4). NÃO é peça para imprimir: é o "fantasma" do
// hardware, com as cotas medidas na bancada.
//
// Medido (13/12/2026):
//   placa maior      95,3 x 70,4 x 1,0   furos M2 em 88,9 x 58,8 (periferia)
//   placota dos pots 95,3 x 23,3 x 1,0   (largura ainda em dúvida: 94,0?)
//   pots             caixas verdes: volume 12,0; demais 9,5
//                    centros 8,15 / 26,05 / 43,95 / 61,85 / 83,00 (da borda esq.)
//   placa maior      face de cima 18 mm abaixo do topo da placota
//
// Provisório (falta medir): altura do eixo na placota, profundidade e altura
// das caixas dos pots, Ø e comprimento do eixo.
// ---------------------------------------------------------------------------

parte = "montado";   // montado | placa | placota | pot_grande | pot_pequeno

placa_w   = 95.3;
placa_d   = 70.4;
placa_e   = 1.0;

// furos M2 da placa maior, medidos da borda esq./frontal
m2 = [[2.2, 7.6], [93.1, 7.6], [2.2, 68.4], [93.1, 68.4]];
m2_d = 2.0;

poste_h   = 4.0;    // altura dos postes do case (piso -> face de baixo da placa)
montagem_x = 7.8;   // posicao da montagem no case (x da borda esq. da placa/placota)
                    // placa CENTRADA no painel de 110,9 (15/12/2026): os 4 M3 da
                    // frente exigem bucha entre a placota e a face reta da lateral
                    // (com 9,875 nao cabia a direita). Knobs ficam 2,075 a esquerda.

plac_w    = 95.3;
plac_h    = 23.3;
plac_e    = 1.0;
topo      = 18.0;   // topo da placota -> face de cima da placa maior

pots = [[8.15, 9.5], [26.05, 9.5], [43.95, 9.5], [61.85, 9.5], [83.00, 12.0]];
pot_d     = 9.5;    // PROVISÓRIO: profundidade da caixa
pot_h     = 10.0;   // PROVISÓRIO: altura da caixa acima da placota
eixo_d    = 6.0;    // PROVISÓRIO
eixo_c    = 7.0;    // PROVISÓRIO: quanto o eixo sobressai para a frente
eixo_z    = 11.35;  // PROVISÓRIO: altura do eixo na placota

$fn = 64;

// z = 0 no piso interno da caixa; y = 0 na face frontal da placota
z_plac_baixo = (poste_h + placa_e + topo) - plac_h;   // -0,3 pelas contas
z_plac_topo  = z_plac_baixo + plac_h;

// A placa maior fica ATRÁS das caixas dos pots (pot_d = 9,5 a partir da face
// de trás da placota) + 0,6 de folga — antes estava 1,6 atrás e os furos M2
// ficavam 9,5 mm à frente das colunas do case (y 13,5).
PLACA_Y = plac_e + pot_d + 0.6;   // 11,1; no case (y+2,4) = 13,5

module placa_maior() {
    difference() {
        translate([0, PLACA_Y, poste_h])
            cube([placa_w, placa_d, placa_e]);
        for (p = m2)
            translate([p[0], PLACA_Y + p[1], poste_h - 0.1])
                cylinder(d = m2_d, h = placa_e + 0.2);
    }
}

module placota() {
    // furos de Ø7 para a bucha de cada pot
    difference() {
        translate([0, 0, z_plac_baixo])
            cube([plac_w, plac_e, plac_h]);
        for (p = pots)
            translate([p[0], -0.1, eixo_z])
                rotate([-90, 0, 0])
                    cylinder(d = 7.0, h = plac_e + 0.2);
    }
}

module pot(w, d = pot_d, h = pot_h) {
    // caixa apoiada na face de trás da placota
    translate([-w/2, plac_e, eixo_z - h/2])
        cube([w, d, h]);
    // bucha + eixo para a frente
    translate([0, -0.5, eixo_z])
        rotate([-90, 0, 0])
            cylinder(d = 7.0, h = plac_e + 1.5);
    translate([0, -eixo_c, eixo_z])
        rotate([-90, 0, 0])
            cylinder(d = eixo_d, h = eixo_c + 1.0);
}

module conjunto_pots() {
    for (p = pots)
        translate([p[0], 0, 0])
            pot(p[1]);
}

if (parte == "placa")        placa_maior();
if (parte == "placota")      placota();
if (parte == "pots")         conjunto_pots();
if (parte == "pot_grande")   pot(12.0);
if (parte == "pot_pequeno")  pot(9.5);
if (parte == "montado") {
    translate([montagem_x, 0, 0]) {
        placa_maior();
        placota();
        conjunto_pots();
    }
}
