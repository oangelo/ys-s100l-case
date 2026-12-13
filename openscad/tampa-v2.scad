// ---------------------------------------------------------------------------
// tampa-v2.scad — tampa frontal da case v2 (YS-S100L)
//
// Perfil: pontas em semicírculo R12,7 e bordas em cosseno elevado (derivada
// contínua na junção ponta-curva e no meio).  Cintura de 20,4 no meio.
// Espessura 2,4 com campo rebaixado para 1,3 na face interna.
// 5 furos de bucha Ø8,4 nas posições medidas (pots centrados no painel).
// Anel de furos Ø3,2 a 3,6 da borda, gerado por tools/anel_tampa.py.
//
// z = 0 é a borda inferior da tampa (= face externa de baixo do corpo);
// o eixo dos knobs fica em z = 13,75.
// ---------------------------------------------------------------------------

W      = 107.9;
H      = 25.4;
Hc     = 20.4;   // altura na cintura
R      = H / 2;  // 12,7 — ponta em semicírculo

T      = 2.4;    // espessura cheia
REB    = 1.1;    // profundidade do rebaixo interno -> campo com 1,3
INS_REB = 6.0;   // borda cheia de 6 mm em volta do campo

knob_x  = [16.53, 34.43, 52.33, 70.23, 91.38];
knob_z  = 13.75;
furo_b  = 8.4;
anel_d  = 3.2;
com_anel = false;  // anel decorativo desligado por decisão de 13/12/2026
                   // (furos de fixação das laterais ficam para quando elas existirem)

include <tampa-anel.inc>

$fn = 96;

function hh(x) = H/2 - (H/2 - Hc/2) * (1 + cos(180 * min(abs(x - W/2) / (W/2 - R), 1))) / 2;

module contorno() {
    N = 240; M = 120;
    top  = [for (i = [0:N]) let (x = R + (W - 2*R) * i / N) [x, H/2 + hh(x)]];
    capR = [for (i = [0:M]) let (a = 90 - 180*i/M) [W - R + R*cos(a), H/2 + R*sin(a)]];
    bot  = [for (i = [N:-1:0]) let (x = R + (W - 2*R) * i / N) [x, H/2 - hh(x)]];
    capL = [for (i = [0:M]) let (a = -90 - 180*i/M) [R + R*cos(a), H/2 + R*sin(a)]];
    polygon(points = concat(top, capR, bot, capL));
}

module tampa() {
    difference() {
        linear_extrude(T) contorno();

        // rebaixo na face interna, preservando espessura cheia em volta das buchas
        translate([0, 0, T - REB])
            linear_extrude(REB + 0.01)
                difference() {
                    offset(r = -INS_REB) contorno();
                    for (x = knob_x) translate([x, knob_z]) circle(d = 20);
                }

        for (x = knob_x)
            translate([x, knob_z, -1]) cylinder(d = furo_b, h = T + 2);

        if (com_anel)
            for (p = anel_pts)
                translate([p[0], p[1], -1]) cylinder(d = anel_d, h = T + 2);
    }
}

tampa();
