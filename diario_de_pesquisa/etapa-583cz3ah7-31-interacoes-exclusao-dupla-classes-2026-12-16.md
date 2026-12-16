# Etapa 583-CZ.3-AH.7.31 — interações entre exclusões duplas de classes

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 231 pares de exclusão por holonomia, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato baixado e conferido.

## Pergunta

A retirada simultânea de duas classes produz apenas a soma dos efeitos individuais observados em AH.7.28–AH.7.30, ou há não aditividade na resposta de R e na proximidade da fronteira R=1?

## Método

Para cada holonomia, foram examinados todos os pares não ordenados de classes distintas:
\[
\binom{22}{2}=231.
\]
Para cada par excluído (q,r), as marginais globais foram recalculadas a partir das 20 classes remanescentes. Para cada célula classe–palavra remanescente, comparou-se o deslocamento conjunto com a soma dos deslocamentos individuais em escala logarítmica:
\[
I(q,r;c,w)=
\log_2 R^{(-q,-r)}_{cwh}
-\log_2 R^{(-q)}_{cwh}
-\log_2 R^{(-r)}_{cwh}
+\log_2 R_{cwh}.
\]
I=0 significa aditividade exata nessa célula; I diferente de zero quantifica a não aditividade algébrica das marginais globais. Foram registrados o maior módulo de interação por par excluído, a célula testemunha, as entradas e saídas da faixa |log2 R|≤0,10, além das contagens deduplicadas e ponderadas por multiplicidade.

Essa interação é uma propriedade da transformação das marginais sob exclusão simultânea; não é uma interação causal nem um teste inferencial.

## Resultado global

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Pares de classes examinados | 231 | 231 |
| Pares com ao menos um cruzamento | 195 | 156 |
| Eventos totais de cruzamento | 1.033 | 443 |
| Entradas na faixa | 423 | 326 |
| Saídas da faixa | 610 | 117 |
| Mediana do máximo de interação por par (bits) | 0,000941 | 0 |
| Maior interação absoluta (bits) | 0,529182 | 0,394950 |
| Pares com máximo de interação superior a 0,1 bit | 7 | 7 |

A holonomia {1,4} apresenta mais do dobro dos eventos de cruzamento da {2,3}. Na {1,4}, 195 dos 231 pares excluídos alteram a classificação de ao menos uma célula em relação ao limiar; na {2,3}, isso ocorre em 156 pares.

Na {2,3}, 153 pares de exclusão têm interação máxima exatamente nula em todas as células remanescentes examinadas. Na {1,4}, nenhum dos 231 pares tem máximo exatamente nulo. A diferença indica que a não aditividade é muito mais disseminada na primeira holonomia, embora a {2,3} também contenha casos localmente intensos.

## Maiores interações algébricas

O par P13–P17 produz a maior interação absoluta nas duas holonomias:

| Holonomia | Célula testemunha | Interação (bits) |
|---|---|---:|
| {1,4} | P10 / 00000000 | +0,529182 |
| {2,3} | P23 / 00000000 | +0,394950 |

Na {1,4}, P13–P24 vem em seguida, com 0,404780 bits na célula P04 / 00001011. Na {2,3}, também aparecem interações elevadas em pares que incluem P04, P20 e P24, mas sem necessariamente provocar cruzamentos do limiar.

Isso mostra que magnitude de interação e cruzamento da fronteira são critérios distintos: uma grande interação pode ocorrer numa célula que permanece distante de |log2 R|=0,10.

## Pares com mais cruzamentos

| Holonomia | Classes excluídas | Cruzamentos | Entradas | Saídas |
|---|---|---:|---:|---:|
| {1,4} | P05–P18 | 14 | 4 | 10 |
| {1,4} | P05–P11 | 13 | 3 | 10 |
| {1,4} | P11–P18 | 13 | 3 | 10 |
| {2,3} | P05–P11 | 7 | 4 | 3 |
| {2,3} | P11–P18 | 7 | 4 | 3 |
| {2,3} | P05–P18 | 7 | 4 | 3 |

Na {1,4}, as exclusões duplas P05–P18, P05–P11 e P11–P18 formam um grupo de forte alteração da fronteira, predominantemente por saídas. Na {2,3}, os mesmos perfis aparecem entre os principais pares, mas com menos cruzamentos e predominância de entradas.

## Teste específico de 11111111

Para cada classe retida, foram testadas as 21 possibilidades de excluir, junto dela, uma segunda classe. O teste atualiza N_h e n_wh integralmente.

| Classe retida | {1,4}: cenários na faixa | {2,3}: cenários na faixa |
|---|---:|---:|
| P04 | 18/21 | 18/21 |
| P20 | 21/21 | 21/21 |
| P24 | 21/21 | 21/21 |
| P05 | 2/21 | 2/21 |
| P11 | 2/21 | 2/21 |
| P18 | 2/21 | 2/21 |
| P25 | 4/21 | 2/21 |

A descoberta central é uma revisão importante da interpretação de AH.7.30:
- P20 e P24 permanecem na faixa em todos os 21 cenários de exclusão dupla em que são retidos, nas duas holonomias.
- P04, que não cruzava a fronteira sob nenhuma exclusão simples em AH.7.30, sai da faixa em três dos 21 cenários de exclusão dupla em ambas as holonomias.
- P24 continua sendo o par mais próximo da fronteira em alguns cenários: distância máxima de 0,077911 bits em {1,4} e 0,073418 bits em {2,3}, ainda dentro do limiar de 0,10.

Logo, a robustez de P04 era válida para perturbações de primeira ordem (uma exclusão), mas não se estende a todas as combinações de segunda ordem. P20 e P24 apresentam evidência mais forte de estabilidade sob o teste realizado.

## Ponderação e deduplicação

A quantidade de pares classe–palavra próximos varia, entre os 231 cenários, de 2 a 14 em {1,4} e de 1 a 9 em {2,3}. A contagem ponderada por multiplicidade varia de 2 a 213 células-componentes em {1,4} e de 1 a 145 em {2,3}.

A ponderação amplia o peso de classes repetidas, mas não altera o fato de que cada classe exata é uma unidade no diagnóstico deduplicado. Os dois resultados devem ser mantidos separados.

## Conclusão científica

**Conclusão AH.7.31:** a exclusão dupla não é, em geral, a simples soma das respostas de exclusão simples. Há não aditividade mensurável nas marginais globais, com maior disseminação e mais cruzamentos na holonomia {1,4}. O par P13–P17 maximiza a interação absoluta nas duas holonomias, enquanto P05–P18 é o par que mais cruza a fronteira em {1,4}.

Para a palavra 11111111, a análise refinou a classificação de robustez: P20 e P24 resistem a todos os cenários de segunda ordem testados; P04 não. Portanto, a estabilidade de P04 em AH.7.30 não era robustez de ordem dois.

Os resultados são um censo determinístico das 231 combinações de exclusão entre as 22 classes. Não representam probabilidades, significância estatística, causalidade, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_31_pairwise_class_interactions.py.
- Testes: scripts/tests/test_stage583cz3ah7_31_pairwise_class_interactions.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-31.yml.
- CI: [49922174261 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49922174261).
- Artefato: 17055453623, borromean-stage583cz3ah7-31-pairwise-interactions.
- SHA-256 ZIP: 9a108260c8d7599f11609f1a2e3df73c1e15c7619cc633662045a99a15ce81c3.
- SHA-256 JSON: 817567ffc5b422bac6a8c30edaff888eb3aa4a70f209d69c20770da995be1fee.
- Witness da maior interação registrado no JSON para cada par crítico.
