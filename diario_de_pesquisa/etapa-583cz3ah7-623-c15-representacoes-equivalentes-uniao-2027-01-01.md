# AH.7.623-C15 — representações finitas distintas da mesma união

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073765653 (success), no escopo das subdivisões e duplicações construídas.

## Questão

Duas famílias finitas distintas de intervalos podem determinar exatamente a mesma união, embora codifiquem dados combinatórios diferentes?

## Construções

Para cada classe de suporte da família enumerada, são construídas duas representações alternativas:

1. **Subdivisão:** cada intervalo é dividido em duas metades com ponto médio racional.
2. **Duplicação:** cada intervalo é copiado exatamente uma vez, introduzindo multiplicidade.

Em cada caso, comparam-se exatamente as componentes e lacunas da união original e da representação alternativa. Também se verifica que a quantidade de registros muda.

## Interpretação

A subdivisão preserva o suporte coberto, mas altera a decomposição em segmentos. A duplicação preserva a união e altera multiplicidades. Assim, a assinatura da união não determina, por si só, a representação combinatória.

## Limites

As construções fornecem exemplos explícitos de representações equivalentes, não uma classificação de todas as representações da mesma união. A equivalência é da união unidimensional finita após alinhamento, não uma equivalência de grafos ou links no toro.

## Classificação

**Em verificação computacional:** equivalência da união sob subdivisões racionais e duplicações exatas nas famílias testadas.  
**Demonstrável por construção:** cada intervalo é igual à união de suas duas metades; duplicar um conjunto de intervalos não altera sua união.  
**Em aberto:** classificação geral das representações combinatórias com suporte idêntico.
