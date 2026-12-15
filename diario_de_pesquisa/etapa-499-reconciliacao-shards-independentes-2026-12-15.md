# Etapa 499 — reconciliação das auditorias independentes dos shards 0 e 1 — 15/12/2026

## Objetivo
Recuperar os artefatos brutos das auditorias independentes Stage 487 e Stage 488, corrigir a inconsistência documental e versionar o certificado independente do shard 1.

## Evidência recuperada
- Stage 487: artefato Actions 16902335304, workflow 49582020030. SHA-256 do ZIP: 057a4f556f8fe1381289dc75ffbd0e4c3909ba8a2259a757211813c4ee319b99. SHA-256 do JSON extraído: e66834387ee980a2a1dfd63c11a537ce39807ee57e13b75bc98b7656fb58a44b.
- Stage 488: artefato Actions 16901622300, workflow 49583713227. SHA-256 do ZIP: 019d4f69d79c28ec382fb9e57529a8592735c9b78d89565a15c170d8c1d3aef8. SHA-256 do JSON extraído: df43282879cc2cd8c58998c30219e015bd34f1632e11280171cb9d321bda83c5.

## Correção Stage 487
O JSON bruto independente da Stage 487 contém somente counts.candidate_cut_comparisons = 116864, igual a counts.distinct_cyclic_rotations_profiled = 116864. O script independente também exige que o número de comparações seja igual ao número de rotações perfiladas.

O certificado versionado anterior continha dois campos redundantes no nível superior: candidate_cut_comparisons = 116684 e baseline_root_cut_comparisons = 180. Esses campos não existem no artefato independente e conflitam com o total contado pelo próprio verificador. Foram removidos do certificado reconciliado. A explicação está registrada em reconciliation; os dados antigos não são reinterpretados como decomposição válida.

## Stage 488 recuperada
O artefato independente recuperado contém o certificado integral do shard 1:
- 1.555 palavras brutas de comprimento até 4;
- 469 elementos de trança distintos;
- 8 raízes do shard;
- 3.852 endpoints acumulados e 6.722 arestas dirigidas;
- 3.860 classes cíclicas e 119.752 rotações/comparações;
- 119.752 correspondências exatas do polinômio de fecho;
- perfil local observado [66, 7, 5, 14];
- zero melhorias estritas nas oito raízes.

O artefato também inclui uso de recursos: 123,64 s de tempo decorrido e pico de memória residente de 72.796 kB. A execução terminou com código 0.

## Reexecução independente
Os scripts autônomos das etapas 487 e 488 foram preservados em scripts/ na main, com saídas temporárias separadas para não sobrescrever os certificados versionados. O workflow Stage 499 os reexecuta e compara os campos matematicamente relevantes com os dois certificados recuperados.

Arquivos adicionados:
- certificados/borromean_stage487_auditoria_independente_integral_stage486_shard0.json
- certificados/borromean_stage488_auditoria_independente_integral_stage486_shard1.json
- certificados/borromean_stage488_independent_resource_usage.txt
- scripts/borromean_stage487_independent_stage486_shard0_audit.py
- scripts/borromean_stage488_independent_stage486_shard1_audit.py
- scripts/borromean_stage499_reconcile_independent_shards.py

## Conclusão e limites
A inconsistência Stage 487 foi reconciliada a favor de 116.864, com base no artefato bruto e na reexecução independente. O certificado Stage 488 foi recuperado e versionado. A cobertura independente continua sendo **2 de 64 shards**; a correção documental não amplia a cobertura. Ambos os experimentos permanecem limitados a quatro fios, profundidade BFS 2 e teto de palavra intermediária 8. Não resolvem conjugação geral, movimentos de Markov nem otimalidade global.

Nenhuma alegação de originalidade, prioridade ou novidade. Bibliografia preliminar. Estudo em andamento.
