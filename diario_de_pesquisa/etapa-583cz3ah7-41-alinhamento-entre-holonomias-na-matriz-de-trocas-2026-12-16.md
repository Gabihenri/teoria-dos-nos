# Etapa 583-CZ.3-AH.7.41 — alinhamento entre holonomias na matriz de trocas

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.40 encontrou decomposições fatoriais muito semelhantes nas holonomias {1,4} e {2,3}: cerca de 76% da variação de |I6| é atribuída à classe inserida e cerca de 20,5% à interação específica do par. Os maiores pares positivos e negativos também coincidem. Esta etapa quantifica o alinhamento célula a célula e verifica se há uma relação de escala simples entre as holonomias.

## Objetivos

1. Reconstruir os 90 valores I6 assinados e |I6| em cada holonomia a partir da decomposição AH.7.40 e validar a identidade com a matriz de origem AH.7.37.
2. Calcular correlação de Pearson entre os 90 valores absolutos, os valores assinados não nulos e os 90 resíduos de interação fatorial.
3. Medir concordância de sinais para I6 e para os resíduos de interação, excluindo valores abaixo de 10^-70.
4. Ajustar uma escala proporcional sem intercepto entre as holonomias para I6 e |I6|, reportando fator ótimo e erro relativo residual; não pressupor igualdade exata.
5. Comparar efeitos marginais de retirada e inserção entre holonomias e verificar a estabilidade dos pares de interação mais fortes.
6. Distinguir alinhamento dos resíduos de interação (90 células) do alinhamento dos valores I6 não nulos (subconjunto menor).

## Método e controles

O artefato AH.7.40 será validado por SHA-256. Todos os cálculos de correlação, concordância e ajuste de escala serão feitos em precisão arbitrária de 80 dígitos. Valores abaixo de 10^-70 serão tratados como numericamente nulos. A reconstrução das matrizes deve coincidir com os valores AH.7.37 dentro de 10^-70.

## Critério de conclusão

A etapa só poderá ser homologada após reconstrução das 180 células, comparação das 90 interações residuais, testes sintéticos de correlação/escala/sinais, CI aprovada e artefato baixado e conferido por SHA-256.

## Limites interpretativos

Correlação e concordância entre duas holonomias são descrições deste universo finito e não demonstram equivalência topológica, invariância por isotopia, causalidade, independência ou universalidade.
