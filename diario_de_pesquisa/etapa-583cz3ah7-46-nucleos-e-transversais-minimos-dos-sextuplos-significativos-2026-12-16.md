# Etapa 583-CZ.3-AH.7.46 — núcleos e transversais mínimos dos sextuplos significativos

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.45 mostrou que os sextuplos acima de 0,1 bit compartilham P20 e P24 em ambas as holonomias, enquanto nenhum elemento aparece em todos os sextuplos acima de 0,01 bit. Esta etapa transforma a observação em um problema combinatório exato: calcular interseções e conjuntos de transversalização de cardinalidade mínima.

## Objetivos

1. Calcular a interseção de todas as combinações significativas em cada holonomia e na união das holonomias, para limiares 0,01 e 0,1 bit.
2. Encontrar todos os conjuntos de cardinalidade mínima que intersectam cada sextuplo significativo (transversais/hitting sets mínimos).
3. Comparar a cardinalidade mínima e a multiplicidade das soluções entre {1,4}, {2,3} e a união.
4. Verificar se P20 e P24 são, individualmente, transversais de cardinalidade um no limiar de 0,1 bit.
5. Identificar a diferença de complexidade combinatória entre limiares: núcleo comum versus conjunto transversal mínimo.
6. Validar as listas de sextuplos com o extrato AH.7.35 de SHA conhecido, já reconciliado em AH.7.45.

## Método e controles

O universo candidato é o conjunto de treze classes ativas. Para cada família de sextuplos, será calculada a interseção global e enumeradas combinações candidatas em ordem crescente de cardinalidade até encontrar o primeiro tamanho que intersecta todos os sextuplos. Serão reportadas todas as soluções desse tamanho, não apenas uma. A família combinada usa a união deduplicada dos sextuplos das duas holonomias.

## Critério de conclusão

Homologação somente após conferência do hash do extrato, reconciliação das cardinalidades das famílias, enumeração exaustiva das combinações candidatas, testes sintéticos de transversalização/interseção, CI verde e artefato baixado/conferido por SHA-256.

## Limites interpretativos

Um transversal mínimo é uma propriedade combinatória da família finita de sextuplos selecionados por limiar. Não é um conjunto causal, um núcleo topológico invariante, nem evidência de que uma classe individual produza a interação.
