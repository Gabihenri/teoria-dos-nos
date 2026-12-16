# Etapa 583-CZ.3-AH.7.40 — decomposição fatorial da vizinhança de troca

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.37 fornece uma matriz balanceada de 6 classes retiradas × 15 classes inseridas. A AH.7.38/AH.7.39 mostraram diferenças de perfil e de escala entre as classes, mas as médias marginais não dizem se a influência de uma classe inserida depende de qual classe do sextuplo central foi removida.

## Objetivos

1. Reorganizar os 90 vizinhos como matriz completa 6×15, separadamente para cada holonomia.
2. Decompor os valores assinados I6 e os módulos |I6| em média geral, efeito marginal da classe retirada, efeito marginal da classe inserida e resíduo de interação entre o par de troca.
3. Calcular somas de quadrados e frações descritivas da variação atribuídas aos efeitos de retirada, inserção e interação, verificando a identidade de reconstrução.
4. Identificar as trocas com maior interação positiva e negativa, especialmente P25/P17 inseridas contra P04/P05/P11/P18/P20/P24 retiradas.
5. Comparar a decomposição entre {1,4} e {2,3}, mantendo a distinção entre interação na matriz assinada e interação na matriz de módulos.
6. Verificar se o efeito médio de P25 é estável ao longo das seis remoções ou se decorre principalmente de combinações específicas.

## Método e controles

A matriz é um desenho fatorial balanceado completo, com seis linhas (classe retirada) e quinze colunas (classe inserida). Para cada resposta y, será usada a decomposição:
\[
y_{ra}=\bar y+(\bar y_{r\cdot}-\bar y)+(\bar y_{\cdot a}-\bar y)+\varepsilon_{ra}.
\]
A soma de quadrados total será reconciliada com as parcelas de linha, coluna e interação. A aritmética será acumulada em precisão arbitrária de 80 dígitos. Valores residuais na escala de 10^-70 serão tratados como numericamente nulos.

## Critério de conclusão

A etapa só poderá ser homologada após validação da grade 6×15 sem células ausentes/duplicadas, testes sintéticos de decomposição balanceada, reconciliação das somas de quadrados, CI aprovada e artefato baixado/conferido por SHA-256.

## Limites interpretativos

A decomposição é descritiva de um desenho fatorial finito e não constitui ANOVA inferencial, p-valores, causalidade, invariância por isotopia ou universalidade. A interação residual quantifica não aditividade nessa matriz de substituições específica.
