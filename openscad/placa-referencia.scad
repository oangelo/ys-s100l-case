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
//
// Porca de fixação do pot (medida no pot real em 17/12/2026): hexágono AF10 ×
// 2,3 de espessura, rosqueada no busto e encostada na face frontal da placota
// (y = 0), avançando para a frente (−y). No case a face frontal da placota fica
// em y = 4,8 (recuada 2,4 da tampa em 17/12/2026), então a porca ocupa
// y 2,5..4,8 — atrás da tampa (y 0..2,4), com 0,1 mm de folga.
//
// Zona de exclusão (19/12/2026, informado pelo Angelo): o dissipador é a peça
// mais alta da placa e tem 17,0 mm. Em vez de modelar cada componente, vale a
// regra: NADA da caixa pode ocupar o volume sobre a placa maior até 17,0 mm
// acima da face de cima dela. Representado por um paralelepípedo
// (placa_w × placa_d × altura_max) em zona_alta(), também isolável com
// parte = "zona" para conferência.
// ---------------------------------------------------------------------------

parte = "montado";   // montado | placa | placota | pot_grande | pot_pequeno | zona

placa_w   = 95.3;
placa_d   = 70.4;
placa_e   = 1.0;

// furos M2 da placa maior, medidos da borda esq./frontal
m2 = [[2.2, 7.6], [93.1, 7.6], [2.2, 68.4], [93.1, 68.4]];
m2_d = 2.0;

poste_h   = 4.0;    // altura dos postes do case (piso -> face de baixo da placa)
montagem_x = 26.925; // posicao da montagem no case (x da borda esq. da placa/placota)
                    // Knobs CENTRADOS no painel: PW/2 - 45,575 = 26,925.
                    // (A alternativa de 20/12, placota centrada = 24,85, foi
                    // descartada pelo Angelo: "os knobs podem centralizar".)

plac_w    = 95.3;
plac_h    = 23.3;
plac_e    = 1.0;
topo      = 18.0;   // topo da placota -> face de cima da placa maior

pots = [[8.15, 9.5], [26.05, 9.5], [43.95, 9.5], [61.85, 9.5], [83.00, 12.0]];
pot_d     = 9.5;    // PROVISÓRIO: profundidade da caixa
pot_h     = 10.0;   // PROVISÓRIO: altura da caixa acima da placota
eixo_d    = 6.0;    // PROVISÓRIO
eixo_c    = 11.5;   // medido 17/12/2026: da face frontal da placota até a ponta do eixo
eixo_z    = 11.35;  // PROVISÓRIO: altura do eixo na placota

// porca de fixação do pot (medida 17/12/2026): AF10 x 2,3, encostada na face
// frontal da placota (y=0) e avançando para a frente
porca_af   = 10.0;              // entre faces
porca_d    = porca_af / cos(30);  // circunscrito = 11,547
porca_h    = 2.3;               // espessura (medida no pot real)
porca_furo = 7.4;               // furo da porca (busto Ø7 + folga)
// comprimento livre da rosca do busto à frente da placota. PROVISÓRIO: só
// garante que a porca (2,3) entre inteira no busto; falta medir o real.
rosca = porca_h;

$fn = 64;

// z = 0 no piso interno da caixa; y = 0 na face frontal da placota
z_plac_baixo = (poste_h + placa_e + topo) - plac_h;   // -0,3 pelas contas
z_plac_topo  = z_plac_baixo + plac_h;

// A placa maior fica ATRÁS das caixas dos pots. Em 20/12/2026 (Angelo):
// "assim que acabou a placota, uns dois centímetros está bom" — o vão
// placota -> placa maior passou de pot_d+0,6 = 11,1 para 20,0; o que sobra
// atrás da placa até a parede traseira (y 117) fica em ~20 (era ~31).
// Em 17/12/2026 o conjunto (placota + pots + placa) recuou 2,4: no case a
// face frontal da placota passou de y 2,4 para 4,8, para a porca AF10 x 2,3
// ficar atrás da tampa (y 0..2,4). Em 20/12/2026 a face fica em y 4,7
// (PT + 2,3: porca y 2,4..4,7, encostada na tampa).
PLACA_Y = 20.0;   // vão placota -> placa maior (era pot_d+0,6 = 11,1);
                  // no case a placa maior vai de y 22,4 a 92,8

altura_max = 17.0;   // altura do dissipador (peça mais alta da placa), informada 19/12/2026

// Paralelepípedo que a caixa NÃO pode ocupar: do topo da placa maior até
// altura_max acima dele, sobre toda a área da placa.
module zona_alta(h = altura_max) {
    translate([0, PLACA_Y, poste_h + placa_e])
        cube([placa_w, placa_d, h]);
}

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

// porca do pot: hexágono AF x porca_h, encostada na face frontal da placota
// (y = 0) e avançando para a frente (−y). Vértice em +x, face plana em cima
// e embaixo ($fn=6 sem rotação).
module porca() {
    translate([0, 0, eixo_z]) rotate([90, 0, 0])
        difference() {
            cylinder(d = porca_d, h = porca_h, $fn = 6);
            translate([0, 0, -0.1]) cylinder(d = porca_furo, h = porca_h + 0.2);
        }
}

module pot(w, d = pot_d, h = pot_h) {
    // caixa apoiada na face de trás da placota
    translate([-w/2, plac_e, eixo_z - h/2])
        cube([w, d, h]);
    // busto roscado: atravessa a placota e sai para a frente passando pela porca
    translate([0, -rosca, eixo_z])
        rotate([-90, 0, 0])
            cylinder(d = 7.0, h = rosca + plac_e + 1.0);
    translate([0, -eixo_c, eixo_z])
        rotate([-90, 0, 0])
            cylinder(d = eixo_d, h = eixo_c + 1.0);
    porca();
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
if (parte == "zona")         translate([montagem_x, 0, 0]) zona_alta();
if (parte == "montado") {
    translate([montagem_x, 0, 0]) {
        placa_maior();
        placota();
        conjunto_pots();
    }
}
