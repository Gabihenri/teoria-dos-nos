# Etapa 583-CZ.3-AH.7.33 — interações de quarta ordem por exclusões quádruplas

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 7.315 quartetos por holonomia, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato baixado e conferido.

## Pergunta

Depois de isolar as contribuições de primeira, segunda e terceira ordem, há interações de quarta ordem relevantes? A sensibilidade das células classe–palavra continua concentrada em alguns quartetos ou se distribui pelo espaço de exclusões?

## Método

Foram examinados todos os quartetos não ordenados de classes distintas:
\[
\binom{22}{4}=7315
\]
em cada holonomia.

Para cada quarteto excluído Q={q,r,s,t}, recalcularam-se as marginais globais com as 18 classes remanescentes. Para cada célula classe–palavra positiva em todos os 16 estados de exclusão necessários, definiu-se f(E)=log2 R após excluir o subconjunto E de Q. O resíduo de quarta ordem é:
\[
I_4(Q;c,w)=
\sum_{E\subseteq Q}(-1)^{4-|E|}f(E).
\]
A soma inclui os 16 subconjuntos, removendo as contribuições de todas as ordens inferiores. A proximidade da fronteira foi avaliada comparando o estado de exclusão quádrupla com o censo-base, sob o limiar |log2 R|≤0,10 bits.

Além da contagem deduplicada por par classe–palavra, foram somadas as multiplicidades das classes retidas para obter exposições ponderadas. Para a palavra 11111111, cada classe retida P04, P20, P24, P05, P11, P18 e P25 foi submetida a todas as 1.330 combinações de exclusão de três outras classes entre as 21 restantes.

## Resultado global

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Quartetos examinados | 7.315 | 7.315 |
| Células válidas na diferença de quarta ordem | 592.515 | 490.770 |
| Quartetos com ao menos um cruzamento | 7.189 | 6.096 |
| Eventos deduplicados de cruzamento | 44.593 | 21.031 |
| Entradas na faixa | 16.492 | 15.243 |
| Saídas da faixa | 28.101 | 5.788 |
| Exposição ponderada das entradas | 372.234 | 349.837 |
| Exposição ponderada das saídas | 133.603 | 5.788 |
| Quartetos com máximo de resíduo >0,01 bit | 48 | 58 |
| Quartetos com máximo de resíduo >0,1 bit | 1 | 0 |
| Maior resíduo absoluto (bits) | 11,949442 | 0,080553 |

A holonomia {1,4} apresenta mais que o dobro dos eventos deduplicados de cruzamento. A diferença também é marcante na composição: em {1,4}, as saídas predominam; em {2,3}, há muito mais entradas que saídas.

A ponderação por multiplicidade amplia a exposição das entradas nas duas holonomias, mas especialmente em {2,3}. As somas ponderadas representam componente × evento de cruzamento, não eventos estatisticamente independentes. A exposição de proximidade acumulada nos 7.315 cenários foi de 54.226 pares classe–palavra e 507.956 células-componentes em {1,4}; na {2,3}, 33.395 pares e 367.989 células-componentes.

## Distribuição dos resíduos de quarta ordem

A mediana do módulo do resíduo por célula é:
- {1,4}: 1,83×10^-13 bits;
- {2,3}: 2,22×10^-16 bits.

Portanto, a quarta ordem é numericamente nula ou muito próxima de zero na maior parte das células. Os casos acima de 0,01 bit são raros em relação aos 7.315 quartetos: 48 em {1,4} e 58 em {2,3}. Apenas um quarteto em {1,4} supera 0,1 bit; nenhum o faz em {2,3}.

O máximo em {1,4} é excepcionalmente alto: 11,949442 bits, no quarteto P04–P13–P20–P24, com testemunha P05 / 00110011. Na {2,3}, o mesmo quarteto maximiza o resíduo, mas o valor é 0,080553 bits, na célula P18 / 00101101.

