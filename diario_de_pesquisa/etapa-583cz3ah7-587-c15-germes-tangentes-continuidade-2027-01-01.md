# AH.7.587-C15 — germes tangentes e continuidade geométrica

**Data:** 01/01/2027

## Construção

Para cada segmento levantado \([p,q]\), registram-se os germes tangentes exteriores nos extremos: \(q-p\) em \(p\) e \(p-q\) em \(q\). Cada vetor racional é convertido em vetor inteiro primitivo, preservando o sinal, e o ponto-base é reduzido módulo \(\mathbb Z^4\).

Em cada classe de extremo, dois germes opostos são classificados como candidatos a continuidade colinear. A aplicação afim atua nos pontos-base por \(f\) e nos vetores tangentes por sua parte linear \(H\). O verificador compara exatamente o conjunto de germes antes e depois dessa ação.

## Interpretação

A presença de germes \(d\) e \(-d\) na mesma classe é condição local necessária para concatenar dois pedaços colineares através da colagem toroidal. Não é, isoladamente, critério suficiente para fundir segmentos: é necessário verificar que a classe de junção não é uma interseção genuína de outras famílias do arranjo e que os interiores dos segmentos não se sobrepõem.

## Limite

A etapa identifica candidatos a continuidade e testa a invariância do conjunto de germes. Não realiza ainda a concatenação maximal nem fornece contagem de arestas toroidais. Também não constrói o poset de faces nem o complexo de cadeias.

## Próxima etapa

AH.588: cruzar os candidatos de continuidade com a incidência das famílias de hiperplanos na classe de junção, para separar pontos regulares de interseções genuínas do arranjo.
