# AH.7.705 — verificação independente da margem de separação SAT

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Completar a testemunha SAT da AH.704 com uma rotina independente que reavalie o eixo e a margem usando apenas os vértices dos dois tetraedros e os dados armazenados no certificado.

## Certificado

Cada par certificado como disjunto passa a armazenar:
- eixo racional não nulo (n);
- margem racional positiva (g).

A margem é
[
g=max{min_{bin B}b\cdot n-max_{a\in A}a\cdot n,
min_{a\in A}a\cdot n-max_{b\in B}b\cdot n}.
]
A rotina `verify_separation_witness` recalcula as projeções e exige igualdade exata com a margem declarada, além de (g>0).

## Implementação

Atualizado `scripts/audit_join_ball_pair_inventory.py`:
- campo `separation_gap` em `PairRecord`;
- armazenamento do eixo e margem retornados pelo SAT;
- função `verify_separation_witness`.

Atualizado `scripts/tests/test_join_ball_pair_inventory.py` com casos positivos e negativos: margem correta, margem adulterada e eixo nulo. Workflow de CI atualizado.

## Limites

O verificador confirma a testemunha de separação apresentada; não prova sozinho que o algoritmo que encontrou o eixo percorreu todos os eixos necessários. A completude SAT depende do teorema do eixo separador para politopos convexos e da enumeração correta das normais de faces e produtos vetoriais de arestas. A regra baricêntrica da AH.703 permanece como verificação independente adicional. A etapa não certifica por si só a 3-bola global nem a isotopia ambiente R1.

## CI

CI Verify oriented tangle transcription, execução 51075239586, job 157705841987: Ran 189 tests in 26.119s, OK, conclusão success.
