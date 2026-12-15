// ---------------------------------------------------------------------------
// perfil-v2.scad — contorno da frente da case v2, usado por todas as peças.
//
// A frente da case é UMA silhueta: a tampa, a borda frontal da base, as
// laterais e a tampa de cima são cortadas por este mesmo contorno.
//
// Dimensionado pela placa (medida na bancada):
//   placota dos pots 95,3 × 23,3 · base dela em FL
//   piso interno em z = FL (plano), teto = PZC + PHC/2 − PAR
//   PZC + PHC/2 − PAR ≥ FL + 23,3 + 0,5   (folga em cima da placota)
//   largura interna em z = FL ≥ 95,3 + 0,3
//   knobs centrados no painel E bucha M3 Ø5 nas duas pontas (15/12/2026):
//     PW = 2 × (45,575 + 49,725 + 2,8 + 5,0) = 115,05
// → PW 115,05 · PH 35,0 · cintura 30,2 · pontas R 17,5 · eixo dos knobs 17,75
//
// O contorno interno sai da MESMA família de curva (contorno), recuado de PAR
// em cima/embaixo e PAR/2 nas pontas — sem offset(), que quebrava o CGAL.
// ---------------------------------------------------------------------------

PW  = 115.05;  // largura externa (era 110,9; +4,15 p/ knobs centrados + buchas M3)
PH  = 35.0;    // altura externa (nas pontas)
PR  = 17.5;    // ponta em semicírculo = PH/2
PHC = 30.2;    // altura no meio (cintura) = PH − 2 × 2,4
PZC = PH / 2;  // centro do perfil
PAR = 2.0;     // parede da casca

PZ0 = 0.0;     // o perfil é a própria casca: z 0 é o ponto mais baixo
KNOB_Z = 17.75;  // eixo dos pots/knobs: FL + 11,35 (medido na bancada)
FL     = 6.4;    // piso interno plano (topo dele)

// contorno genérico: pontas em semicírculo r, cintura hc, centro zc
module contorno(w, r, hc, zc) {
    N = 240; M = 120;
    L = w / 2 - r;                       // meia-largura do trecho reto
    function fm(x) = (1 + cos(180 * min(abs(x - w/2) / L, 1))) / 2;
    function pt(x) = zc + hc/2 + (r - hc/2) * (1 - fm(x));
    function pb(x) = zc - hc/2 - (r - hc/2) * (1 - fm(x));
    top  = [for (i = [0:N]) let (x = r + (w - 2*r) * i / N) [x, pt(x)]];
    capR = [for (i = [0:M]) let (a = 90 - 180*i/M) [w - r + r*cos(a), zc + r*sin(a)]];
    bot  = [for (i = [N:-1:0]) let (x = r + (w - 2*r) * i / N) [x, pb(x)]];
    capL = [for (i = [0:M]) let (a = -90 - 180*i/M) [r + r*cos(a), zc + r*sin(a)]];
    polygon(points = concat(top, capR, bot, capL));
}

// contorno fechado, no plano x-z (usar em rotate([90,0,0]) para virar parede)
module perfil() { contorno(PW, PR, PHC, PZC); }

// contorno interno (cavidade): parede de d em cima/embaixo e d/2 nas pontas,
// CENTRADO — sem o translate ele sairia d/2 para a esquerda
module perfil_interno(d) { translate([d/2, 0]) contorno(PW - d, PR - d/2, PHC - 2*d, PZC); }

// área do perfil que fica ACIMA de z
module perfil_acima(z) {
    intersection() {
        perfil();
        translate([-5, z]) square([PW + 10, PH]);
    }
}
