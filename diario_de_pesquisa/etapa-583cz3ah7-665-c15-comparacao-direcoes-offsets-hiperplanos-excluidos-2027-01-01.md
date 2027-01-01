# AH.7.665-C15 — comparação exata de direções e offsets dos hiperplanos excluídos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7665_c15_excluded_direction_offset_comparison.py`  
**CI:** `53086128973` — sucesso.

## Objetivo

Comparar as direções normais e os offsets racionais das famílias de hiperplanos excluídos do cubo adaptado, usando a mesma deduplicação geométrica de AH.658 e a classificação de exclusão de AH.664.

## Resultado

- Família transportada: 38 hiperplanos excluídos em 5 direções normalizadas.
- Família padrão: 8 hiperplanos excluídos em 2 direções normalizadas.
- **Interseção das direções normalizadas: vazia.** As cinco direções transportadas são exclusivas dessa família; as duas direções padrão também são exclusivas.
- Como não há direção comum, não existem pares de conjuntos de offsets a comparar nessa interseção: a igualdade de offsets em direções comuns é uma questão vazia, não uma igualdade demonstrada.

A normalização divide cada vetor normal pela primeira coordenada não nula, eliminando a ambiguidade de escala, inclusive troca global de sinal. Todos os cálculos são racionais exatos.

## Interpretação e limites

No domínio adaptado, as famílias de hiperplanos que ficam estritamente fora do cubo apresentam conjuntos disjuntos de direções normais não orientadas. Isso reforça a distinção entre os dois arranjos finitos recortados, mas não prova que os arranjos completos sejam topologicamente distintos, nem que a diferença persista em outros domínios ou sob outra transformação.

**Conclusão:** AH.665-C15 homologada computacionalmente, com a ressalva de escopo ao cubo adaptado.
