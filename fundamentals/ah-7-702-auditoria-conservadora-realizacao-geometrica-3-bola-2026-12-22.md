# AH.7.702 — auditoria conservadora da realização geométrica da 3-bola

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Consolidar, sem confundir obrigações distintas, os certificados geométricos desenvolvidos para o complexo join: compatibilidade dos pontos marcados, não degenerescência volumétrica, interseções entre pares de tetraedros, orientação global e embedding da fronteira.

## Implementação

Criados:
- `scripts/audit_join_ball_geometric_realization.py`
- `scripts/tests/test_join_ball_geometric_realization.py`

A função `audit_join_ball_geometric_realization` agrega:
1. AH.675/681 — compatibilidade dos anchors geométricos;
2. auditoria de determinantes dos 15 tetraedros;
3. inventário dos 105 pares no complexo fonte e 105 no alvo;
4. orientação global e incidência de faces;
5. auditoria geométrica exata dos seis triângulos de fronteira.

O resultado expõe cada obrigação em campo separado. O indicador `certified_embedded_3ball` só pode ser verdadeiro se todas as verificações forem aprovadas.

## Resultado interpretativo

A auditoria não transforma pendências em sucesso. O fixture de integração conhecido contém pares ainda não certificados no inventário; portanto, mesmo com anchors e volumes não degenerados, o agregado deve recusar a afirmação de 3-bola geometricamente embutida. Essa recusa é deliberada e impede uma conclusão excessiva.

## Limites matemáticos

A aprovação de todos os testes de software verifica o comportamento do auditor, não demonstra que uma instância específica é uma 3-bola. Para uma instância concreta, é necessário que todos os pares de tetraedros satisfaçam a condição exata de interseção e que as hipóteses de triangulação PL sejam verificadas. A etapa também não constrói isotopia ambiente R1 e não homologa G2.

## CI

CI **Verify oriented tangle transcription**, execução `51073703216`, job `157700569956`: `Ran 178 tests in 19.067s`, `OK`, conclusão `success`.
