# Conferência da zona de exclusão de 17 mm sobre a placa

Gerado por `tools/conferir_zona.py` em 19/12/2026 07:52 (relógio da máquina).

Regra adotada em 19/12/2026 (Angelo): o dissipador é a peça mais alta da placa do YS-S100L e tem **17,0 mm**; nada da caixa pode ocupar o volume sobre a placa maior até 17,0 mm acima da face de cima dela. O fantasma `openscad/placa-referencia.scad` representa essa zona como um paralelepípedo (`zona_alta()`, `parte = "zona"`; no `case-v2.scad`, checkbox `mostrar_zona` / `_parte = "zona"`).

- Zona no referencial do case: (11,95; 15,90; 11,40) → (107,25; 86,30; 28,40) · (95,30; 70,40; 17,00) mm · volume 114.055,0 mm³ (placa 95,30 × 70,40 mm, 17,0 mm acima do topo em z 11,40..28,40).
- Medição: raios verticais em grade de 0,4 mm sobre a placa (0,16 mm² por coluna, 41888 colunas); volume = soma do comprimento sólido dentro da zona × área da coluna.

## Ocupação da zona pelas peças

| peça | volume na zona (mm³) | área em planta (mm²) | faixa x (mm) | faixa y (mm) | z (mm) |
|---|---|---|---|---|---|
| corpo | 1.744,0 | 182,1 | 12,15..106,95 | 20,90..28,90 | 12,40..26,00 |
| traseira | 0 | 0 | — | — | — |
| tampa_topo | 221,2 | 92,2 | 13,35..101,35 | 20,90..28,90 | 26,00..28,40 |
| tampa | 0 | 0 | — | — | — |
| **total** | **1.965,2** | **274,2** | | | |

Área em planta da placa: 6.702,1 mm²; a ocupação é 4,09 % dela.

- `corpo` esquerda: x 12,15..21,35, y 20,90..28,90
- `corpo` direita: x 93,75..106,95, y 20,90..28,90
- `tampa_topo` esquerda: x 13,35..21,35, y 20,90..28,90
- `tampa_topo` direita: x 93,75..101,35, y 20,90..28,90

Conflito: o par de cunhas dianteiras dos M3 do topo (no `corpo`) e os cilindros Ø8,4 internos correspondentes da tampa de cima, na faixa y 20,9..28,9 sobre a placa principal (cunhas x 12,15..21,35 e 93,75..106,95; cilindros 13,35..21,35 e 93,75..101,35, na grade). O par traseiro (y 95,8..104,2) fica atrás da placa (y ≤ 86,3) e não aparece.

## Teto sobre a placa

- Folga acima da placa (corpo + tampa de cima) nas colunas sem conflito: mínima **19,20 mm** em (x=57,35; y=16,10).
- No centro da placa (x 22..93): folga mínima 19,20 mm.
- Topo da zona em z 28,40 → sobram **2,20 mm** até o teto no ponto mais justo. A zona cabe na altura.

## Conclusão

**FALHA** — 1.965,2 mm³ da caixa dentro da zona de 17 mm, em 274,2 mm² (4,09 % da placa). Todo o conflito está no par dianteiro dos M3 do topo; o resto da caixa respeita a zona. Correção: remover o par dianteiro (cunhas no corpo + cilindros na tampa de cima) e prender a tampa frontal pela borda dianteira da tampa de cima (opção A de 18/12/2026), mantendo apenas os 2 M3 traseiros do topo.

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_zona.py
```

