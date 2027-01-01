# AH.7.559-C15 — auditoria integrada da cadeia de transporte M2–M3

**Data:** 31/12/2026

## Motivação

A execução histórica de AH.554 (run `53060638796`, SHA `223b3f2`) falhou ao importar a versão anterior do transporte de AH.553. A revisão do histórico mostra que o verificador AH.553 foi corrigido posteriormente em `a58303d025634642fae2f098dcee05c4b44eb1e5`; portanto, a falha antiga não testa o código corrigido atualmente em `main`. Ainda assim, não se pode considerar AH.554 validada sem uma nova execução sobre a versão atual.

## Procedimento

O verificador integrado `verificadores/ah7559_c15_integrated_transport_regression.py` executa, em sequência, as verificações atuais de AH.553, AH.554, AH.555, AH.556, AH.557 e AH.558. O script usa o verificador AH.542 para a correção da base integral, sem duplicar sua implementação.

A cadeia testa: transporte dos parâmetros de apresentação; naturalidade da mudança de seção; covariância das mudanças de levantamento central; saturação da base integral; recomputação dos estabilizadores; e transporte coordenado dos estabilizadores.

## Critério de homologação

AH.559 só será homologada se a CI integrada terminar com sucesso. A falha histórica de AH.554 permanece registrada e não é apagada; uma nova execução bem-sucedida demonstrará que o código corrigido passou, não que a execução antiga tenha sido bem-sucedida.

## Limites

Mesmo com a cadeia integrada aprovada, os resultados dizem respeito ao ansatz finito de apresentação de classe dois e às identidades explicitamente verificadas. Não equivalem a uma classificação de todas as extensões centrais, não identificam automaticamente os parâmetros com \(H^2\) e não determinam a classe de Whitehead em C15.
