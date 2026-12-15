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


## Resultados homologados — CI 49544182179

A amostra fixa completou 24 palavras e todas as verificações de prefixo coincidiram exatamente com a DP SymPy.

- Maior suporte por estado: 15 termos, em uma palavra de 3 fios e 24 cruzamentos.
- Maior coeficiente absoluto: 122 (7 bits), no mesmo caso.
- Maior número de estados vivos: 14, em uma palavra de 4 fios e 12 cruzamentos.

A amostra aleatória encontrou crescimento de suporte e de coeficientes maior que o das famílias determinísticas da Etapa 468. Isso demonstra que os padrões anteriores não podem ser generalizados sem hipóteses adicionais. Ainda não é uma cota de pior caso.
