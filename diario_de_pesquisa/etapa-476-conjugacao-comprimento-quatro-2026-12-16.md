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
