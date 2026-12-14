// ---------------------------------------------------------------------------
// tampa-v2.scad — tampa frontal da case v2 (YS-S100L)
//
// A silhueta vem de perfil-v2.scad, a mesma que corta a base, as laterais e a
// tampa de cima.  Altura 35,0 (era 28,1): a placa obrigou a crescer — a placota
// (95,3 × 23,3) não cabia na cintura de 23,3.  Ver docs/versoes.md.
// O eixo dos knobs fica em KNOB_Z = 17,75, que é onde estão os eixos dos pots;
// o centro do perfil (17,5) cai 0,25 abaixo disso.
//
// Contorno: pontas em semicírculo R17,5 e bordas em cosseno elevado — derivada
// contínua na junção ponta-curva e no meio.  Cintura de 30,2 no centro.
// Espessura 2,4 com campo rebaixado para 1,3 na face interna.
// 5 furos de bucha Ø8,4 (knobs centrados na largura).
// Anel de furos Ø3,2: gerado por tools/anel_tampa.py, hoje desligado.
//
// Coordenadas locais: z = 0 é a borda de baixo; eixo dos knobs em 17,75.
// No case vai de z 0 a 35,0.  Impressa deitada, como está modelada.
// ---------------------------------------------------------------------------

include <perfil-v2.scad>

W      = PW;
H      = PH;
R      = PR;
Hc     = PHC;
ZC     = PZC;

T      = 2.4;    // espessura cheia
REB    = 1.1;    // profundidade do rebaixo interno -> campo com 1,3
INS_REB = 6.0;   // borda cheia de 6 mm em volta do campo

knob_x  = [18.025, 35.925, 53.825, 71.725, 92.875];
knob_z  = KNOB_Z;
furo_b  = 8.4;
anel_d  = 3.2;
com_anel = false;  // anel decorativo desligado (13/12/2026)

include <tampa-anel.inc>

$fn = 96;

module tampa() {
    difference() {
        linear_extrude(T) perfil();

        // rebaixo na face interna, preservando espessura cheia em volta das buchas
        translate([0, 0, T - REB])
            linear_extrude(REB + 0.01)
                difference() {
                    offset(r = -INS_REB) perfil();
                    for (x = knob_x) translate([x, knob_z]) circle(d = 20);
                }

        for (x = knob_x)
            translate([x, knob_z, -1]) cylinder(d = furo_b, h = T + 2);

        // 4 parafusos M3 da frente, escareados na face externa
        for (p = [[6.5, 9], [6.5, 26], [PW - 6.5, 9], [PW - 6.5, 26]]) {
            translate([p[0], p[1], -1]) cylinder(d = 3.4, h = T + 2);
            translate([p[0], p[1], -0.01]) cylinder(d = 6.0, h = 1.25);
        }

        if (com_anel)
            for (p = anel_pts)
                translate([p[0], p[1], -1]) cylinder(d = anel_d, h = T + 2);
    }
}

tampa();
