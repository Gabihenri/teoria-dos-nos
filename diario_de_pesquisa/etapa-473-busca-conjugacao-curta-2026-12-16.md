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
