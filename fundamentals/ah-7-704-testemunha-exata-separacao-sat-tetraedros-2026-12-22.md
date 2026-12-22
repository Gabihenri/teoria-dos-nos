# AH.7.704 — testemunha exata de separação SAT entre tetraedros

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Tornar auditável a parte SAT da regra conservadora AH.703. Em vez de guardar apenas um booleano de separação, o inventário passa a registrar um eixo racional e sua separação projetiva estritamente positiva.

## Método

Para dois tetraedros convexos em (mathbb R^3), o conjunto de eixos SAT considerado contém:
- normais às quatro faces do primeiro tetraedro;
- normais às quatro faces do segundo tetraedro;
- produtos vetoriais entre direções de arestas de cada tetraedro.

Pelo teorema do eixo separador para politopos convexos, esse conjunto contém um eixo separador quando os tetraedros são disjuntos. Para um eixo (n), calculamos os intervalos de projeção exatos:
[
I_A=[min_{ain A}acdot n,max_{ain A}acdot n],quad
I_B=[min_{bin B}bcdot n,max_{bin B}bcdot n].
]
A margem é a distância entre os intervalos quando disjuntos. Uma margem estritamente positiva é uma testemunha verificável de separação.

## Implementação

Adicionada `_strict_separating_axis` em `scripts/audit_join_ball_pair_inventory.py`. A função devolve o eixo racional e a margem positiva. O `PairRecord.normal` guarda o eixo quando a separação SAT concorda com a inviabilidade baricêntrica exata.

Adicionado teste com dois tetraedros explicitamente separados, verificando diretamente a desigualdade entre os extremos dos intervalos de projeção.

## Limites

A testemunha SAT certifica disjunção somente quando a aritmética e a construção dos eixos são corretas. A regra AH.703 exige também que o sistema baricêntrico não tenha testemunha de interseção. Esta etapa não resolve pares cuja interseção é combinatoriamente compartilhada, nem certifica por si só a união global como 3-bola. Não prova isotopia ambiente R1.

## CI

CI **Verify oriented tangle transcription**, execução `51074839247`, job `157704463816`: `Ran 189 tests in 25.895s`, `OK`, conclusão `success`.
