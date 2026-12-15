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


## Resultados homologados — CI 49544927925

As 72 rotações foram avaliadas e todos os colchetes coincidiram exatamente com o original. O otimizador reduziu o pico de termos Laurent totais nas três testemunhas:

| Fios | Objetivo original | Melhor corte | Objetivo otimizado |
|---:|---:|---:|---:|
| 2 | [16, 15, 1, 2] | 5 | [11, 10, 1, 2] |
| 3 | [65, 17, 9, 5] | 13 | [59, 17, 9, 5] |
| 4 | [93, 10, 6, 14] | 11 | [66, 7, 5, 14] |

A ordem do vetor é: pico de suporte total, pico de suporte por estado, tamanho máximo em bits dos coeficientes e pico de estados vivos. No caso de 4 fios também houve redução do suporte por estado (10 para 7) e do tamanho dos coeficientes (6 para 5 bits). A invariância exata do colchete foi preservada.

O resultado é uma otimização exaustiva apenas entre rotações cíclicas das três palavras, não entre todos os representantes Markov-equivalentes.
