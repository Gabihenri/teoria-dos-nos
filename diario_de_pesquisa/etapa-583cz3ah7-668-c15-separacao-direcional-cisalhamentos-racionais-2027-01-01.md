# AH.7.668-C15 — separação direcional sob cisalhamentos racionais

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7668_c15_direction_separation_rational_shears.py`  
**CI:** `53087494708` — sucesso.

## Objetivo

Ampliar o teste de AH.666 para transformações lineares racionais não isométricas. A ação correta sobre covetores normais, para uma transformação de coordenadas (y'=Ay), é (n'=A^{-T}n).

## Resultados computacionais

- Foram verificadas 72 matrizes de cisalhamento elementar (I+kE_{ij}), com (i\ne j) e (k\in\{-3,-2,-1,1,2,3\}).
- Foram verificadas também as duas ordens de composição para cada par dessas matrizes: 5.112 composições.
- Total: **5.184 matrizes unimodulares inteiras**.
- Em todos os casos, a família transportada manteve 5 direções excluídas, a padrão manteve 2, e a interseção permaneceu vazia.
- Todos os cálculos foram feitos com frações racionais exatas; CI terminou com PASS.

## Resultado algébrico geral

A enumeração é uma verificação finita, mas a propriedade direcional tem uma razão algébrica mais geral. Se (A\in GL(4,\mathbb Q)), a aplicação (n\mapsto A^{-T}n) induz uma bijeção no espaço projetivo de direções de covetores. Uma bijeção preserva a disjunção: se os conjuntos de direções eram disjuntos, suas imagens também são. Portanto, a separação direcional não depende de a transformação ser uma isometria ou um cisalhamento específico, desde que a mesma transformação linear invertível seja aplicada às duas famílias e ao domínio, com a ação dual correta sobre os hiperplanos.

## Limites

O resultado não afirma invariância das margens métricas, dos offsets numéricos, nem de propriedades de recorte quando se transforma apenas uma família ou se mantém o domínio fixo. A conclusão trata da disjunção de direções projetivas sob transformação linear comum e invertível. Não implica equivalência ou não equivalência topológica global dos arranjos.

**Conclusão:** AH.668-C15 homologada computacionalmente; a invariância geral da disjunção direcional sob (GL(4,\mathbb Q)) decorre adicionalmente do argumento algébrico acima.
