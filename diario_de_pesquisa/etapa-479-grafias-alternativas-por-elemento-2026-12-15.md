# Etapa 479 — comparação de grafias alternativas por elemento de trança — 15/12/2026

## Pergunta

A escolha de uma palavra shortlex por elemento de trança, usada na Etapa 478, preserva o melhor perfil DP que pode ser obtido por outras grafias do mesmo elemento dentro da bola de palavras de comprimento quatro?

## Método

Para cada largura:
1. enumerar todas as palavras conjugadoras até comprimento quatro;
2. agrupar por igualdade exata da ação fiel de Artin;
3. em cada classe finita de grafias, identificar a palavra shortlex;
4. formar os conjugados, verificar exatamente o colchete e avaliar todos os cortes cíclicos;
5. comparar, elemento a elemento, o melhor custo entre todas as grafias com o melhor custo da grafia shortlex;
6. comparar os ótimos globais com as Etapas 476 e 478.

Esta etapa testa explicitamente o limite conceitual da redução da Etapa 478: equivalência de elementos não implica igualdade de custo para grafias distintas.

## Critério de sucesso

A CI deve contabilizar todas as palavras e cortes, confirmar igualdade exata do colchete, quantificar elementos cujo melhor custo ocorre em grafia não canônica e reproduzir o ótimo global das etapas anteriores.

## Limitações

A comparação é exaustiva apenas entre grafias no conjunto finito de palavras de comprimento até quatro. Não explora todas as palavras que representam cada elemento, não resolve conjugação e não inclui movimentos de Markov.

**Status:** aguardando CI.
