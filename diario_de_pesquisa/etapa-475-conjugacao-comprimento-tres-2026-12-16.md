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