O máximo algébrico não coincide com o quarteto de maior número de cruzamentos. Isso reforça a distinção entre interação de quarta ordem e alteração da classificação de proximidade.

## Quartetos que mais cruzam a fronteira

O quarteto P05–P11–P18–P25 é o que mais cruza a fronteira nas duas holonomias:
- {1,4}: 16 eventos, seis entradas e dez saídas;
- {2,3}: 14 eventos, dez entradas e quatro saídas.

Em {1,4}, P05–P11–P17–P18 também produz 15 cruzamentos. Os quartetos dominantes reiteram a participação de P05, P11 e P18 já observada nas etapas de segunda e terceira ordem.

## Robustez de 11111111 sob 1.330 perturbações triplas

Cada classe da tabela permanece no universo; são excluídas três das outras 21 classes.

| Classe retida | {1,4}: na faixa | {2,3}: na faixa |
|---|---:|---:|
| P04 | 1.198/1.330 | 1.176/1.330 |
| P20 | 1.275/1.330 | 1.275/1.330 |
| P24 | 1.290/1.330 | 1.320/1.330 |
| P05 | 593/1.330 | 446/1.330 |
| P11 | 593/1.330 | 446/1.330 |
| P18 | 593/1.330 | 446/1.330 |
| P25 | 661/1.330 | 440/1.330 |

P24 é o mais robusto dos pares avaliados, sobretudo em {2,3}, mas já não permanece na faixa em todos os cenários. P20 também apresenta 55 cenários fora da faixa em cada holonomia. P04 tem 132 saídas em {1,4} e 154 em {2,3}.

As distâncias máximas alcançadas reforçam que a estabilidade é gradual, não binária:
- P04: 0,193045 bits em {1,4}; 0,199257 em {2,3}.
- P20: 0,178814 bits em {1,4}; 0,182576 em {2,3}.
- P24: 0,164980 bits em {1,4}; 0,166421 em {2,3}.

Assim, a robustez de P20 e P24 observada nas exclusões de ordens inferiores diminui sob perturbações triplas do restante das classes. P05, P11 e P18 continuam muito mais vulneráveis: permanecem na faixa em 593/1.330 cenários em {1,4} e 446/1.330 em {2,3}.

## Conclusão científica

**Conclusão AH.7.33:** os resíduos de quarta ordem são esparsos e, em geral, próximos de zero. Há um caso extremo na holonomia {1,4}, concentrado no quarteto P04–P13–P20–P24 e na célula P05 / 00110011. Na holonomia {2,3}, o maior resíduo é muito menor. A não aditividade de quarta ordem não acompanha diretamente a quantidade de cruzamentos da fronteira.

A sensibilidade da proximidade de 11111111 continua a aumentar com a ordem da perturbação: mesmo P20 e P24, que resistiam a exclusões simples e duplas em certos testes anteriores, deixam a faixa em cenários de exclusão tripla de outras classes. A classe P24 conserva a maior estabilidade relativa entre as classes avaliadas, especialmente em {2,3}.

Os resultados são um censo determinístico finito das 7.315 combinações de exclusão por holonomia. As contagens ponderadas medem exposição por multiplicidade, não independência estatística. Não se inferem causalidade, significância estatística, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_33_fourth_order_class_interactions.py.
- Testes: scripts/tests/test_stage583cz3ah7_33_fourth_order_class_interactions.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-33.yml.
- CI final: [49923399656 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49923399656).
- Artefato: 17058310271, borromean-stage583cz3ah7-33-fourth-order-interactions.
- SHA-256 ZIP: a05092f757472f1c00e2082c3078b45718666c1145dff54f87b55b1ebb206865.
- SHA-256 JSON: af71ffe2c6ec1c36bf86ef8ac6b4f8a88549926063a2ab3f8be2a3ed17b17461.
- SHA-256 do arquivo .sha256 do artefato: bd3444b688b69911cce309daf97f6c1cd5df1e23f52631dd08de2b5e58aeb69d.
