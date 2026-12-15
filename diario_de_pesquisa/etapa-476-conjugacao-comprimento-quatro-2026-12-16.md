# Etapa 476 — conjugação até comprimento quatro e corte cíclico — 16/12/2026

## Pergunta

A estabilidade observada nas etapas 474–475 persiste quando todos os conjugadores de comprimento até quatro são incluídos?

## Busca

Para cada testemunha:
1. enumerar \(x\) com comprimento 0, 1, 2, 3 ou 4 nos geradores \(\sigma_i^{\pm1}\);
2. formar \(x\beta x^{-1}\);
3. verificar a igualdade exata do colchete do fecho;
4. percorrer todos os cortes cíclicos de cada conjugado;
5. minimizar o vetor de custo lexicográfico usado nas etapas anteriores.

O número de conjugadores é \(\sum_{k=0}^{4}(2(n-1))^k\).

## Hipótese experimental

A melhor apresentação poderá continuar sendo a trança original com o corte ótimo já encontrado, mas conjugadores de comprimento quatro podem alterar o perfil intermediário de modo que os menores não conseguiram.

## Limitações

Busca finita exaustiva apenas até comprimento quatro nos geradores padrão. Não minimiza sobre toda a classe de conjugação, nem sobre todos os representantes Markov-equivalentes.

**Status:** aguardando CI.


## Auditoria bibliográfica e delimitação conceitual

A busca desta etapa é uma heurística de otimização de apresentações, não um algoritmo para resolver o problema geral de conjugação nem o problema de equivalência de fechos.

- Birman, Ko e Lee (1998), *A New Approach to the Word and Conjugacy Problems in the Braid Groups*, desenvolvem formas normais e um método para o problema de conjugação. O artigo também distingue o problema da palavra mais curta e registra sua dificuldade combinatória; portanto, enumerar palavras curtas nos geradores de Artin não equivale a percorrer toda a classe de conjugação. DOI: 10.1006/aima.1998.1761. Texto: https://www.math.columbia.edu/~jb/bkl-newpres.pdf.
- Franco e González-Meneses (2003), *Conjugacy problem for braid groups and Garside groups*, apresentam algoritmo para conjugação em grupos de tranças e grupos de Garside, aprimorando a abordagem anterior. DOI: 10.1016/j.jalgebra.2003.02.001.
- O teorema de Markov caracteriza fechos isotópicos por sequências de conjugação e estabilização/desestabilização. Logo, a busca apenas por conjugação dentro de um número fixo de fios não percorre todos os representantes Markov-equivalentes. Uma exposição contemporânea do enunciado aparece em *Positive braids and concordance*: https://proceedings.centre-mersenne.org/item/10.5802/wbln.43.pdf.
- Birman e Menasco (2006), *Stabilization in the braid groups I: MTWS*, estudam uma redução de complexidade sem aumento do índice de trança, usando templates adicionais além de estabilização, desestabilização, exchange moves e flypes. Isso reforça que uma exploração Markov mais ampla exige modelagem própria, e não apenas acrescentar conjugadores curtos. DOI: 10.2140/gt.2006.10.413.

**Cuidado de contagem:** o enumerador percorre palavras de conjugador com comprimento de 0 a 4, não classes distintas de elementos de (B_n). Relações de Artin e cancelamentos podem fazer palavras diferentes representarem o mesmo elemento. Os totais devem ser interpretados como palavras testadas, salvo deduplicação por forma normal.

## Consequência para a próxima etapa

Após homologar a CI, a continuação mais informativa não é aumentar cegamente o limite de comprimento. A próxima investigação deve comparar a busca bruta com uma representação normal de tranças (por exemplo, Garside/Birman–Ko–Lee), deduplicar conjugadores como elementos do grupo e medir quantas avaliações distintas realmente permanecem. Uma eventual extensão Markov deve ser tratada separadamente, incluindo os efeitos da mudança do número de fios.


## Resultado homologado

**CI:** PASS — [workflow 49546602900](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49546602900), job 152549591590.

| Fios | Palavras conjugadoras | Apresentações/cortes avaliados | Melhor objetivo | Conjugador | Corte |
|---:|---:|---:|---|---|---:|
| 2 | 31 | 1.188 | [11, 10, 1, 2] | identidade | 5 |
| 3 | 341 | 10.688 | [59, 17, 9, 5] | identidade | 13 |
| 4 | 1.555 | 36.700 | [66, 7, 5, 14] | identidade | 11 |

Em todos os casos, a igualdade exata do colchete do fecho foi verificada para cada conjugador. O melhor resultado permanece o conjugador identidade, com os mesmos cortes e vetores de custo da Etapa 475. Portanto, nenhum conjugador de comprimento até quatro melhorou o melhor corte cíclico da palavra original nos três testemunhos.

Certificado: [borromean_stage476_length_four_conjugation_optimizer.json](../certificados/borromean_stage476_length_four_conjugation_optimizer.json).

**Conclusão delimitada:** resultado exaustivo apenas no conjunto finito de palavras conjugadoras de comprimento até quatro nos geradores padrão. Não é mínimo global na classe de conjugação nem na classe de Markov.
