# Etapa 583-CZ.3-AH.7.32 — interações de terceira ordem por exclusões triplas

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 1.540 trios por holonomia, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato baixado e conferido.

## Pergunta

As respostas de R observadas sob exclusões triplas são explicadas pelos efeitos de primeira e segunda ordem? Ou resta uma contribuição genuína de terceira ordem na transformação das marginais globais?

## Método

Para cada holonomia, foram examinados todos os trios não ordenados de classes distintas:
\[
\binom{22}{3}=1540.
\]

Para cada trio excluído (q,r,s), recalculou-se a massa total N_h e todas as marginais n_wh com as 19 classes remanescentes. Para cada célula classe–palavra remanescente, definiu-se f(E)=log2 R após excluir o conjunto E. O resíduo de terceira ordem é a diferença finita de inclusão–exclusão:
\[
\begin{aligned}
I_3(q,r,s;c,w)={}&f(\{q,r,s\})\\
&-f(\{q,r\})-f(\{q,s\})-f(\{r,s\})\\
&+f(\{q\})+f(\{r\})+f(\{s\})-f(\varnothing).
\end{aligned}
\]

Esse resíduo remove exatamente as contribuições de ordens zero, um e dois, no sentido algébrico da decomposição por diferenças finitas. O cálculo só inclui células positivas definidas em todos os oito estados necessários. Para cruzamentos da fronteira, comparou-se o estado triplo com o censo-base, usando |log2 R|≤0,10 bits.

Foram também avaliadas, para cada classe retida P04, P20, P24, P05, P11, P18 e P25 associada à palavra 11111111, todas as 210 combinações de exclusão de duas outras classes. Isso é um teste de robustez da célula retida sob perturbação dupla do restante do universo, não a exclusão da própria classe avaliada.

## Resultado global

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Trios de exclusão examinados | 1.540 | 1.540 |
| Células válidas avaliadas na diferença de terceira ordem | 131.670 | 109.060 |
| Trios com ao menos um cruzamento da fronteira | 1.456 | 1.203 |
| Eventos de cruzamento | 8.433 | 3.840 |
| Entradas na faixa | 3.233 | 2.796 |
| Saídas da faixa | 5.200 | 1.044 |
| Trios com máximo de resíduo >0,01 bit | 49 | 58 |
| Trios com máximo de resíduo >0,1 bit | 7 | 6 |
| Maior resíduo absoluto (bits) | 2,189165 | 4,899612 |

A holonomia {1,4} apresenta mais que o dobro dos eventos de cruzamento da {2,3}. As entradas e saídas também têm composição distinta: {1,4} é dominada por saídas; {2,3}, por entradas.

A mediana dos módulos dos resíduos por célula é 2,21×10^-10 bits em {1,4} e 2,78×10^-17 bits em {2,3}. Portanto, embora quase todos os trios tenham algum resíduo acima de 10^-12 por critério numérico estrito em {1,4}, isso não significa que a terceira ordem seja grande: a distribuição é fortemente concentrada perto de zero, com poucos casos de amplitude relevante. Os limiares 0,01 e 0,1 bits são mais informativos para destacar esses casos.

## Maiores resíduos de terceira ordem

O trio P04–P20–P24 maximiza o resíduo absoluto nas duas holonomias:

| Holonomia | Célula remanescente testemunha | Resíduo assinado (bits) |
|---|---|---:|
| {1,4} | P13 / 00011111 | +2,189165 |
| {2,3} | P13 / 00011111 | +4,899612 |

O grande resíduo não coincide necessariamente com muitos cruzamentos: esse trio produz apenas um cruzamento da fronteira em cada holonomia. Logo, magnitude da não aditividade de terceira ordem e alteração da classificação de proximidade são medidas diferentes.

Outros trios relevantes incluem P13–P20–P24, com resíduos máximos 0,695106 bits em {1,4} e 0,679396 bits em {2,3}; e P04–P13–P20, com 0,383305 bits em {1,4}.

## Trios que mais cruzam a fronteira

