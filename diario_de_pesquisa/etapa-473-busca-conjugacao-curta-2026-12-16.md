# Etapa 473 — busca por conjugação curta de tranças — 16/12/2026

## Pergunta

A redução de custo obtida por rotações cíclicas pode ser ampliada por conjugação com palavras curtas nos geradores padrão da trança?

## Construção

Para cada testemunha adversarial da Etapa 470, testar \(x\beta x^{-1}\), onde \(x\) percorre todas as palavras de comprimento 0, 1 ou 2 nos geradores \(\sigma_i^{\pm1}\). O número de conjugadores é \(1+2(n-1)+4(n-1)^2\).

Como conjugação preserva a classe de isotopia do fecho, o colchete deve permanecer idêntico. O script verifica essa igualdade exatamente para cada candidato.

## Objetivo computacional

Minimizar lexicograficamente o pico de suporte total por camada, pico de suporte por estado, tamanho em bits dos coeficientes e número de estados vivos. Empates favorecem palavras menores.

## Limitações

A busca é exaustiva apenas para conjugadores de comprimento até dois nos geradores escolhidos. Não cobre todas as apresentações Markov-equivalentes e não certifica mínimo global.

**Status:** aguardando CI.


## Resultados homologados — CI 49545210523

Foram avaliados 7, 21 e 43 conjugadores nas famílias de 2, 3 e 4 fios. Todos preservaram exatamente o colchete do fecho.

| Fios | Objetivo-base | Melhor conjugador | Objetivo obtido |
|---:|---:|---|---:|
| 2 | [16, 15, 1, 2] | \(\sigma_1^{-2}\) | [14, 13, 1, 2] |
| 3 | [65, 17, 9, 5] | identidade | [65, 17, 9, 5] |
| 4 | [93, 10, 6, 14] | \(\sigma_2^{-1}\sigma_1^{-1}\) | [74, 8, 5, 14] |

A conjugação curta melhorou os casos de 2 e 4 fios, mas não o de 3 fios. No caso de 4 fios, além do pico de suporte total, o suporte por estado caiu de 10 para 8 e o tamanho dos coeficientes de 6 para 5 bits. A busca cobre somente conjugadores de comprimento até dois nos geradores padrão; não há alegação de mínimo global.
