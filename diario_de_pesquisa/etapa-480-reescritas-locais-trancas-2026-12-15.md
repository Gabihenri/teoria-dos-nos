# Etapa 480 — vizinhança de reescritas locais de tranças — 15/12/2026

## Pergunta

A ausência de melhorias por grafias alternativas na bola de comprimento quatro (Etapa 479) persiste quando ampliamos a busca por reescritas locais equivalentes aplicadas uma vez às representantes shortlex?

## Método

Para cada representante shortlex de cada elemento distinto da bola de palavras de Artin de comprimento até quatro, gerar:
1. comutações distantes adjacentes, com sinais arbitrários;
2. relações de Yang–Baxter positivas e suas inversas negativas;
3. inserção de um par adjacente inverso em qualquer posição.

Cada candidata é mantida apenas se sua ação de Artin em (F_n) coincide exatamente com a da palavra original. Para cada conjugador alternativo, formar (x\beta x^{-1}), verificar a igualdade exata do colchete do fecho e avaliar todos os cortes cíclicos com a mesma função objetivo das etapas anteriores.

## Critério de sucesso

A CI deve contabilizar as reescritas e cortes, verificar a igualdade de elemento pela ação fiel de Artin, confirmar a preservação exata do colchete e comparar o melhor perfil de cada elemento com sua representante shortlex.

## Limitações

A vizinhança contém apenas uma aplicação de cada família local especificada. Não é o fecho transitivo das relações, não enumera todas as palavras equivalentes, não resolve conjugação e não inclui movimentos de Markov. Ausência de melhoria nesta vizinhança não prova otimalidade global.

**Status:** aguardando CI.
