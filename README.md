# Case 2.1 — base guppyk2 (thing:4743037) e gabinete próprio

**Novo:** o gabinete da placa do Angelo está em `openscad/amp-case.scad` (paramétrico)
e `models/*.stl`; cotas, decisões e pendências em `docs/gabinete.md`.
O material abaixo é o case de referência do guppyk2, medido e usado só como
linguagem de projeto.

Origem: https://www.thingiverse.com/thing:4743037 — "Bluetooth 2.1 Amplifier 2x50W+100W
TPA3116D2", autor guppyk2, licença CC BY-NC (ver `src/LICENSE.txt`).
Baixado em 11/12/2026 pelo `baixar_thing4.py` (Camoufox → "Download all files" →
"Download as a guest"), zip de 2.619.856 bytes.

## Arquivos

| arquivo | bbox medido (mm) | volume | massa ABS |
|---|---|---|---|
| Amp_Case_2-1_V2.stl | 135,0 × 118,5 × 25,0 | 52,82 cm³ | 55 g |
| Amp_Lid_2-1_V2.stl | 135,0 × 118,5 × 6,13 | 45,71 cm³ | 48 g |
| Volume_Knob_17mm.stl | Ø17,0 × 12,0 | 2,01 cm³ | 2 g |
| Volume_Knob_126mm.stl | Ø12,6 × 12,0 | 0,97 cm³ | 1 g |
| amplifier_feet.stl | Ø10,0 × 3,5 | 0,20 cm³ | — |

## Medições no STL (não do texto do autor)

- Cavidade em z = 4 mm: **131,0 × 114,5 mm**, parede **2,0 mm**, piso em z ≈ 1,75.
- Tampa (lid) é peça separada de 6,13 mm; fixação por parafusos nos cantos.
- Face frontal (y = 0): **5 furos de knob Ø7,5 mm**, centros em x = 30,75 / 49,25 /
  67,75 / 86,25 / 104,25 → **passo 18,5 mm**, centrados em x = 67,5.
- Ventilação: fendas nas laterais (a partir de z ≈ 16 a cavidade conecta com fora).

## Encaixe

Case projetado para **ZK-TB21 120 × 100 × 22 mm**. A placa do Angelo é
**YS-S100L 95 × 88 × 25 mm** (ficha do fabricante: 95 × 88 × 25, 155 g, 8 × M2×4 +
4 colunas M2×18). Folga seria 36 × 26,5 mm e o passo de knob é do outro board —
**não encaixa sem redesenho**.

Pendente de medição na bancada: passo real dos 5 knobs, Ø do cap, altura placa +
dissipador, posições dos conectores traseiros.
