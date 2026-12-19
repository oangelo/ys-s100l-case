# Conferência da colmeia lateral — medidas

Gerado por `tools/conferir_colmeia.py` em 19/12/2026 14:46 (relógio da máquina).

Fonte: `models/v2/corpo.stl` e `tampa_topo.stl`. Hexágonos regulares ponta para cima, **5,00 mm entre faces planas**, TODOS abertos; teia vertical **3,00 mm**, teia inclinada 1,87 mm; passo y 8,00 e z 5,63, y 10..114. Medido por raio, não copiado do `.scad`.

## 0. Número de hexágonos

- **40 abertos** e 10 omitidos por lateral (todas as 4 linhas no corpo/lateral; 13/12/13/12 colunas); a tampa de cima (z > 32) não tem colmeia

```
z=27.724: o . o o o o o o o o . . 
z=22.095: o . . o o o o o o o . . o 
z=16.466: o . o o o o o o o o . . 
z=10.837: o o o o o o o o o o o o o 
```

`o` aberto · `.` omitido (cunha do M3 do topo), visto da frente (y cresce para a direita)

## 1. Geometria (lado L, corpo, hexágono aberto)

- largura do hexágono em y: **4,99 mm** (nominal 5,00)
- altura do hexágono em z: **5,77 mm** (nominal 5,77)
- teia vertical entre dois hexágonos da mesma linha: **3,01 mm** (nominal 3,00; era 1,5)
- teia inclinada entre linhas: 1,87 mm (nominal calculado 1,87; era 1,5)

## 2. Faixa em z e junta

- corpo (lateral): 4 linhas, z **7,96..30,60** (40 abertos por lado) — nominal 7,95..30,61 (linhas em 10,837 / 16,466 / 22,095 / 27,724)
- junta maciça: z 30,60..32,00 (1,40 mm); varredura em y a cada 0,25 mm em z 30,9 / 31,5 / 31,9: sem abertura; tampa de cima (z 32..38) sem corte: volume igual ao export sem colmeia

## 3. Pontos medidos

- abertos (40/lado): centros e 18 pontos internos vazados em todos; teias entre hexágonos vizinhos (mesma linha e entre linhas) maciças
- omitidos nas cunhas dos M3 do topo (y 20,8..29,2 e 95,8..104,2, z ≥ 18,0): 10 por lado, parede
- área aberta por lado: **866 mm²** (40 hexágonos de 21,65 mm²); no padrão aleatório anterior era 823 mm²

## 4. Volumes

| peça | com colmeia (mm³) | sem colmeia (mm³) | Δ (mm³) |
|---|---|---|---|
| corpo | 70.314,13 | 74.265,10 | -3.950,97 |
| tampa_topo | 23.248,51 | 23.248,52 | -0,00 |
| traseira | 7.720,41 | — | — |
| tampa | 9.785,59 | — | — |

## 5. Estado

- **OK** — abertos vazados, omitidos maciços, teias maciças, geometria 5,0 × 5,77, teia vertical 3,0, faixas em z e junta maciça dentro da tolerância.
