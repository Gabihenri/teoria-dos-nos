# AH.7.673 — auditoria de planaridade global após substituição de patch

**Data:** 21/12/2026  
**Branch:** main

## Objetivo

Testar a planaridade do sistema de rotações do tangle completo depois de uma substituição de patch ribbon-disco. A planaridade dos patches localmente não deve ser tomada como certificado da planaridade do diagrama global.

## Implementação

Criado:
- `scripts/audit_global_disk_planarity_after_patch.py`
- `scripts/tests/test_audit_global_disk_planarity_after_patch.py`

Atualizado:
- `.github/workflows/verify-oriented-tangle-transcription.yml`

API:
`audit_global_disk_planarity_after_patch(tangle, selected_crossing_ids, replacement_crossings, replacement_internal_arcs, attachment_anchor)`

Fluxo:
1. executa a auditoria AH.672 das fronteiras ribbon e incidências externas;
2. constrói a substituição combinatória por `replace_crossing_patch`;
3. aplica `validate_disk_planarity` ao tangle resultante completo;
4. devolve o tangle candidato, mapa de attachments, erros combinatórios e erros de planaridade separados.

A verificação global inclui componentes desconexas: o verificador de planaridade calcula o gênero de cada componente do sistema de rotações, inclusive componentes fechadas sem portos.

## Testes adversariais

Três testes foram acrescentados:
- substituição planar sobre tangle planar: deve ser aceita;
- substituição local válida na presença de componente exterior ribbon de gênero 2 (K5): deve ser rejeitada globalmente;
- âncora inválida: deve ser rejeitada antes da análise global.

O segundo teste é o ponto central: a compatibilidade local da colagem não neutraliza uma obstrução de gênero presente no restante do diagrama.

## Escopo lógico

Se o auditor aceita, isso certifica que o sistema de rotações fornecido para o tangle completo, após o splice, admite realização no disco com a ordem marcada dos quatro portos, sob as hipóteses do verificador AH.658–AH.659. Não certifica que a transcrição veio fielmente de uma figura, nem que os arcos geométricos específicos escolhidos pelo usuário não se cruzem de outra maneira. Também não constrói isotopia ambiente, não prova equivalência por Reidemeister e não homologa G2.

**Classificação:** verificação computacional de planaridade global do sistema de rotações pós-substituição; prova geométrica de isotopia permanece em aberto.

## CI

CI **Verify oriented tangle transcription #85**, execução `50918841426`, job `157182140277`: `Ran 106 tests in 0.046s`, `OK`. A primeira execução revelou que a fixture K5 nomeia o crossing externo `base`, e não `c1`; corrigimos a seleção e a reexecução passou.
