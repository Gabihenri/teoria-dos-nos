# Etapa 467 — comparação pareada da aritmética da fronteira — 15/12/2026

## Objetivo

Comparar a versão SymPy e a versão Laurent esparsa da mesma programação dinâmica, sem confundir o efeito da representação algébrica com uma mudança no algoritmo de conectividade.

## Desenho experimental

Cinco palavras de tranças com largura 2, 3 e 4 são processadas por ambas as implementações. Para cada caso registramos tempo, pico de memória rastreada, suporte Laurent, estados máximos e transições.

A transição de conectividade é compartilhada: as duas implementações chamam a mesma função \`transition\` e a mesma rotina de fechamento. A diferença intencional está no armazenamento e nas operações dos coeficientes.

## Critérios de validação

1. Igualdade polinomial exata entre os resultados.
2. Mesmo número máximo de estados.
3. Mesmo número de transições.
4. Mesmo tamanho do suporte Laurent após expansão.

## Interpretação

Os resultados podem sustentar uma comparação empírica local, não uma afirmação universal de superioridade. O tempo e a memória rastreada dependem do ambiente de CI. A complexidade combinatória permanece determinada pela conectividade; a representação esparsa altera o custo das operações nos coeficientes.

## Próxima etapa — 468

Investigar o crescimento do suporte e dos coeficientes ao longo das camadas, identificar cancelamentos e comparar famílias com padrões de cruzamentos diferentes.

**Status:** aguardando CI.


## Resultados homologados — CI 49543529133

Os cinco casos passaram na igualdade polinomial exata, com a mesma conectividade, contagem de estados e transições nas duas implementações. No runner desta execução, a versão esparsa foi mais rápida e usou menos memória rastreada em todos os casos medidos.

| Caso | Cruzamentos | SymPy (s) | Esparso (s) | Memória SymPy | Esparsa |
|---|---:|---:|---:|---:|---:|
| 2 fios, positivo | 20 | 0,654269 | 0,004115 | 675.330 B | 7.464 B |
| 2 fios, alternado | 24 | 0,006483 | 0,003078 | 9.702 B | 3.464 B |
| 3 fios, misto | 18 | 0,237655 | 0,008454 | 183.359 B | 7.608 B |
| 3 fios, cíclico | 20 | 0,402089 | 0,009200 | 310.297 B | 7.776 B |
| 4 fios, cíclico | 12 | 0,441620 | 0,013206 | 342.266 B | 15.512 B |

A comparação isola a representação algébrica porque a função de transição de conectividade é compartilhada. O resultado indica uma vantagem empírica clara da representação esparsa nestes cinco casos, mas não prova superioridade universal nem altera o limite combinatório da DP.
