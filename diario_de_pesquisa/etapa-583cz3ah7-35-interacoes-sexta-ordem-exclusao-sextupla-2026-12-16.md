# Etapa 583-CZ.3-AH.7.35 — interações de sexta ordem por exclusões sêxtuplas

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — censo integral de 74.613 sextuplos por holonomia, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato conferido por SHA-256.

## Pergunta e método

A sexta diferença finita revela não aditividade relevante que persista além da quinta ordem? O padrão é comum às holonomias {1,4} e {2,3}? A palavra D8 `11111111` permanece próxima da fronteira quando seis classes são excluídas simultaneamente?

Foram examinados todos os conjuntos não ordenados de seis classes:
\[
\binom{22}{6}=74.613
\]
em cada holonomia. Para cada conjunto Q de seis classes excluídas, recalcularam-se as marginais globais nas 16 classes restantes. Para cada célula classe–palavra positiva nos 64 estados necessários, definiu-se f(E)=log2 R após excluir E. O resíduo de sexta ordem é:
\[
I_6(Q;c,w)=\sum_{E\subseteq Q}(-1)^{6-|E|}f(E).
\]
A diferença finita usa os 64 subconjuntos e elimina contribuições de ordens zero a cinco. O cálculo foi integral, sem amostragem.

A proximidade da fronteira foi avaliada por |log2 R|≤0,10 bit. Cruzamentos comparam o estado de exclusão sêxtupla com a configuração-base. Contagens deduplicadas e exposições ponderadas por multiplicidade são mantidas distintas. Para `11111111`, sete classes retidas foram avaliadas em todos os 20.349 conjuntos de cinco exclusões entre as outras 21 classes.

## Resultados globais

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Sextuplos examinados | 74.613 | 74.613 |
| Células válidas de sexta diferença | 5.372.136 | 4.449.648 |
| Sextuplos com ao menos um cruzamento | 74.484 | 65.435 |
| Eventos deduplicados de cruzamento | 496.115 | 244.276 |
| Entradas na faixa | 180.852 | 177.621 |
| Saídas da faixa | 315.263 | 66.655 |
| Exposição ponderada das entradas | 3.957.640 | 3.954.749 |
| Exposição ponderada das saídas | 1.231.291 | 66.655 |
| Exposição acumulada de pares próximos | 462.493 | 328.022 |
| Exposição acumulada de células-componentes próximas | 5.168.229 | 4.105.150 |

A holonomia {1,4} apresenta aproximadamente o dobro dos eventos deduplicados de cruzamento de {2,3}. As entradas ponderadas são próximas entre holonomias, mas as saídas ponderadas são muito maiores em {1,4}. As exposições acumuladas são somas sobre cenários, não observações independentes.

## Distribuição dos resíduos de sexta ordem

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Mediana de |I6| (bits) | 2,8866×10^-15 | 1,0547×10^-15 |
| Sextuplos com máximo >0,01 bit | 48 | 45 |
| Sextuplos com máximo >0,1 bit | 8 | 2 |
| Maior resíduo absoluto (bits) | 0,291428605 | 0,297413221 |

A mediana é compatível com erro de ponto flutuante: a sexta diferença é desprezível na grande maioria das células. Existe, porém, uma cauda esparsa de conjuntos com resíduos acima de 0,1 bit.

O maior resíduo nas duas holonomias ocorre no mesmo sextuplo excluído: **P04–P05–P11–P18–P20–P24**, com testemunha na classe retida P13 e palavra `11111111`.

- {1,4}: +0,291428605 bit.
- {2,3}: +0,297413221 bits.

A coincidência do conjunto e da célula testemunha nas duas holonomias é o principal padrão comum identificado nesta ordem.

## Sextuplos com mais cruzamentos

O sextuplo que maximiza o número de cruzamentos é diferente do que maximiza |I6|:

- {1,4}: P05–P11–P13–P17–P18–P25, 21 eventos (18 entradas, 3 saídas).
- {2,3}: P05–P11–P13–P17–P18–P25, 26 eventos (25 entradas, 1 saída).

