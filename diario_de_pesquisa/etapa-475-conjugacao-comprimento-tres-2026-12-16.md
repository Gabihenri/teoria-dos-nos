# Etapa 475 — conjugação até comprimento três e corte cíclico — 16/12/2026

## Pergunta

A ausência de melhoria por conjugadores não triviais na otimização conjunta da Etapa 474 persiste quando ampliamos a busca de comprimento dois para comprimento três?

## Busca

Para cada uma das três tranças testemunhas:
- enumerar todos os conjugadores \(x\) de comprimento 0, 1, 2 ou 3 em \(\sigma_i^{\pm1}\);
- construir \(x\beta x^{-1}\);
- verificar igualdade exata do colchete do fecho;
- testar todos os cortes cíclicos de cada conjugado;
- minimizar o mesmo vetor lexicográfico da Etapa 474.

Número de conjugadores por largura \(n\): \(1+2(n-1)+4(n-1)^2+8(n-1)^3\).

## Hipótese experimental

A rotação da palavra original pode continuar sendo o melhor representante dentro do conjunto ampliado, mas isso precisa ser testado. Uma conjugação curta pode mudar o perfil das camadas e seu melhor corte pode superar o anterior.

## Limitações

Mesmo a enumeração completa de conjugadores até comprimento três é um subconjunto finito do grupo de tranças. Não é uma busca sobre todos os representantes Markov-equivalentes nem prova de mínimo global.

**Status:** aguardando CI.


## Resultados homologados — CI 49545937101

A busca foi concluída com sucesso. Foram testados conjugadores de comprimento até três e todos os cortes cíclicos:

| Fios | Conjugadores | Apresentações conjugadas/cíclicas | Melhor conjugador | Corte | Objetivo mínimo |
|---:|---:|---:|---|---:|---:|
| 2 | 15 | 548 | identidade | 5 | [11, 10, 1, 2] |
| 3 | 85 | 2.496 | identidade | 13 | [59, 17, 9, 5] |
| 4 | 259 | 5.596 | identidade | 11 | [66, 7, 5, 14] |

Todos os conjugados tiveram igualdade exata do colchete do fecho. Nenhum conjugador de comprimento até três melhorou o melhor corte cíclico da palavra original. Os ótimos finitos coincidem com os da Etapa 472.

**Limite da conclusão:** a enumeração é exaustiva para conjugadores com comprimento no máximo três nos geradores padrão, não para todo o grupo de tranças nem para todos os representantes Markov-equivalentes.
