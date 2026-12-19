// pe-v1.scad — pé do gabinete YS-S100L (v2), peça separada
//
// Cilindro Ø10 × 3,5 com chanfro de 0,4 na borda de contato (z=0) e 0,2 no
// topo. Cola-se no assento Ø12 do corpo (face plana em z=0 do case); a face
// de cola é o topo em z=3,5. Alternativa comprada: bumper de borracha
// autoadesivo Ø10 de 3–4 mm no mesmo assento.
//
// Impressão: TPU 95A, 4 unidades de uma vez (padrão). Orientação de impressão
// é a do arquivo: face de contato na mesa, topo em z=3,5.
//
// Uso:
//   openscad --export-format binstl -o pe.stl     openscad/pe-v1.scad -D PES_QTD=1
//   openscad --export-format binstl -o pes-4x.stl openscad/pe-v1.scad
//
// Referência de pegada: o case de guppyk2 (thing:4743037, src/files/
// amplifier_feet.stl) tem Ø10 × 3,5 e 0,20 cm³ — mesma pegada adotada aqui.
// Medido no case v2 (15/12/2026; hoje x 22 / 128, y 15 / 104): assentos em x 22 / 93,05, y 15 / 74;
// nessa posição o fundo está 0,07 mm acima do plano no centro do assento e
// sobe no máximo 0,39 mm na borda do Ø12 (ver case-v2.scad, PES_*).

PES_D     = 10.0;   // diâmetro externo
PES_H     = 3.5;    // altura total
PES_CH    = 0.4;    // chanfro da borda de contato (z=0)
PES_CH2   = 0.2;    // chanfro do topo (z=H, face de cola)
PES_QTD   = 4;      // 4 = placa 2×2 (padrão); 1 = um pé centrado
PES_PITCH = 15.0;   // passo entre centros na placa 2×2 (folga 5,0 entre pés)
$fn       = 64;

module pe() {
    rotate_extrude($fn = $fn)
        polygon([[0, 0],
                 [PES_D/2 - PES_CH, 0],
                 [PES_D/2, PES_CH],
                 [PES_D/2, PES_H - PES_CH2],
                 [PES_D/2 - PES_CH2, PES_H],
                 [0, PES_H]]);
}

module pes() {
    if (PES_QTD <= 1) {
        pe();
    } else {
        for (i = [0 : PES_QTD - 1])
            translate([(i % 2) * PES_PITCH - PES_PITCH/2,
                       floor(i / 2) * PES_PITCH - PES_PITCH/2, 0])
                pe();
    }
}

pes();
