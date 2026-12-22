# AH.7.698 — resumo estruturado da auditoria global dos pares join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Tornar explícita a saída global da auditoria par a par AH.694–AH.697, mantendo separados os totais por classe, os certificados e os pares inconclusivos.

## Saída estruturada

Adicionada a estrutura `PairInventorySummary` e a função `summarize_pair_inventory`, com:
- total de pares;
- contagens por face, aresta, vértice e disjuntos;
- contagens certificadas por classe;
- lista individual de pares não certificados, com motivo;
- lista de pares combinatoriamente disjuntos cuja interseção geométrica foi testemunhada por coordenadas baricêntricas.

A função `summarize_join_ball_pair_inventory` agrega os resultados fonte e alvo e preserva os indicadores de não degenerescência e certificação global.

## Cobertura

Cada complexo join tem 15 tetraedros, portanto:
[
\binom{15}{2}=105
]
pares não ordenados. A auditoria conjunta deve contabilizar 105 pares fonte e 105 pares alvo, totalizando 210.

O teste verifica que as quatro classes particionam todos os 105 pares em cada complexo e que certificados mais inconclusivos também recompõem exatamente o total.

## Limite interpretativo

Esta etapa fornece uma saída agregada e rastreável; não altera automaticamente a classificação geométrica dos pares. Um par só é certificado conforme o teste exato da etapa correspondente. A agregação não prova por si só que o complexo inteiro seja uma 3-bola geometricamente embutida. A isotopia ambiente R1 permanece aberta.

## CI

CI **Verify oriented tangle transcription**, execução `51071793924`, job `157693994856`: `Ran 170 tests in 9.168s`, `OK`, conclusão `success`.
