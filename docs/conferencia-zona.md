# Conferência da zona de exclusão de 17 mm sobre a placa

Gerado por `tools/conferir_zona.py` em 19/12/2026 12:38 (relógio da máquina).

Regra adotada em 19/12/2026 (Angelo): o dissipador é a peça mais alta da placa do YS-S100L e tem **17,0 mm**; nada da caixa pode ocupar o volume sobre a placa maior até 17,0 mm acima da face de cima dela. O fantasma `openscad/placa-referencia.scad` representa essa zona como um paralelepípedo (`zona_alta()`, `parte = "zona"`; no `case-v2.scad`, checkbox `mostrar_zona` / `_parte = "zona"`).

- Zona no referencial do case: (29,43; 15,90; 11,40) → (124,72; 86,30; 28,40) · (95,30; 70,40; 17,00) mm · volume 114.055,0 mm³ (placa 95,30 × 70,40 mm, 17,0 mm acima do topo em z 11,40..28,40).
- Medição: raios verticais em grade de 0,4 mm sobre a placa (0,16 mm² por coluna, 41888 colunas); volume = soma do comprimento sólido dentro da zona × área da coluna.

## Ocupação da zona pelas peças

| peça | volume na zona (mm³) | área em planta (mm²) | faixa x (mm) | faixa y (mm) | z (mm) |
|---|---|---|---|---|---|
| corpo | 0 | 0 | — | — | — |
| traseira | 0 | 0 | — | — | — |
| tampa_topo | 0 | 0 | — | — | — |
| tampa | 0 | 0 | — | — | — |
| **total** | **0,0** | **0,0** | | | |

Área em planta da placa: 6.702,1 mm²; a ocupação é 0,00 % dela.


Sem conflito: nenhuma peça da caixa ocupa a zona. Os 4 M3 do topo estão em x 19,0 (= PR); a cunha vai até x 23,2 e a placa começa em x 29,425 (MONT_X) — folga lateral de 6,2 à esquerda e 2,1 à direita.

## Teto sobre a placa

- Folga acima da placa (corpo + tampa de cima) nas colunas sem conflito: mínima **22,20 mm** em (x=74,82; y=16,10).
- No miolo da placa: folga mínima 22,20 mm.
- Topo da zona em z 28,40 → sobram **5,20 mm** até o teto no ponto mais justo. A zona cabe na altura.

## Conclusão

**OK** — nenhuma peça da caixa dentro da zona de 17 mm (teto 22,2 mm acima da placa: 5,20 mm livres acima do topo da zona).

## Como reproduzir

```sh
cd /opt/data/workspace/ys-s100l-case
env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/conferir_zona.py
```

