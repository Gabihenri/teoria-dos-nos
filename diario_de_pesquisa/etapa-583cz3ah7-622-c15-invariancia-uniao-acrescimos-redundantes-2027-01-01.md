# AH.7.622-C15 — invariância da união sob acréscimos redundantes

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073713723 (success), no escopo dos acréscimos redundantes especificados.

## Questão

Investigar se a união finita de intervalos e sua decomposição em componentes permanecem invariantes quando se acrescentam intervalos já contidos na união existente.

## Método

Para cada intervalo original, o verificador acrescenta:
- um subintervalo estritamente interior, com extremos obtidos por subdivisão racional;
- uma cópia exata do intervalo original, preservando a possibilidade de multiplicidade combinatória.

A união é recalculada antes e depois dos acréscimos. Comparam-se exatamente as listas de componentes e lacunas, usando frações racionais. Cada intervalo adicionado também deve estar contido em uma única componente original.

## Interpretação

Se aprovado, o teste mostra que esses acréscimos não alteram o suporte unidimensional da união finita. Entretanto, cópias duplicadas e subintervalos podem alterar a lista de segmentos, as multiplicidades e os dados combinatórios. Portanto, invariância da união não implica invariância de toda assinatura combinatória.

## Limites

O experimento cobre os subintervalos interiores e duplicatas construídos pelo verificador, nas famílias finitas enumeradas. Não demonstra completude global da enumeração geométrica nem equivalência topológica de links.

## Classificação

**Em verificação computacional:** invariância da união e das lacunas sob os acréscimos redundantes especificados.  
**Em aberto:** caracterização geral de redundância geométrica e completude global.
