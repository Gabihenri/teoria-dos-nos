# AH.7.664-C15 — classes de direções paralelas dos hiperplanos excluídos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após correção do relatório.  
**Verificador:** `verificadores/ah7664_c15_excluded_parallel_direction_classes.py`  
**CI:** `53085725312` — sucesso.

## Objetivo

Classificar, por direções normais racionais proporcionais, os hiperplanos deduplicados que não interceptam o cubo adaptado fechado. Para cada classe, comparar lado de separação, offsets e margens.

## Resultados certificados

- **Transportado:** 38 hiperplanos excluídos em 5 classes paralelas, com tamanhos 2, 6, 8, 10 e 12. Nenhuma classe ocupa os dois lados do domínio. Quatro classes ficam acima e uma abaixo. A margem mínima em cada classe é (1/2).
- **Padrão:** 8 hiperplanos excluídos em 2 classes, de tamanhos 2 e 6. Ambas ficam acima do domínio, sem classe em ambos os lados. A margem mínima é (1/2).
- A classificação usa direções normalizadas por coordenadas racionais exatas e intervalos de valores nos 16 vértices do cubo. A separação estrita é consistente com AH.663.

## Correção do verificador

A primeira execução falhou apenas na formatação do contador de lados: o código tentou converter os valores do contador em pares chave-valor. A expressão foi corrigida para ordenar e converter os itens do contador. A execução subsequente terminou com **CI success** e imprimiu todas as classes e offsets.

## Interpretação e limites

A família transportada apresenta cinco direções de exclusão, enquanto a padrão apresenta duas. Em ambas, hiperplanos paralelos de uma mesma classe permanecem no mesmo lado do cubo adaptado. Isso descreve a geometria afim finita relativa ao domínio escolhido; não prova equivalência ou não equivalência topológica dos arranjos globais, nem classifica a estrutura fora do cubo.

**Conclusão:** AH.664-C15 homologada computacionalmente, restrita à classificação exata das famílias excluídas no cubo adaptado.
