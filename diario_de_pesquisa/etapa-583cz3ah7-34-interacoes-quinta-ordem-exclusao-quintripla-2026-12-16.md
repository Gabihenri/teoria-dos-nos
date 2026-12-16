# Etapa 583-CZ.3-AH.7.34 — interações de quinta ordem por exclusões quíntuplas

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 26.334 quíntuplos por holonomia, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato verificado por SHA-256.

## Pergunta e método

As interações de quinta ordem introduzem não aditividade relevante além das ordens inferiores? A resposta difere entre as holonomias {1,4} e {2,3}? E a concentração da palavra D8 11111111 permanece estável quando cinco classes são retiradas simultaneamente?

Foram examinados todos os quíntuplos não ordenados:
\[
\binom{22}{5}=26.334
\]
em cada holonomia. Para cada conjunto Q de cinco classes excluídas, recalcularam-se as marginais globais nas 17 classes restantes. Para cada célula classe–palavra positiva nos 32 estados necessários, definiu-se f(E)=log2 R após excluir E. O resíduo de quinta ordem é:
\[
I_5(Q;c,w)=\sum_{E\subseteq Q}(-1)^{5-|E|}f(E).
\]
A diferença finita inclui os 32 subconjuntos e elimina contribuições de ordens zero a quatro.

A proximidade da fronteira foi avaliada por |log2 R|≤0,10 bits. Foram reportadas contagens deduplicadas e exposições ponderadas pelas multiplicidades. Para 11111111, cada classe retida foi testada nas 5.985 exclusões de quatro outras classes.

## Resultados globais

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Quíntuplos examinados | 26.334 | 26.334 |
| Células válidas de quinta diferença | 2.014.551 | 1.668.618 |
| Quíntuplos com ao menos um cruzamento | 26.205 | 22.672 |
| Eventos deduplicados de cruzamento | 170.219 | 82.176 |
| Entradas na faixa | 62.068 | 59.555 |
| Saídas da faixa | 108.151 | 22.621 |
| Exposição ponderada das entradas | 1.377.562 | 1.350.399 |
| Exposição ponderada das saídas | 461.615 | 22.621 |
| Exposição acumulada de pares próximos | 177.756 | 118.330 |
| Exposição acumulada de células-componentes próximas | 1.831.652 | 1.409.174 |

A holonomia {1,4} apresenta pouco mais que o dobro dos eventos deduplicados de cruzamento. Em ambas, as entradas são numerosas; contudo, em {1,4} as saídas superam as entradas, enquanto em {2,3} as entradas predominam.

As exposições ponderadas não representam observações independentes: são contagens de componente × evento de cruzamento acumuladas ao longo dos cenários.

## Distribuição dos resíduos de quinta ordem

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Mediana de |I5| (bits) | 2,22×10^-15 | 4,44×10^-16 |
| Quíntuplos com máximo >0,01 bit | 44 | 44 |
| Quíntuplos com máximo >0,1 bit | 4 | 0 |
| Maior resíduo absoluto (bits) | 0,456005809 | 0,064838548 |

A mediana é compatível com erro numérico de ponto flutuante. A quinta ordem é praticamente nula na maioria das células avaliadas, mas não em todos os conjuntos.

O maior resíduo nas duas holonomias ocorre no mesmo quíntuplo excluído: **P04–P13–P18–P20–P24**.

- {1,4}: 0,456005809 bits, testemunha P05 / 00110011.
- {2,3}: 0,064838548 bits, testemunha P05 / 00101101.

Na {1,4}, quatro quíntuplos ultrapassam 0,1 bit; na {2,3}, nenhum. Há 44 quíntuplos acima de 0,01 bit em cada holonomia. A distribuição é esparsa e assimétrica, não uma contribuição difusa generalizada.

## Quíntuplos com mais cruzamentos

- {1,4}: P05–P11–P17–P18–P25, com 17 eventos (sete entradas e dez saídas).
- {2,3}: P05–P10–P11–P18–P25, com 14 eventos (dez entradas e quatro saídas).

Os conjuntos que maximizam o resíduo de quinta ordem não são os que maximizam os cruzamentos. A magnitude algébrica e a mudança de estado da fronteira são diagnósticos diferentes.

## Robustez de 11111111 sob 5.985 exclusões

Cada classe permanece no universo e são retiradas quatro das outras 21 classes.

| Classe retida | {1,4}: na faixa | {2,3}: na faixa |
|---|---:|---:|
| P04 | 5.087/5.985 | 5.022/5.985 |
| P05 | 2.877/5.985 | 2.387/5.985 |
| P11 | 2.877/5.985 | 2.387/5.985 |
| P18 | 2.877/5.985 | 2.387/5.985 |
| P20 | 5.535/5.985 | 5.545/5.985 |
| P24 | 5.705/5.985 | 5.842/5.985 |
| P25 | 2.882/5.985 | 2.305/5.985 |

Nenhuma classe permanece na faixa em todos os cenários quíntuplos. P24 é a mais estável entre as classes examinadas: 95,3% dos cenários em {1,4} e 97,6% em {2,3}. P20 vem em seguida, com aproximadamente 92,5% e 92,7%.

P05, P11 e P18 são muito mais vulneráveis, sobretudo em {2,3}. A estabilidade observada em ordens inferiores não se estende universalmente às exclusões de quinta ordem.

## Conclusão científica

**Conclusão AH.7.34:** a contribuição de quinta ordem é numericamente nula ou muito pequena na maioria das células, mas há uma cauda esparsa de interações relevantes. O quíntuplo P04–P13–P18–P20–P24 maximiza o resíduo nas duas holonomias; sua magnitude é cerca de sete vezes maior em {1,4} do que em {2,3}. Quatro conjuntos superam 0,1 bit em {1,4}; nenhum supera esse limiar em {2,3}.

Os cruzamentos da fronteira são mais numerosos em {1,4}, e os conjuntos que mais cruzam não coincidem com o conjunto que maximiza I5. Para 11111111, P24 mantém a maior robustez relativa, mas nenhuma classe é invulnerável às 5.985 exclusões testadas.

Os resultados são um censo determinístico finito. Não indicam causalidade, significância estatística, independência, invariância por isotopia ou universalidade. Valores próximos da precisão de máquina não devem ser interpretados como interações matematicamente distintas de zero sem análise numérica adicional.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_34_fifth_order_class_interactions.py.
- Testes: scripts/tests/test_stage583cz3ah7_34_fifth_order_class_interactions.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-34.yml.
- CI: [49923904298 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49923904298).
- Commit do workflow executado: 2fe82f1fd8647ca57a3c727618e5b206ad83455e.
- Artefato: 17058145701, borromean-stage583cz3ah7-34-fifth-order-interactions.
- SHA-256 ZIP: 93a81d5ff6f6e3694dfd200b4c4d8b00bc1af929e2a8725bc0e503f7a18b2123.
- SHA-256 JSON: f1958c7bf19b807f07d06af158cb8ee3511773d1f00bc5ad44b936d468698ca0.
- O SHA-256 interno do JSON confere com o arquivo .sha256 contido no artefato.