A coincidência do sextuplo de maior cruzamento entre holonomias contrasta com as diferenças de contagem e direção dos eventos. Mais uma vez, o máximo algébrico e o máximo de instabilidade classificatória não coincidem.

## Robustez de 11111111 sob exclusões sêxtuplas

Cada classe permanece no universo enquanto cinco das outras 21 são excluídas; há 20.349 cenários por classe e holonomia.

| Classe retida | {1,4}: na faixa | {2,3}: na faixa |
|---|---:|---:|
| P04 | 16.506/20.349 | 16.419/20.349 |
| P05 | 10.419/20.349 | 9.120/20.349 |
| P11 | 10.419/20.349 | 9.124/20.349 |
| P18 | 10.418/20.349 | 9.120/20.349 |
| P20 | 18.119/20.349 | 18.221/20.349 |
| P24 | 19.014/20.349 | 19.401/20.349 |
| P25 | 9.953/20.349 | 8.584/20.349 |

Nenhuma das classes avaliadas permanece na faixa em todos os cenários. P24 é a mais robusta entre as sete examinadas: 93,44% dos cenários em {1,4} e 95,34% em {2,3}. P20 vem em seguida, com 89,04% e 89,54%. P05, P11, P18 e P25 são substancialmente mais vulneráveis.

## Comparação com AH.7.34 e leitura de ordem

A quinta ordem apresentou máximos de 0,456006 bit em {1,4} e 0,064839 bit em {2,3}; quatro quíntuplos superaram 0,1 bit em {1,4}, nenhum em {2,3}. Na sexta ordem, os máximos são 0,291429 e 0,297413 bits, com oito sextuplos acima de 0,1 bit em {1,4} e dois em {2,3}.

Portanto, não há decaimento monotônico simples da cauda entre quinta e sexta ordem: o máximo diminui em {1,4}, mas aumenta em {2,3}; a contagem acima de 0,1 bit aumenta nas duas. Isso não significa que a sexta ordem seja genericamente maior: as medianas permanecem na escala de arredondamento numérico, e os eventos extremos são esparsos.

Os totais brutos de cruzamentos crescem com o número de cenários. Normalizando pelo número de sextuplos, obtêm-se aproximadamente 6,65 eventos por cenário em {1,4} e 3,27 em {2,3}, próximos das médias da quinta ordem (aproximadamente 6,46 e 3,12). Assim, o crescimento bruto não deve ser interpretado como explosão da instabilidade por cenário.

## Conclusão científica

**Conclusão AH.7.35:** a sexta diferença finita é numericamente desprezível na maioria das células, mas conserva uma cauda esparsa de interações relevantes. O mesmo sextuplo P04–P05–P11–P18–P20–P24 e a mesma testemunha P13/`11111111` maximizam o resíduo nas duas holonomias, com magnitudes próximas (0,2914 e 0,2974 bits). O sextuplo P05–P11–P13–P17–P18–P25 maximiza os cruzamentos em ambas, sem maximizar o resíduo.

A comparação com a quinta ordem não sustenta uma lei monotônica simples de decaimento. P24 segue como a classe mais robusta entre as avaliadas para `11111111`, mas não é invulnerável. O padrão sugere investigar a estrutura comum das classes P04, P05, P11, P18, P20 e P24 e a testemunha P13, antes de avançar para ordem sétima.

Os resultados são um censo determinístico finito. Não demonstram causalidade, significância estatística, independência, invariância por isotopia ou universalidade. Resíduos próximos da precisão de máquina não devem ser interpretados como interações matematicamente distintas de zero sem análise numérica adicional.

## Implementação e homologação

- Script: `scripts/analyze_stage583cz3ah7_35_sixth_order_class_interactions.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_35_sixth_order_class_interactions.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-35.yml`.
- CI: [49924871163 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49924871163).
- Commit executado: `62ee17bd126ef2171d9c7c09017e54dd684e9512`.
- Artefato: 17058633028, `borromean-stage583cz3ah7-35-sixth-order-interactions`.
- SHA-256 ZIP: `0f8e5bc9f80929ebcca62501f3845852243eda14be81c3cd655187a449256a90`.
- SHA-256 JSON: `769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato.
