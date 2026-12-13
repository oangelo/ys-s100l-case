# Lista de compra — conectorização traseira do amp (atualizada 13/12/2026)

> **Lista consolidada de material em `docs/BOM.md`** (peças impressas, ferragens,
> conectores e cabos, com total). Este arquivo guarda o racional dos conectores.

Preços de listagem no AliExpress Brasil: 12/12/2026 (primeira rodada) e 13/12/2026
(reconferência de RCA e KCD1). Não é orçamento fechado nem autorização de compra;
quem fecha é o Angelo.

## Configuração final do painel (decidida 12/12)

Uma linha em z = 19,5: tecla **KCD1** 19 × 13 em x = 6..25 · **XT60E-M** recorte
16,2 × 8,4 centrado em x = 38,1 (furos Ø2,7 a 20 mm) · **3 RCA** Ø8,2 em
x = 55 / 70 / 85. Fonte **12 V** → LED da tecla na versão **12 V**.

## Comprar

| item | o que resolve | preço visto | link |
|---|---|---|---|
| **KCD1 gangorra 21 × 15, corte 19 × 13, 3 pinos com LED** | liga/desliga na traseira; escolher **12 V** na variante | R$ 11,03 (4 pçs) · R$ 13,12 (4 pçs, 928 vendidos) | item/1005005531895065 · item/1005007132896015 |
| **RCA fêmea de painel, corpo metálico cobre banhado a ouro (CMC)** | 3 saídas de alto-falante (L, R, sub) — 2 pares = 3 peças + 1 sobrando | R$ 28,10 o par (193 vendidos, conferido 13/12) | item/1005008621412888 |
| **RCA fêmea de painel, zinco banhado a ouro** (alternativa mais barata) | mesma função, corpo mais fino | R$ 14,34 o par | item/1005011802123466 |
| **XT60E-M de embutir** | entrada da fonte 12 V / 16,7 A — **o Angelo já tem** | — | Amass XT60E-M |

**Atenção no KCD1 com LED:** existe em 12 V, 24 V e 220 V e é a mesma peça por
fora — só o resistor interno muda. Fonte é **12 V** (12/12/2026): comprar a
variante **12 V**, senão não acende ou queima. Os dois anúncios acima são de 3
pinos (LED precisa do terceiro pino) e painel 21 × 15 com corte 19 × 13 — é
exatamente o recorte do modelo.

**Corrente em 12 V:** 200 W / 12 V = **16,7 A**. O DC-022 comum é de 2–3 A; a
versão de 10 A (item/1005010676649305) ainda fica abaixo. Por isso o XT60 na
entrada. Fio: 1,5 mm² (AWG 14) no mínimo, 2,5 mm² se a fonte ficar longe.

**RCA de alto-falante — ressalva:** RCA de painel comum é 2–3 A. O sub de 100 W
em 4 Ω puxa 5 A; em 8 Ω, 3,5 A. Com corpo metálico, cabo curto e uso doméstico
passa; em volume máximo contínuo o jack vira o ponto fraco. Se um dia exigir, a
troca é **1 furo de Ø13 por saída** (SP13 de 2 pinos, 13 A, item/1005008582498186,
R$ 17,09 o par soquete + plugue) — muda o modelo, hoje está Ø8,2.

## Descartado

- **GX12 2 pinos** (item/32866289897): 5 A no limite do sub e a fonte é 12 V/16,7 A.
- **Banana fêmea 4 mm** (item/1005013773328974): substituída por RCA em 12/12.
- **DC-099 / DC-022**: não servem para 16,7 A.
- **speakON / XLR**: furo de 24 mm + 40 mm de profundidade — não cabe.

## O que não precisa comprar

- **Bornes de alto-falante da placa**: os fios vão soldados no pino do plugue RCA.
  A placa tem 3 saídas (L, R e sub).
