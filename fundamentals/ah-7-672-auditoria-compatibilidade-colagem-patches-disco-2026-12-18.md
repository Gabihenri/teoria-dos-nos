# AH.7.672 — auditoria de compatibilidade na colagem de patches disco

**Data:** 18/12/2026  
**Branch:** main

## Objetivo

Auditar a compatibilidade entre o patch ribbon original, o patch ribbon substituto e as incidências dirigidas dos arcos que permanecem no exterior.

## Implementação

Criado:
- `scripts/audit_disk_patch_gluing.py`
- `scripts/tests/test_audit_disk_patch_gluing.py`

Atualizados:
- `scripts/replace_disk_crossing_patch.py`
- `scripts/tests/test_replace_disk_crossing_patch.py`
- `.github/workflows/verify-oriented-tangle-transcription.yml`

API:
`audit_disk_patch_gluing(tangle, selected_crossing_ids, replacement_crossings, replacement_internal_arcs, attachment_anchor)`

O auditor:
1. calcula independentemente os ciclos ribbon dos patches antigo e novo;
2. exige que ambos sejam conectados, de gênero zero e tenham exatamente uma fronteira;
3. exige igualdade do número de attachments;
4. usa uma âncora para determinar a fase da correspondência cíclica;
5. exige que a bijeção cubra exatamente a fronteira substituta;
6. percorre os arcos externos e registra se cada attachment aparece como `source` ou `target`;
7. constrói a incidência dirigida correspondente após o mapeamento.

O certificado `DiskPatchGluingCertificate` registra os dois ciclos, a bijeção, as incidências externas antigas e mapeadas, e os indicadores de correspondência cíclica e preservação da incidência dirigida.

A API de substituição chama o auditor antes de executar o splice. O verificador geral continua responsável por validar o tangle resultante e confirmar a preservação dos arcos exteriores.

## Testes

Três testes novos verificam:
- correspondência cíclica e preservação dos slots source/target;
- rejeição de âncora fora da fronteira;
- rejeição de incompatibilidade no número de attachments.

A suíte combinada passou a incluir o novo módulo. A primeira execução #80 encontrou duas expectativas de mensagens antigas nos testes AH.671; os diagnósticos passaram a vir do auditor unificado. As expectativas foram atualizadas. A revisão corrigida foi aprovada na CI **Verify oriented tangle transcription #83**, execução `50209921379`, job `154851615508`: `Ran 95 tests in 0.022s`, `OK`.

## Interpretação matemática

A substituição por endpoint preserva literalmente a orientação de cada arco externo: se o endpoint antigo ocupava source, o endpoint novo ocupa source; analogamente para target. O certificado torna essa preservação explícita e auditável.

A correspondência cíclica é construída por rotação dos dois ciclos a partir de uma âncora, portanto preserva a ordem positiva dos ciclos ribbon usada no modelo. Isso é uma compatibilidade combinatória de fronteira, não uma demonstração de que os dois patches estão geometricamente embutidos no mesmo disco do plano.

O auditor não detecta, por si só, cruzamentos entre arcos exteriores e interiores em uma realização geométrica, não certifica a planaridade global do diagrama, não produz isotopia ambiente e não classifica a substituição como movimento R1/R2/R3.

**Classificação:** certificado combinatório de colagem ribbon-disco com incidências externas dirigidas preservadas; realização planar global e isotopia permanecem abertas. G2 não é homologada.
