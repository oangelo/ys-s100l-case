// ---------------------------------------------------------------------------
// tampa-v2.scad — tampa frontal da case v2 (YS-S100L)
//
// Altura 23,3 = altura da placota dos pots: no case ela cobre de z 2,1 (topo da
// base) a 25,4 (topo do corpo).  Assim o eixo dos knobs cai no centro exato do
// perfil e a folga acima e abaixo é igual em toda a extensão.
//
// Contorno: pontas em semicírculo R11,65 e bordas em cosseno elevado — derivada
// contínua na junção ponta-curva e no meio.  Cintura de 20,4 no centro.
// Espessura 2,4 com campo rebaixado para 1,3 na face interna.
// 5 furos de bucha Ø8,4 (knobs centrados na largura).
// Anel de furos Ø3,2: gerado por tools/anel_tampa.py, hoje desligado.
//
// Coordenadas locais: z = 0 é a borda de baixo da tampa; eixo dos knobs em 11,65.
// Impressa deitada, como está modelada (face externa para baixo, na mesa).
// ---------------------------------------------------------------------------

W      = 107.9;
H      = 23.3;   // = placota: 2,1 .. 25,4 no case
R      = 11.65;  // H/2 — ponta em semicírculo
Hc     = 20.4;   // altura na cintura

ZC     = H / 2;  // 11,65 — eixo dos knobs = centro do perfil

T      = 2.4;    // espessura cheia
REB    = 1.1;    // profundidade do rebaixo interno -> campo com 1,3
INS_REB = 6.0;   // borda cheia de 6 mm em volta do campo

knob_x  = [16.53, 34.43, 52.33, 70.23, 91.38];
knob_z  = ZC;
furo_b  = 8.4;
anel_d  = 3.2;
com_anel = false;  // anel decorativo desligado (13/12/2026)

include <tampa-anel.inc>

$fn = 96;

// 0 nas pontas, 1 no meio
function fmeio(x) = (1 + cos(180 * min(abs(x - W/2) / (W/2 - R), 1))) / 2;
function ztop(x) = ZC + Hc/2 + (R - Hc/2) * (1 - fmeio(x));
function zbot(x) = ZC - Hc/2 - (R - Hc/2) * (1 - fmeio(x));

module contorno() {
    N = 240; M = 120;
    top  = [for (i = [0:N]) let (x = R + (W - 2*R) * i / N) [x, ztop(x)]];
    capR = [for (i = [0:M]) let (a = 90 - 180*i/M) [W - R + R*cos(a), ZC + R*sin(a)]];
    bot  = [for (i = [N:-1:0]) let (x = R + (W - 2*R) * i / N) [x, zbot(x)]];
    capL = [for (i = [0:M]) let (a = -90 - 180*i/M) [R + R*cos(a), ZC + R*sin(a)]];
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
