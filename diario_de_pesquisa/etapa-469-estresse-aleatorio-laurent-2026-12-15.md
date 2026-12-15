# Etapa 469 — estresse reprodutível com palavras aleatórias — 15/12/2026

## Objetivo

Testar se os perfis encontrados nas famílias positivas e alternadas persistem em palavras de tranças com geradores e sinais escolhidos pseudoaleatoriamente.

## Protocolo

- semente fixa: \`20261215\`;
- larguras: 2, 3 e 4 fios;
- comprimentos: 12 a 32 cruzamentos;
- 24 palavras no total;
- índice do gerador e sinal escolhidos independentemente e uniformemente;
- prefixo de até 7 cruzamentos comparado exatamente com a DP SymPy.

Cada palavra registra suporte máximo por estado, suporte total, tamanho em bits dos coeficientes, estados vivos, fusões e cancelamentos.

## Limitações

A amostra é finita e depende da semente e do protocolo. Ela serve para encontrar padrões inesperados e possíveis contraexemplos, não para provar uma distribuição assintótica ou uma cota universal.

## Próxima etapa — 470

Examinar os casos extremos, ampliar prefixos de validação e tentar construir palavras adversariais que maximizem suporte ou crescimento dos coeficientes sob largura fixa.

**Status:** aguardando CI.
