# Etapa 380 — Andrews–Curtis com estados exatos, profundidade 3 — 15/12/2026

## Correção metodológica

A busca da Etapa 379 identificava estados por permutação, inversão e conjugação individual dos relatores antes de expandi-los. Essas identificações são movimentos de Andrews–Curtis, mas a redução prematura de representantes pode interferir na aplicação subsequente de produtos entre relatores. Nesta etapa, para evitar essa possível perda de caminhos, mantemos triplas ordenadas exatas em cada estado intermediário.

## Busca

A busca bidirecional em largura permite até três movimentos a partir de cada apresentação. Os movimentos são: inverter um relator; permutar dois relatores; multiplicar um relator à esquerda ou à direita por outro relator ou seu inverso; conjugá-lo por um gerador livre ou seu inverso. Cada transição guarda seu tipo e índices para permitir reconstrução do caminho.

## Interpretação

Uma interseção fornece um caminho explícito de Andrews–Curtis, verificável por redução livre. A ausência de interseção é somente um resultado negativo dentro do limite de profundidade e do conjunto finito de conjugadores usados; não demonstra não equivalência nem desigualdade dos fechos normais.

O script valida as contagens e qualquer testemunho contra o certificado versionado. A CI executa a mesma busca.

## Resultado computacional

A busca exata examinou 51.903 estados a partir da apresentação candidata e 51.907 a partir da apresentação de Wirtinger. Em cada lado, a distribuição por profundidade foi 1, 48, 1.640 e 50.214 (candidata), respectivamente 1, 48, 1.640 e 50.218 (Wirtinger). Não houve interseção entre as duas órbitas limitadas, portanto não foi produzido caminho de Andrews–Curtis.

A busca conserva triplas ordenadas exatas, sem identificar representantes intermediários por conjugação, inversão ou permutação. Isso evita a redução prematura de estados antes de operações de multiplicação. A busca continua limitada: a ausência de interseção até profundidade 3 não é uma prova de não equivalência.

