# AH.7.631-C15 — invariância do grafo de candidatos sob uma família ampliada de GL(4,Q)

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI aprovada (run `53075105182`, job `164351470465`).

## Questão

A invariância observada em AH.630, para cisalhamentos unimodulares de determinante 1, também é confirmada em uma família racional que inclui escalas, reflexão, permutação de coordenadas e matrizes com determinante diferente de 1?

## Método

O verificador reutiliza os modelos finitos e a construção do grafo de candidatos de AH.628. Para cada modelo, compara exatamente a assinatura rotulada do grafo original com as assinaturas obtidas após sete transformações racionais invertíveis explícitas em dimensão quatro: identidade, escala diagonal racional, reflexão de determinante negativo, transposição de coordenadas, cisalhamento racional com coeficiente 1/2, cisalhamento triangular racional e matriz triangular racional com diagonal não unitária. A não singularidade é verificada por eliminação gaussiana exata sobre frações.

## Fundamentação

Se A é linear invertível e v=c u, então Av=c Au, com o mesmo escalar c. Assim, a relação de raios iguais/opostos e a não colinearidade são preservadas. A afirmação geral decorre algebricamente para qualquer A em GL(4,Q); a execução finita aqui é uma auditoria da implementação em uma família ampliada, não a prova desse lema.

## Limites

As transformações atuam somente nos vetores tangentes, mantendo fixos os rótulos dos vértices e das incidências. Não se verifica que cada transformação seja induzida por um automorfismo do quociente toroidal, nem se conclui equivalência de imersões ou equivalência topológica global. Os resultados computacionais dependem dos modelos finitos AH.583 e das sete matrizes declaradas.

## Classificação

**Demonstrável algebricamente:** preservação da proporcionalidade e do sinal do fator por qualquer transformação linear invertível do mesmo espaço vetorial.
**Verificado computacionalmente:** igualdade exata das assinaturas dos grafos para a família racional explícita; 3 modelos, 9.024 germes e 21 comparações modelo-mapa (CI `53075105182`).
**Em aberto:** compatibilidade com transformações induzidas no quociente e com a estrutura topológica global.
