// ---------------------------------------------------------------------------
// perfil-v2.scad — contorno da frente da case v2, usado por todas as peças.
//
// A frente da case é UMA silhueta: a tampa e a borda frontal da base, das
// laterais e da tampa de cima são cortadas por este mesmo contorno.
// Coordenadas do perfil: x 0..107,9 e z 0..23,3 (eixo dos knobs em 11,65).
// No case, esse perfil vai de z 0 a 28,1.
// A borda de baixo do perfil é a borda de baixo da frente: a base desce por
// baixo dela, então a placota (23,3) fica 1,5 acima do ponto mais baixo.
// ---------------------------------------------------------------------------

PW  = 107.9;
PH  = 28.1;   // altura: placota (23,3) + 2,4 de queixo embaixo + 2,4 em cima
PR  = 14.05;  // ponta em semicírculo = PH/2
PHC = 23.3;   // altura na cintura = altura da placota
PZC = PH / 2; // eixo dos knobs no perfil
PZ0 = 0.0;    // o perfil é a própria casca: piso interno em 2,4

function fmeio(x) = (1 + cos(180 * min(abs(x - PW/2) / (PW/2 - PR), 1))) / 2;
function ptop(x) = PZC + PHC/2 + (PR - PHC/2) * (1 - fmeio(x));
function pbot(x) = PZC - PHC/2 - (PR - PHC/2) * (1 - fmeio(x));

// contorno fechado, no plano x-z (usar em rotate([90,0,0]) para virar parede)
module perfil() {
    N = 240; M = 120;
    top  = [for (i = [0:N]) let (x = PR + (PW - 2*PR) * i / N) [x, ptop(x)]];
    capR = [for (i = [0:M]) let (a = 90 - 180*i/M) [PW - PR + PR*cos(a), PZC + PR*sin(a)]];
    bot  = [for (i = [N:-1:0]) let (x = PR + (PW - 2*PR) * i / N) [x, pbot(x)]];
    capL = [for (i = [0:M]) let (a = -90 - 180*i/M) [PR + PR*cos(a), PZC + PR*sin(a)]];
    polygon(points = concat(top, capR, bot, capL));
}

// área do perfil que fica ACIMA de z (para a lip da base)
module perfil_acima(z) {
    intersection() {
        perfil();
        translate([-5, z]) square([PW + 10, PH]);
    }
}
