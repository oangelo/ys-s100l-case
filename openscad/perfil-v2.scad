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
//     PW = 2 × (45,575 + 49,725 + 2,8 + 5,0) = 115,05 (conta de 15/12/2026;
//     desde 19/12/2026 o vão é 150,0 com os knobs ainda centrados)
//
// 19/12/2026 (2) — Angelo: "encurta a largura". Com a torre do topo (coluna
// Ø8,4 do piso até a tampa, em vez da cunha presa à parede) o eixo do M3 pôde
// sair do ápice (x 19 = PR) para x 18,0 e a caixa encolheu: PW 150,0 → 145,0.
// 20/12/2026 — a placota (95,3 de largura, referência do CAD) virou o datum:
// MONT_X = (PW − 95,3)/2 = 24,85 (era PW/2 − 45,575 = 26,925, knobs
// centrados). A placa fica de x 24,85 a 120,15, a 24,85 das duas bordas; as
// torres ficam a 2,65 mm dela dos dois lados. Os knobs ficam 2,075 para a
// esquerda do centro do painel (os pots não são centrados na placota: 8,15
// à esquerda contra 12,30 à direita).
//
// 19/12/2026 — opção B (Angelo): PW 115,05 → 150,0 · PH 35,0 → 38,0 ·
// cintura 30,2 → 33,2 · pontas R 17,5 → 19,0. Aumento para os 4 M3 do topo
// ficarem FORA da placa em x (a zona de exclusão de 17 mm sobre a placa fica
// livre: nada da caixa dentro de 17,0 mm acima da face de cima) e para o teto
// subir 3,0 (folga sobre a zona 2,2 → 5,2; sobre a placota 1,2 → 4,2). O fundo
// não muda: PH − PHC = 4,8 como antes; só o topo sobe 3,0.
// → PW 150,0 · PH 38,0 · cintura 33,2 · pontas R 19,0 · eixo dos knobs 17,75
//
// O contorno interno sai da MESMA família de curva (contorno), recuado de PAR
// em cima/embaixo e PAR/2 nas pontas — sem offset(), que quebrava o CGAL.
// ---------------------------------------------------------------------------

PW  = 145.0;   // largura externa (115,05 → 150,0 em 19/12/2026 p/ os M3 do
               // topo fora da placa; 150,0 → 145,0 no mesmo dia com a torre do
               // topo em x 18,0 — ver o cabeçalho)
PH  = 38.0;    // altura externa (nas pontas; era 35,0; +3,0 em 19/12/2026)
PR  = 19.0;    // ponta em semicírculo = PH/2
PHC = 33.2;    // altura no meio (cintura) = PH − 4,8 (era 30,2)
PZC = PH / 2;  // centro do perfil
MONT_X = (PW - 95.3) / 2;   // x da borda esquerda da placa/placota (= 24,85):
                            // PLACOTA CENTRADA no painel (20/12/2026). O grupo de
                            // pots nao e centrado na placota (8,15 a esq. contra
                            // 12,30 a dir.), entao os knobs ficam 2,075 mm a
                            // esquerda do centro do painel.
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
