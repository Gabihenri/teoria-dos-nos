# Etapa 472 — otimizador do ponto de corte cíclico — 16/12/2026

## Motivação

A Etapa 471 mostrou que rotações cíclicas preservam o colchete do fecho, mas alteram o suporte intermediário da DP. Isso permite otimizar a ordem linear de processamento sem alterar a trança fechada.

## Algoritmo

Para cada testemunha da Etapa 470, testar exaustivamente todas as rotações cíclicas. Minimizar lexicograficamente:
1. pico de termos Laurent totais em uma camada;
2. pico de suporte por estado;
3. maior tamanho em bits dos coeficientes;
4. pico de estados vivos;
5. menor deslocamento como desempate.

Cada candidato deve produzir exatamente o mesmo colchete que a palavra original.

## Escopo

A otimização é exaustiva apenas entre os cortes cíclicos das três palavras escolhidas. Não busca todos os representantes Markov-equivalentes nem afirma otimalidade global.

**Status:** aguardando CI.
