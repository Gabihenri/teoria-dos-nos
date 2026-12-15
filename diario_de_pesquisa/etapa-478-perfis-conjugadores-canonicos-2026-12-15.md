# Etapa 478 — perfis de representantes canônicos de conjugadores — 15/12/2026

## Pergunta

A deduplicação exata de palavras que representam o mesmo elemento de trança pode reduzir a quantidade de avaliações do perfil Laurent, sem perder o melhor resultado quando se escolhe um representante canônico por elemento?

## Método

1. Enumerar todas as palavras conjugadoras nos geradores de Artin até comprimento quatro.
2. Calcular a ação de Artin em \(F_n\) e agrupar palavras com a mesma automorfia.
3. Para cada elemento distinto, reter a palavra *shortlex*: menor comprimento e, em empate, menor sequência lexicográfica de índices e sinais.
4. Formar \(x\beta x^{-1}\), verificar exatamente a igualdade do colchete do fecho e avaliar todos os cortes cíclicos.
5. Comparar o melhor candidato com a busca bruta da Etapa 476.

A fidelidade da representação de Artin fundamenta a igualdade de elementos de trança. A escolha shortlex é canônica apenas dentro da bola de palavras de comprimento quatro.

## Questão conceitual importante

Deduplicar elementos de trança não autoriza descartar automaticamente todas as outras grafias de um mesmo elemento quando o objetivo depende da palavra escrita: duas palavras equivalentes no grupo podem produzir perfis DP diferentes. Esta etapa mede uma estratégia específica — uma grafia canônica por elemento — e compara o seu melhor resultado com a busca bruta. Não afirma que a estratégia preserve todos os ótimos possíveis entre grafias alternativas.

## Fundamentação

A ação fiel de Artin foi verificada na Etapa 477. Para a fundamentação sobre a representação e algoritmos de palavras/conjugação, ver Shpilrain (2002), *Representing braids by automorphisms*: https://arxiv.org/abs/math/0203167; Birman, Ko e Lee (1998): https://www.math.columbia.edu/~jb/bkl-newpres.pdf.

## Critério de sucesso

A CI deve confirmar igualdade exata do colchete para cada representante canônico, contabilizar os cortes avaliados e comparar o melhor vetor, conjugador e deslocamento com o certificado da Etapa 476.

**Status:** homologada; resultados certificados abaixo.


## Resultado homologado

**CI:** PASS — [workflow 49547633632](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49547633632), job 152553027048.

| Fios | Palavras brutas | Elementos distintos | Cortes avaliados com representantes canônicos | Melhor objetivo |
|---:|---:|---:|---:|---|
| 2 | 31 | 9 | 328 | [11, 10, 1, 2] |
| 3 | 341 | 115 | 3.540 | [59, 17, 9, 5] |
| 4 | 1.555 | 469 | 10.912 | [66, 7, 5, 14] |

Em todos os casos, a busca canônica reproduziu exatamente o melhor objetivo, o conjugador identidade e o corte ótimo da Etapa 476. A igualdade exata do colchete foi verificada para cada conjugador canônico.

Para quatro fios, o número de avaliações de cortes caiu de 36.700 para 10.912, uma redução de aproximadamente 70,26%, mantendo o mesmo ótimo observado. Para três fios, caiu de 10.688 para 3.540; para dois fios, de 1.188 para 328.

Certificado: [borromean_stage478_canonical_conjugator_profiles.json](../certificados/borromean_stage478_canonical_conjugator_profiles.json).

**Interpretação cuidadosa:** a redução vale para a estratégia de uma representação shortlex por elemento de trança. Como o custo DP depende da palavra apresentada, grafias alternativas do mesmo elemento podem ter custos diferentes; portanto, esta etapa não prova que o ótimo global sobre todas as grafias seja preservado.
