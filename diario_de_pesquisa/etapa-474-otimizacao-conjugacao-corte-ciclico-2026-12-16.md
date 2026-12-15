# Etapa 474 — otimização conjunta por conjugação e corte cíclico — 16/12/2026

## Objetivo

Combinar os dois mecanismos que reduziram o custo nas etapas anteriores: conjugação por palavras curtas e escolha do ponto de corte cíclico.

## Busca finita

Para cada testemunha da Etapa 470:
1. enumerar todos os conjugadores \(x\) de comprimento 0, 1 ou 2 nos geradores \(\sigma_i^{\pm1}\);
2. construir \(x\beta x^{-1}\);
3. verificar exatamente que o colchete do fecho coincide com o da palavra original;
4. testar todos os cortes cíclicos de cada conjugado;
5. selecionar o menor vetor de custo lexicográfico.

O número de cortes por conjugado é o comprimento da palavra conjugada, \(m+2|x|\).

## Fundamentação

Cada \(x\beta x^{-1}\) é conjugada a \(\beta\), e toda rotação cíclica de uma palavra também é conjugação. Assim, os fechos são isotópicos. O script calcula igualdade polinomial exata para cada conjugador; para as rotações, usa a invariância por conjugação já testada na Etapa 471.

## Limitações

A otimização é exaustiva somente no conjunto finito especificado. Não busca todos os representantes Markov-equivalentes, não minimiza número de cruzamentos e não prova mínimo global.

**Status:** aguardando CI.


## Resultados homologados — CI 49545709598

Foram avaliadas 244, 576 e 844 apresentações conjugadas/ciclicamente cortadas para 2, 3 e 4 fios, respectivamente. Todos os conjugadores curtos preservaram exatamente o colchete do fecho.

| Fios | Apresentações avaliadas | Melhor conjugador | Corte cíclico | Objetivo mínimo |
|---:|---:|---|---:|---:|
| 2 | 244 | identidade | 5 | [11, 10, 1, 2] |
| 3 | 576 | identidade | 13 | [59, 17, 9, 5] |
| 4 | 844 | identidade | 11 | [66, 7, 5, 14] |

**Resultado importante:** a conjugação curta havia melhorado as palavras sem rotação na Etapa 473, mas, quando permitimos também todos os cortes cíclicos, nenhum conjugador não trivial superou o melhor corte da palavra original. O ótimo conjunto testado coincide, portanto, com os resultados da Etapa 472.

A conclusão é restrita ao conjunto finito de conjugadores de comprimento até dois. Não é um mínimo global sobre representantes Markov-equivalentes.
