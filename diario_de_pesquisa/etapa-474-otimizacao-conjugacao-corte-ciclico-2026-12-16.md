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
