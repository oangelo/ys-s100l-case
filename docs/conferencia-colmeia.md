# Conferência da colmeia lateral — medidas

Gerado por `tools/conferir_colmeia.py` em 19/12/2026 18:38 (relógio da máquina).

Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares ponta para cima, **5,00 mm entre faces planas**, TODOS abertos; teia vertical **3,00 mm**, teia inclinada 1,87 mm; passo y 8,00 e z 5,63, y 10..114. Medido por raio, não copiado do `.scad`.

## 0. Número de hexágonos

- **50 abertos** por lateral, nenhum omitido (4 linhas no corpo/lateral; 13/12/13/12 colunas); a tampa de cima (z > 32) não tem colmeia
- a torre do topo fica atrás de **8** hexágonos por lado (L 8 / R 8), a 10 mm da parede — todos continuam vazados (medido até x=9,0)

```
z=27.724: o o o o o o o o o o o o 
z=22.095: o o o o o o o o o o o o o 
z=16.466: o o o o o o o o o o o o 
z=10.837: o o o o o o o o o o o o o 
```

`o` aberto, visto da frente (y cresce para a direita)

## 1. Geometria (lado L, corpo, hexágono aberto)

- largura do hexágono em y: **4,99 mm** (nominal 5,00)
- altura do hexágono em z: **5,77 mm** (nominal 5,77)
- teia vertical entre dois hexágonos da mesma linha: **3,01 mm** (nominal 3,00; era 1,5)
- teia inclinada entre linhas: 1,87 mm (nominal calculado 1,87; era 1,5)

## 2. Faixa em z e junta

- corpo (lateral): 4 linhas, z **7,96..30,60** (50 abertos por lado) — nominal 7,95..30,61 (linhas em 10,837 / 16,466 / 22,095 / 27,724)
- junta maciça: z 30,60..32,00 (1,40 mm); varredura em y a cada 0,25 mm em z 30,9 / 31,5 / 31,9: sem abertura; tampa de cima (z 32..38) sem corte: volume igual ao export sem colmeia

## 3. Pontos medidos

- abertos (50/lado): centros e 18 pontos internos vazados em todos; teias entre hexágonos vizinhos (mesma linha e entre linhas) maciças
- atrás da malha: a torre do M3 do topo (y 20,8..29,2 e 95,8..104,2) aparece por 8 hexágonos por lado; nenhum omitido
- área aberta por lado: **1.083 mm²** (50 hexágonos de 21,65 mm²); no padrão aleatório anterior era 823 mm²

## 4. Volumes

| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |
|---|---|---|---|
| corpo | 64.128,93 | 69.223,85 | -5.094,93 |
| tampa_topo | 22.381,67 | 22.381,68 | -0,00 |
| traseira | 7.416,41 | — | — |
| tampa | 9.488,45 | — | — |

## 5. Estado

- **OK** — todos os abertos vazados, teias maciças, geometria 5,0 × 5,77, teia vertical 3,0, faixas em z e junta maciça dentro da tolerância.
