# Etapa 583-CZ.3-AH.7.30 — vulnerabilidade à fronteira e robustez das classes

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 44 censos leave-one-class-out derivados das fontes originais, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato verificado.

## Pergunta

Quais pares classe–palavra são mais vulneráveis à fronteira R=1? Quais permanecem estáveis mesmo sob a exclusão de qualquer outra classe? A vulnerabilidade observada é a mesma nas holonomias {1,4} e {2,3}?

## Método

Para cada par positivo classe–palavra (c,w), calculou-se:
\[
d_0(c,w)=|\log_2R_{wch}|.
\]
Em seguida, foram removidas individualmente as outras 21 classes exatas, sempre recalculando N_h, n_wh e todos os R das classes remanescentes.

Para cada par, registraram-se:
- deslocamento máximo \(S_{\max}=\max_q|\log_2(R^{(-q)}/R)|\);
- menor distância à fronteira alcançada em qualquer exclusão;
- número de cenários que cruzam o limiar de 0,10 bits;
- razão de vulnerabilidade \(V=S_{\max}/d_0\), indefinida quando \(d_0=0\).

A razão V é um índice relativo de sensibilidade, não uma probabilidade. Um valor alto pode resultar de distância inicial muito pequena; por isso deve ser interpretado junto ao deslocamento absoluto e ao número real de cruzamentos. A análise distingue um voto por par classe–palavra da exposição ponderada pela multiplicidade.

## Resultado geral

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Pares classe–palavra positivos | 660 | 660 |
| Pares próximos no censo-base | 11 | 4 |
| Pares que cruzam o limiar em ao menos uma exclusão | 15 | 8 |
| Eventos totais de cruzamento | 62 | 24 |
| Pares próximos que nunca cruzam | 3 | 3 |
| Pares inicialmente fora que entram na faixa | 7 | 7 |
| Maior deslocamento absoluto (bits) | 1,368760 | 0,565646 |
| Mediana do deslocamento máximo (bits) | 0,325264 | 0,310567 |
| Exposição ponderada por multiplicidade (componente × exclusão) | 946 | 432 |

A holonomia {1,4} apresenta maior amplitude máxima e mais eventos de cruzamento. O número de pares que cruzam ao menos uma vez também é maior, apesar de ambas as holonomias terem sete pares inicialmente fora que entram na faixa.

## Classes próximas mais robustas: palavra 11111111

Nas duas holonomias, os pares P04, P20 e P24 / 11111111 permanecem dentro da faixa em todas as 21 exclusões aplicáveis a cada classe.

| Holonomia | Classe | Distância inicial (bits) | Maior deslocamento (bits) | Menor distância alcançada (bits) |
|---|---|---:|---:|---:|
| {1,4} | P24 | 0,043578 | 0,035898 | 0,007680 |
| {1,4} | P20 | 0,057412 | 0,035898 | 0,021513 |
| {1,4} | P04 | 0,071643 | 0,035898 | 0,035744 |
| {2,3} | P24 | 0,038370 | 0,035005 | 0,003365 |
| {2,3} | P20 | 0,054525 | 0,035005 | 0,019520 |
| {2,3} | P04 | 0,071206 | 0,035005 | 0,036201 |

Esses seis pares são robustos no sentido operacional estrito adotado: nenhuma exclusão individual os retira da faixa. P24 é o mais próximo da fronteira sob pelo menos uma exclusão, com distância mínima de 0,007680 bits em {1,4} e 0,003365 bits em {2,3}. Portanto, “não cruzar” não significa estar longe da fronteira.

A palavra-alvo também contém pares inicialmente próximos, mas sensíveis:
- em {1,4}, P18, P05 e P11 estão ligeiramente fora no censo-base e entram em seis cenários cada; P25 está dentro e sai em seis cenários;
- em {2,3}, P18, P05, P25 e P11 estão ligeiramente fora no censo-base e entram em três cenários cada.

Isso refina o resultado AH.7.28: a estabilidade do ranking de 11111111 após deduplicação convive com sensibilidade de células individuais próximas ao limiar.

## Pares de maior vulnerabilidade relativa

Na holonomia {1,4}, os maiores índices V incluem:
- P24 / 01011011: V=78,22, deslocamento máximo 1,368760 bits e quatro cruzamentos;
- P20 / 01101111: V=38,39, deslocamento 0,173960 bits e um cruzamento;
- P20 / 00001001: V=32,81, deslocamento 0,341689 bits e sete cruzamentos.

O maior deslocamento absoluto é compartilhado por P24, P04 e P20 para 01011011. Os três pares são singletons e estão inicialmente próximos da fronteira; exclusões de classes com massa relevante podem deslocá-los substancialmente.

Na holonomia {2,3}, destaca-se P04 / 00001011: V=5,80, deslocamento máximo 0,522264 bits e seis cruzamentos. Os maiores deslocamentos absolutos (0,565646 bits) aparecem em várias classes para 00000000, mas essas células começam muito distantes da fronteira e não cruzam o limiar. Portanto, maior deslocamento não equivale automaticamente a maior vulnerabilidade operacional.

## Interpretação ponderada e deduplicada

A contagem deduplicada considera cada par classe–palavra uma vez, sem importar a multiplicidade. A exposição ponderada multiplica cada cruzamento pela multiplicidade da classe retida. Assim, os totais 946 e 432 representam exposições componente × exclusão, não números de eventos independentes nem observações estatisticamente independentes.

O padrão de 11111111 mostra por que as duas leituras devem permanecer separadas: P04, P20 e P24 são singletons e estáveis no limiar; P11, P18, P05 e P25 exibem cruzamentos. A multiplicidade das classes repetidas amplia sua contribuição ponderada, mas não altera o diagnóstico individual de cada par.

## Conclusão

**Conclusão AH.7.30:** a vulnerabilidade à fronteira é heterogênea e depende simultaneamente da distância inicial, do deslocamento global máximo e da frequência com que exclusões provocam cruzamentos. A holonomia {1,4} apresenta maior amplitude de perturbação e mais cruzamentos que {2,3}.

Os pares P04, P20 e P24 para 11111111 são robustos ao teste de exclusão individual nas duas holonomias, embora P24 possa ficar muito próximo do limiar. Outros pares da mesma palavra são sensíveis, especialmente P11, P18, P05 e P25. Portanto, robustez de ranking e robustez de cada célula são propriedades distintas.

Os índices são descritivos de um censo finito e determinístico. Não representam probabilidades, intervalos de confiança, significância, causalidade, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_30_boundary_vulnerability.py.
- Testes: scripts/tests/test_stage583cz3ah7_30_boundary_vulnerability.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-30.yml.
- CI: [49921599381 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49921599381).
- Artefato: 17056436234, borromean-stage583cz3ah7-30-boundary-vulnerability.
- SHA-256 ZIP: 07d2c25d3027051d514cb2d3ed3cc00ea29fedeb2edc11db4b3bd797a6164a2b.
- SHA-256 JSON: c7d9ce5591416c7873b78d873e1260e559ef48738185652c18dd4cf84f306913.
