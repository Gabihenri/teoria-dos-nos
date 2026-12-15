# Etapa 471 — conjugação cíclica e sensibilidade do perfil de fronteira — 16/12/2026

## Pergunta

As palavras adversariais da Etapa 470 têm perfis de custo intrínsecos ao fecho da trança, ou esses perfis dependem do ponto em que a palavra é cortada para alimentar a programação dinâmica?

## Fato matemático

Para uma palavra de trança \(\beta=uv\), a rotação cíclica \(vu\) é conjugada a \(uv\), pois \(vu=u^{-1}(uv)u\) no grupo de tranças. Pelo movimento de Markov de conjugação, os fechos são isotópicos. Logo, o colchete do fecho deve coincidir.

## Experimento

Para cada uma das três testemunhas completas da Etapa 470, serão testadas todas as rotações cíclicas: 32, 24 e 16, totalizando 72 palavras. Em cada rotação comparamos o polinômio completo exatamente e registramos estados vivos, suporte Laurent e tamanho dos coeficientes por camada.

## Interpretação pretendida

Se os polinômios coincidirem, mas os máximos intermediários variarem, isso evidencia que o custo observado da DP depende da representação linear da palavra, e não apenas do fecho da trança. Isso pode orientar heurísticas de escolha do ponto de corte sem alterar o invariante.

## Limitações

A verificação é finita e específica às três testemunhas. O argumento algébrico de conjugação cíclica é geral, mas o script não substitui a prova do teorema de Markov.

**Status:** aguardando CI.
