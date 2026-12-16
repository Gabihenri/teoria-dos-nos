# Etapa 583-CZ.3-AH.7.37 — vizinhança de uma troca do sextuplo extremo

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 90 vizinhos distintos por holonomia, recálculo integral da testemunha fixa em 80 dígitos, reconciliação com AH.7.36, CI aprovada e artefato conferido.

## Pergunta e universo

A AH.7.35 localizou o máximo global de sexta diferença no sextuplo Q*=P04–P05–P11–P18–P20–P24, com testemunha P13/`11111111` em ambas as holonomias. A AH.7.36 revelou cancelamento intenso entre as 64 parcelas. Esta etapa testa se Q* é um pico local ou parte de uma região próxima de valores elevados.

Uma vizinhança de uma troca substitui um dos seis membros de Q* por uma classe fora de Q*. Para preservar a testemunha P13, excluíram-se as seis trocas que inseririam P13 no conjunto removido. Restam 15 substituições admissíveis por membro, totalizando exatamente 90 vizinhos distintos por holonomia.

## Método e controles

Foram recalculadas as marginais de todos os estados de subconjunto necessários a Q* e aos 90 vizinhos, a partir dos dados-fonte. A diferença finita da célula fixa P13/`11111111` foi acumulada em precisão arbitrária de 80 dígitos. O valor central foi reconciliado com AH.7.36 dentro de 10^-70. Para cada vizinho, o máximo global de I6, sua testemunha e o número de cruzamentos foram recuperados do censo integral homologado AH.7.35, cujo SHA-256 foi validado.

Os controles sintéticos verificaram cardinalidade 90, ausência de duplicatas, diferença simétrica de exatamente duas classes e preservação de P13. Os resultados abaixo referem-se à vizinhança local definida, não a uma nova varredura de todos os sextuplos.

## Resultado principal: Q* é um máximo local estrito para a testemunha fixa

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| I6 central em P13/`11111111` | +0,2914286048993862 | +0,2974132210608418 |
| Vizinhos examinados | 90 | 90 |
| Vizinhos com maior |I6| na testemunha fixa | 0 | 0 |
| Posição do centro entre centro + 90 vizinhos | 1º | 1º |
| Vizinhos em que a testemunha fixa também maximiza I6 global | 3 | 1 |

O sextuplo central supera em mais de dez vezes o vizinho mais forte na testemunha fixa:

- {1,4}: substituição P04 → P25, I6 = +0,027914788604 bit.
- {2,3}: substituição P04 → P25, I6 = +0,028567718808 bit.

Em ambas as holonomias, os três vizinhos mais fortes da testemunha fixa substituem P04, P20 ou P24 por P25:

| Troca | {1,4}: |I6| (bits) | {2,3}: |I6| (bits) |
|---|---:|---:|
| P04 → P25 | 0,027914788604 | 0,028567718808 |
| P20 → P25 | 0,027814755069 | 0,028364171833 |
| P24 → P25 | 0,027698956558 | 0,028143210710 |

A convergência das mesmas três trocas nas duas holonomias é um padrão local relevante. Mesmo nesses casos, o valor da testemunha fixa cai para cerca de um décimo do valor central.

## Efeito da classe inserida

A classe adicionada é um fator forte na paisagem local. A média de |I6| da testemunha fixa, agrupada pelas seis trocas que inserem cada classe, é:

| Classe inserida | {1,4}: média |I6| (bits) | {2,3}: média |I6| (bits) |
|---|---:|---:|
| P25 | 0,018112130 | 0,018436468 |
| P17 | 0,008603236 | 0,008279793 |
| P01 | 0,001316442 | 0,001663574 |
| P10 | 0,000981606 | 0,001238692 |
| P09 | 0,000650501 | 0,000819825 |
| P23 | 0,000416045 | 0,000524183 |

P25 produz a maior média e o maior valor individual nas duas holonomias; P17 aparece em segundo lugar. Várias classes externas produzem resíduos muito pequenos, chegando à escala de 10^-80 em {2,3}; esses valores são compatíveis com o limite numérico da acumulação em 80 dígitos e não devem ser interpretados como estrutura residual real.

## Efeito da classe retirada

Agrupando por classe retirada do sextuplo central, as médias mais altas ocorrem ao retirar P04, P20 ou P24:

| Classe retirada | {1,4}: média |I6| (bits) | {2,3}: média |I6| (bits) |
|---|---:|---:|
| P04 | 0,003015192 | 0,003115671 |
| P20 | 0,002969469 | 0,003052352 |
| P24 | 0,002924450 | 0,002990501 |
| P18 | 0,001062385 | 0,001103802 |
| P05 | 0,001040837 | 0,001075198 |
| P11 | 0,001019809 | 0,001047490 |

Essa hierarquia repete, em escala local, a assimetria já observada nas seis faces de quinta ordem da AH.7.36: P04, P20 e P24 se comportam de modo distinto de P05, P11 e P18.

## Máximo da testemunha fixa versus máximo global do vizinho

A testemunha P13/`11111111` é também a maximizadora global de I6 em apenas 3 dos 90 vizinhos de {1,4} e 1 dos 90 de {2,3}. Em outros vizinhos, a célula globalmente extrema muda de classe retida ou de palavra D8. Portanto, a paisagem da célula fixa não pode ser confundida com a paisagem dos máximos globais.

O padrão de cruzamentos também não acompanha a magnitude da interação: os três vizinhos de maior |I6| têm apenas 2 a 6 eventos de cruzamento; alguns vizinhos com interação praticamente nula têm mais cruzamentos. Isso reforça a separação entre resíduo algébrico e instabilidade classificatória.

## Conclusão científica

**Conclusão AH.7.37:** Q*=P04–P05–P11–P18–P20–P24 é um máximo local estrito da função |I6(P13;11111111)| no grafo das 90 substituições admissíveis, nas duas holonomias. A maior queda local ocorre ao substituir P04, P20 ou P24 por P25; P17 é a segunda classe externa mais influente. A estrutura local é semelhante entre holonomias, embora as testemunhas que maximizam cada vizinho mudem.

Esse resultado não prova que Q* seja máximo local para todas as células classe–palavra em qualquer vizinhança ampliada, nem estabelece ótimo global fora do censo finito AH.7.35. A análise é descritiva da partição rotulada; não demonstra causalidade, invariância por isotopia, universalidade ou significância estatística.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_37_one_swap_extremal_neighborhood.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_37_one_swap_extremal_neighborhood.py` — quatro controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-37.yml`.
- CI: [49930267024 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49930267024).
- Commit da execução final: `d9a959f8befec1a1f8b96701399081b2d3726733`.
- Artefato: 17059092398, `borromean-stage583cz3ah7-37-one-swap-extremal-neighborhood`.
- SHA-256 ZIP: `2e4607effb9db9e1f73a18f73c89e7027c9d279c4920c87b8f2a886ab2316c3e`.
- SHA-256 JSON: `64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
