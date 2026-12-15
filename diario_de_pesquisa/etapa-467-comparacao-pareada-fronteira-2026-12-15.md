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
