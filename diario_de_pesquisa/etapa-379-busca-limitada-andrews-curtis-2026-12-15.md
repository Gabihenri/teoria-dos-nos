# Etapa 379 — Busca limitada de Andrews–Curtis — 15/12/2026

## Objetivo

Comparar a tripla de relatores da apresentação candidata de fecho da trança com a tripla de Wirtinger por movimentos de Andrews–Curtis, que preservam o fecho normal.

## Convenções da busca

Cada estado é uma tripla de palavras de F3. Para reduzir redundância, identificamos estados que diferem apenas por:
- permutação dos três relatores;
- inversão individual de qualquer relator;
- conjugação livre individual (equivalente a rotação cíclica após redução cíclica).

Os movimentos elementares implementados substituem um relator (s_i), para (i\ne j), por (s_i s_j^{\pm1}) ou (s_j^{\pm1}s_i). A busca em largura alcança profundidade máxima 2 a partir de cada apresentação. Uma interseção das órbitas produz um caminho explícito de até quatro movimentos.

## Limites

A busca é finita e limitada. Ausência de interseção até profundidade 2 em cada lado não prova não equivalência de Andrews–Curtis, nem desigualdade dos fechos normais. A equivalência de apresentações pode exigir sequências maiores ou outras operações equivalentes.

## Verificação

O script `scripts/borromean_stage379_bounded_andrews_curtis.py` carrega o certificado, repete a busca e confere contagens e eventual testemunho. O workflow dedicado executa a verificação automaticamente.


## Resultado da execução

A busca bidirecional examinou 217 estados na órbita da apresentação candidata (1, 16 e 200 nas profundidades 0, 1 e 2) e 256 estados na órbita de Wirtinger (1, 18 e 237). Não houve interseção entre as órbitas limitadas: nenhum caminho de Andrews–Curtis de até quatro movimentos, com no máximo dois movimentos a partir de cada lado, foi certificado.

A CI 49507366014 terminou com sucesso. O resultado é apenas negativo dentro do limite escolhido; não prova não equivalência de Andrews–Curtis nem desigualdade dos fechos normais.
