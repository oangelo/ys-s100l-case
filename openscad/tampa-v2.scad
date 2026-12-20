// ---------------------------------------------------------------------------
// tampa-v2.scad — tampa frontal da case v2 (YS-S100L)
//
// A silhueta vem de perfil-v2.scad, a mesma que corta a base, as laterais e a
// tampa de cima.  Altura 38,0 (era 35,0 até 19/12/2026; 28,1 antes): a placa
// obrigou a crescer — a placota (95,3 × 23,3) não cabia na cintura de 23,3.
// Em 19/12/2026 (opção B) PW 115,05 → 150,0 e PH 35 → 38 (cintura 33,2, R 19).
// Ver docs/versoes.md.
// O eixo dos knobs fica em KNOB_Z = 17,75, que é onde estão os eixos dos pots;
// o centro do perfil (19,0) cai 1,25 acima disso.
//
// Contorno: pontas em semicírculo R19,0 e bordas em cosseno elevado — derivada
// contínua na junção ponta-curva e no meio.  Cintura de 33,2 no centro.
// Espessura 2,4 com campo rebaixado para 1,3 na face interna.
// 5 furos de bucha Ø8,4 (eixo dos pots em x MONT_X + 8,15 .. MONT_X + 83,0).
// 2 furos M3 Ø3,4 escareados (cabeça cônica Allen DIN 7991 Ø6, 90°, prof. 1,3),
// um por ponta, em (12,0 ; 17,75) e (133,0 ; 17,75) — eram 5,0 e 140,0 até
// 20/12/2026 ("tá muito na borda, fica estranha a estética"): a tampa é presa
// pelos 2 M3 nas buchas horizontais das laterais (decidido em 15/12/2026; as
// porcas dos pots não seguravam; desde 16/12/2026 é 1 M3 por lado, em z 17,75,
// na linha dos knobs). O grupo de knobs está CENTRADO no painel (PW 145,0,
// MONT_X 26,925): furos em 35,075..109,925; os knobs (Ø15,0 nos 4 primeiros,
// Ø20,5 no volume) cobrem 27,57..120,18 e deixam 27,57 / 24,83 nas pontas.
// Anel de furos Ø3,2: gerado por tools/anel_tampa.py, hoje desligado.
//
// Coordenadas locais: z = 0 é a borda de baixo; eixo dos knobs em 17,75.
// No case vai de z 0 a 38,0.  Impressa deitada, como está modelada.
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

knob_x  = [MONT_X + 8.15, MONT_X + 26.05, MONT_X + 43.95, MONT_X + 61.85, MONT_X + 83.0];
knob_z  = KNOB_Z;
furo_b  = 8.4;
anel_d  = 3.2;
com_anel = false;  // anel decorativo desligado (13/12/2026)

// 2 M3 da frente (um por ponta), os mesmos eixos das buchas das laterais
frente_x = 12.0;   // era 5,0 até 20/12/2026
frente_z = 17.75;
m3_d     = 3.4;    // furo passante
escar_d  = 6.0;    // boca do escareado
escar_ang = 90;    // graus
escar_h  = (escar_d - m3_d) / 2;   // 1,3 de profundidade para 90°

include <tampa-anel.inc>

module tampa() {
    $fn = 96;    // local: não mexe no $fn=48 do case quando é incluída
    difference() {
        linear_extrude(T) perfil();

        // rebaixo na face interna, preservando espessura cheia em volta das
        // buchas e um pad Ø8 em volta dos 2 M3 da frente (em z 17,75 o campo
        // rebaixado de 1,3 mm chegaria dentro do escareado Ø6)
        translate([0, 0, T - REB])
            linear_extrude(REB + 0.01)
                difference() {
                    offset(r = -INS_REB) perfil();
                    for (x = knob_x) translate([x, knob_z]) circle(d = 20);
                    for (x = [frente_x, W - frente_x])
                        translate([x, frente_z]) circle(d = 8);
                }

        for (x = knob_x)
            translate([x, knob_z, -1]) cylinder(d = furo_b, h = T + 2);

        // 2 M3 da frente: furo passante + escareado 90° na face externa (z=0)
        for (x = [frente_x, W - frente_x]) {
            translate([x, frente_z, -1]) cylinder(d = m3_d, h = T + 2);
            translate([x, frente_z, -0.01]) cylinder(d1 = escar_d + 0.01, d2 = m3_d, h = escar_h + 0.01);
        }

        if (com_anel)
            for (p = anel_pts)
                translate([p[0], p[1], -1]) cylinder(d = anel_d, h = T + 2);
    }
}

// Standalone (e CLI): desenha a tampa. Incluída pelo case-v2.scad, ele define
// _sem_tampa_auto = true e chama tampa() pelo checkbox "frente" / _parte="tampa".
if (!_sem_tampa_auto) tampa();
