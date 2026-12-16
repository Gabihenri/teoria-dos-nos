# Etapa 583-CZ.3-AH.7.44 — extensão global do suporte nulo a todos os sextuplos

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — universo integral de 74.613 sextuplos reconciliado, partição combinatória exata, censo AH.7.35 confrontado, três testes sintéticos aprovados e artefato conferido.

## Motivação e partição exata

A AH.7.43 demonstrou que nove classes têm massa rigorosamente zero em {2,3}. Se um sextuplo Q contém qualquer uma delas, a variável de exclusão correspondente não altera R(E); os 64 termos de I6 cancelam em pares para toda célula classe–palavra válida.

Das 22 classes positivas, nove são inativas em {2,3} e treze têm massa positiva. Logo:
\[
\binom{22}{6}=74.613,\qquad
\binom{13}{6}=1.716,\qquad
74.613-1.716=72.897.
\]
Assim, 72.897 sextuplos (97,7001%) contêm ao menos uma classe de massa nula e são forçados a I6=0 em {2,3}. Apenas 1.716 (2,2999%) são inteiramente formados pelas 13 classes ativas e podem suportar uma diferença não nula.

## Confronto com o censo integral AH.7.35

| Indicador | {1,4} — Q com classe inativa em {2,3} | {2,3} — Q com classe inativa |
|---|---:|---:|
| Sextuplos | 72.897 | 72.897 |
| Maior resíduo numérico | 0,0014036794 bit | 3,9968×10^-14 bit |
| Mediana do máximo por sextuplo | 1,6196×10^-8 bit | 1,1546×10^-14 bit |
| Sextuplos acima de 0,01 bit | 0 | 0 |
| Sextuplos acima de 0,1 bit | 0 | 0 |

Em {2,3}, o máximo de 3,9968×10^-14 bit é ruído de ponto flutuante: a prova exata da AH.7.43 estabelece I6=0 para todas as células desses 72.897 sextuplos. Em {1,4}, as mesmas nove classes têm massa positiva; portanto, não há cancelamento estrutural forçado. Os resíduos podem ser pequenos, mas não são identicamente nulos: o maior no grupo é 0,0014036794 bit.

Para os 1.716 sextuplos ativos:

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Sextuplos ativos | 1.716 | 1.716 |
| Máximo de |I6| | 0,2914286049 bit | 0,2974132211 bit |
| Sextuplos acima de 0,01 bit | 48 | 45 |
| Sextuplos acima de 0,1 bit | 8 | 2 |
| Sextuplos acima de 10^-10 bit | 1.700 | 1.708 |

Todos os 48/45 sextuplos acima de 0,01 bit e os 8/2 acima de 0,1 bit pertencem ao universo ativo de 1.716. O sextuplo dominante continua sendo P04–P05–P11–P18–P20–P24 nas duas holonomias.

## Consequência global

**Teorema combinatório AH.7.44:** para a holonomia {2,3}, qualquer sextuplo de classes que contenha ao menos uma das nove classes P03, P06, P08, P12, P15, P19, P21 ou P26 (além de P22) tem I6 identicamente zero para toda célula classe–palavra em que R esteja definida. A razão é a independência de R em relação à exclusão de uma classe com massa nula, que produz cancelamento par a par dos 64 termos.

Consequentemente, qualquer interação de sexta ordem não nula em {2,3} está necessariamente contida em um sextuplo das treze classes ativas. Isso reduz o universo combinatório potencial de 74.613 para 1.716 configurações, uma redução de 97,70%.

A mesma restrição não vale em {1,4}: as nove classes têm massa positiva nessa holonomia. O censo confirma resíduos pequenos, porém não identicamente nulos, em parte dos 72.897 sextuplos do grupo comparativo.

## Limites interpretativos

A restrição de suporte é exata para a função marginal, a partição de 22 classes e a holonomia {2,3} estudadas. Ela não prova invariância por isotopia, causalidade topológica ou universalidade fora desse universo rotulado. O censo AH.7.35 fornece uma verificação numérica; a prova global decorre da massa nula e do cancelamento pareado AH.7.43.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_44_global_zero_support_partition.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_44_global_zero_support_partition.py` — três controles combinatórios aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-44.yml`.
- CI: [49934319726 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49934319726).
- Commit da execução final: `fda0cc46b799bb917a4503ef60a3a8a76883590f`.
- Artefato: 17062530846, `borromean-stage583cz3ah7-44-global-zero-support-partition`.
- SHA-256 ZIP: `0dfb9604ccf1b63819b123a4f30733626fba396920bd0cdac53db793f2e38f1b`.
- SHA-256 JSON: `f529d0f1511916386bca028592bde229d736e4f64a53f345cd8522dd40ed2ce0`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