| Holonomia | Trio excluído | Cruzamentos | Entradas | Saídas |
|---|---|---:|---:|---:|
| {1,4} | P10–P13–P17 | 14 | 7 | 7 |
| {1,4} | P09–P13–P17 | 14 | 7 | 7 |
| {2,3} | P05–P11–P18 | 14 | 10 | 4 |
| {2,3} | P05–P17–P18 | 8 | 7 | 1 |

Na {1,4}, P10–P13–P17 e P09–P13–P17 lideram os cruzamentos. Na {2,3}, P05–P11–P18 é o principal trio, com predominância de entradas. O padrão de P05, P11 e P18 já aparecia nas exclusões duplas AH.7.31.

## Robustez de 11111111 sob 210 perturbações duplas

Cada linha considera a classe indicada como retida e todas as combinações de duas exclusões entre as outras 21 classes.

| Classe retida | {1,4}: na faixa | {2,3}: na faixa |
|---|---:|---:|
| P04 | 201/210 | 198/210 |
| P20 | 207/210 | 207/210 |
| P24 | 207/210 | 210/210 |
| P05 | 83/210 | 53/210 |
| P11 | 83/210 | 53/210 |
| P18 | 83/210 | 53/210 |
| P25 | 118/210 | 53/210 |

P24 é a única das três classes anteriormente destacadas que permanece na faixa em todos os 210 cenários da holonomia {2,3}. Em {1,4}, P24 fica fora em três cenários. P20 também fica fora em três cenários em cada holonomia. P04 fica fora em nove cenários em {1,4} e 12 em {2,3}.

As distâncias máximas à fronteira para esses três pares confirmam a sensibilidade:
- P04: 0,129584 bits em {1,4}; 0,132501 em {2,3}.
- P20: 0,115353 bits em {1,4}; 0,115820 em {2,3}.
- P24: 0,101520 bits em {1,4}; 0,099665 em {2,3}.

P24 em {2,3} permanece dentro da faixa por margem estreita: sua distância máxima é 0,099665 bits, enquanto a mínima chega a 0,000197 bits. Assim, estabilidade de classificação não deve ser confundida com afastamento da fronteira.

P05, P11 e P18 são bem mais vulneráveis: permanecem na faixa em apenas 83/210 cenários na holonomia {1,4} e 53/210 na {2,3}. Isso confirma que a estabilidade dos pares centrais de 11111111 não se estende uniformemente às demais classes.

## Conclusão científica

**Conclusão AH.7.32:** há contribuições de terceira ordem relevantes em um pequeno conjunto de trios, mas a maior parte da distribuição dos resíduos permanece muito próxima de zero. A holonomia {1,4} apresenta maior número de cruzamentos da fronteira; a {2,3} apresenta um caso extremo de resíduo de terceira ordem maior em módulo.

O trio P04–P20–P24 maximiza o resíduo algébrico nas duas holonomias, enquanto os trios que mais alteram a fronteira são diferentes. A análise confirma que não aditividade de terceira ordem e cruzamento do limiar são fenômenos relacionados, mas não equivalentes.

Para 11111111, P24 é o mais robusto no teste triplo em {2,3}; P20 e P24 têm apenas três saídas em 210 cenários em {1,4}, e P04 tem mais. A robustez encontrada em ordens anteriores é, portanto, condicional à ordem e à holonomia.

Os resultados são um censo determinístico finito, com diferenças finitas calculadas sobre marginais recomputadas. Não constituem evidência de causalidade, significância estatística, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_32_third_order_class_interactions.py.
- Testes: scripts/tests/test_stage583cz3ah7_32_third_order_class_interactions.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-32.yml.
- CI final: [49922829432 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49922829432).
- Artefato: 17057425967, borromean-stage583cz3ah7-32-third-order-interactions.
- SHA-256 ZIP: e9a2285e922ea724688e4f8c6fdc6f1d459559c3a03b3fb60fb208ae0e0d76cf.
- SHA-256 JSON: 6e6701c85e05820f305a48850bf74f07008a64cd09a5c63b972f5f96d71c528b.
- SHA-256 do arquivo .sha256 do artefato: d9e938f29d1e57a46a0a35a86b5bdf3fe3e5963c0767fe25db20cb122912679a.
