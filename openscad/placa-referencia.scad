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
//   caixa dos pots   9,5 de profundidade × 12,0 de altura (medida 20/12/2026)
//   knobs            Ø15,0 × 15,5 (os 4 primeiros) e Ø20,5 × 17,0 (volume),
//                    medidos 20/12/2026
//
// Provisório (falta medir): altura do eixo na placota, Ø e comprimento do eixo.
//
// Porca de fixação do pot (medida no pot real em 17/12/2026): hexágono AF10 ×
// 2,3 de espessura, rosqueada no busto e encostada na face frontal da placota
// (y = 0), avançando para a frente (−y). No case a face frontal da placota fica
// em y = 4,7 (PT + 2,3), então a porca ocupa y 2,4..4,7 — atrás da tampa
// (y 0..2,4), encostada nela.
//
// Zona de exclusão (19/12/2026, informado pelo Angelo): o dissipador é a peça
// mais alta da placa e tem 17,0 mm. Em vez de modelar cada componente, vale a
// regra: NADA da caixa pode ocupar o volume sobre a placa maior até 17,0 mm
// acima da face de cima dela. Representado por um paralelepípedo
// (placa_w × placa_d × altura_max) em zona_alta(), também isolável com
// parte = "zona" para conferência.
// ---------------------------------------------------------------------------

parte = "montado";   // montado | placa | placota | pot_grande | pot_pequeno | knobs | acabamentos | zona

placa_w   = 95.3;
placa_d   = 70.4;
placa_e   = 1.0;

// furos M2 da placa maior, medidos da borda esq./frontal. Em 20/12/2026 o
// Angelo confirmou 91 mm entre os lados e 61 mm frente-trás (o modelo tinha
// 90,9 e 60,8): x 2,15 / 93,15 (centrados em 95,3) e y 7,6 / 68,6.
m2 = [[2.15, 7.6], [93.15, 7.6], [2.15, 68.6], [93.15, 68.6]];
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
pot_d     = 9.5;    // medido 20/12/2026 (Angelo): profundidade da caixa
pot_h     = 12.0;   // medido 20/12/2026 (Angelo): altura da caixa; centrada no
                    // eixo (11,35): vai de 5,35 a 17,35 — 0,35 acima da face
                    // de cima da placa maior (z 5,0)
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

// A placa maior é GRUDADA na face de trás da placota (Angelo, 20/12/2026:
// "a placota é grudada na pcb"): vão 0. A placa maior vai de y local 1,0 a
// 71,4; no case, com a face da placota em 4,7, vai de y 5,7 a 76,1.
// Histórico do vão: 1,6 (plac_e + 0,6, 13/12) → 11,1 (pot_d + 0,6, 14/12, para
// as colunas do case baterem com os furos M2) → 20,0 (20/12, "uns dois
// centímetros") → 0 (agora: placota e placa são uma peça só).
// As caixas dos pots (pot_h 12,0) passam 0,35 mm acima da face de cima da
// placa — verificado por booleano: pot × placa = vazio.
// Em 17/12/2026 o conjunto (placota + pots + placa) recuou 2,4: no case a
// face frontal da placota passou de y 2,4 para 4,8, e em 20/12 para y 4,7
// (PT + 2,3: porca AF10 x 2,3 em y 2,4..4,7, atrás da tampa).
PLACA_Y = plac_e;   // 1,0: face frontal da placa maior encostada na face de
                    // trás da placota (no case: y 5,7..76,1)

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

// Knobs (medidos pelo Angelo em 20/12/2026): os 4 primeiros pots levam knob
// Ø15,0 × 15,5 de comprimento; o do volume (o 5º, caixa de 12 mm) leva
// Ø20,5 × 17,0. Encaixam nos eixos e encostam na face externa da tampa, que
// no case fica em y = −(porca_h + 2,4) = −4,7 — os knobs vão de −4,7 para −y.
tampa_t = 2.4;
knob_d  = [15.0, 15.0, 15.0, 15.0, 20.5];
knob_l  = [15.5, 15.5, 15.5, 15.5, 17.0];
knob_y0 = -(porca_h + tampa_t);

module knobs() {
    for (i = [0 : len(pots) - 1])
        translate([pots[i][0], knob_y0, eixo_z]) rotate([90, 0, 0])
            cylinder(d = knob_d[i], h = knob_l[i]);
}

// Acabamento dos knobs (20/12/2026, pedido do Angelo: "os acabamentos do knob
// na ponta dos potenciometros, cor prata"): pastilha na ponta do knob (a face
// de fora, y mais negativo), chanfrada na borda externa. É só visualização —
// o STL não leva cor; o case-v2.scad pinta de prata no preview.
acab_rel_d = 0.70;   // Ø do acabamento em fração do Ø do knob (10,5 nos 4 / 14,35 no volume)
acab_h     = 1.0;    // espessura da pastilha, para fora da ponta do knob
acab_ch    = 0.4;    // chanfro da borda externa

module acabamento_knob(dk, y_ponta) {
    d = dk * acab_rel_d;
    translate([0, y_ponta, 0]) rotate([90, 0, 0]) {
        cylinder(d = d, h = acab_h - acab_ch);
        translate([0, 0, acab_h - acab_ch])
            cylinder(d1 = d, d2 = d - 2 * acab_ch, h = acab_ch);
    }
}

module acabamentos() {
    for (i = [0 : len(pots) - 1])
        translate([pots[i][0], 0, eixo_z])
            acabamento_knob(knob_d[i], knob_y0 - knob_l[i]);
}

if (parte == "placa")        placa_maior();
if (parte == "placota")      placota();
if (parte == "pots")         conjunto_pots();
if (parte == "pot_grande")   pot(12.0);
if (parte == "pot_pequeno")  pot(9.5);
if (parte == "knobs")        knobs();
if (parte == "acabamentos")  acabamentos();
if (parte == "zona")         translate([montagem_x, 0, 0]) zona_alta();
if (parte == "montado") {
    translate([montagem_x, 0, 0]) {
        placa_maior();
        placota();
        conjunto_pots();
        knobs();
        acabamentos();
    }
}
