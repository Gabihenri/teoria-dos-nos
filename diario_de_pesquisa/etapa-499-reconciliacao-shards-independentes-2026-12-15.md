# Etapa 499 — recuperação e reconciliação dos shards 0 e 1 — 15/12/2026

## Objetivo
Recuperar os artefatos brutos independentes das etapas 487 e 488, preservar o certificado do shard 1 e reconciliar a contabilidade de cortes do shard 0.

## Evidência recuperada
- Stage 487: artefato Actions 16902335304, workflow 49582020030. SHA-256 do ZIP: 057a4f556f8fe1381289dc75ffbd0e4c3909ba8a2259a757211813c4ee319b99. SHA-256 do JSON extraído: e66834387ee980a2a1dfd63c11a537ce39807ee57e13b75bc98b7656fb58a44b.
- Stage 488: artefato Actions 16901622300, workflow 49583713227. SHA-256 do ZIP: 019d4f69d79c28ec382fb9e57529a8592735c9b78d89565a15c170d8c1d3aef8. SHA-256 do JSON extraído: df43282879cc2cd8c58998c30219e015bd34f1632e11280171cb9d321bda83c5.

## Reconciliação correta da Stage 487
A auditoria do certificado e do script de origem mostra que os campos legados de nível superior formam uma decomposição válida:
- 116.684 comparações dos cortes dos endpoints candidatos;
- 180 comparações dos oito perfis-base das raízes;
- soma: 116.864.

O certificado independente registra em `counts.candidate_cut_comparisons` o total combinado de 116.864. O script independente incrementa esse contador tanto ao perfilar as raízes quanto ao perfilar os endpoints. Assim, os campos 116.684 e 180 não eram metadados errados; representam contribuições disjuntas. A interpretação anterior registrada nesta etapa foi incorreta e é corrigida aqui. Os campos são restaurados com semântica explícita e verificação aritmética.

## Stage 488 recuperada
O artefato independente do shard 1 contém:
- 1.555 palavras brutas de comprimento até 4;
- 469 elementos de trança distintos;
- 8 raízes;
- 3.852 endpoints acumulados e 6.722 arestas dirigidas;
- 3.860 classes cíclicas e 119.752 rotações/comparações;
- 119.752 correspondências exatas do polinômio de fecho;
- perfil local observado [66, 7, 5, 14];
- zero melhorias estritas nas oito raízes.

Uso de recursos: aproximadamente 123,64 s de tempo decorrido e pico de memória residente de 72.796 kB; saída com código 0.

## Scripts e verificação
Os scripts independentes 487 e 488 foram preservados na main. O verificador Stage499 compara os certificados com as saídas de reexecução, além de exigir a igualdade 116.684 + 180 = 116.864 para a contabilidade Stage487.

## Limites
Cobertura independente: 2/64 shards. Ambos os experimentos permanecem limitados a quatro fios, profundidade BFS 2 e teto de palavra intermediária 8. Não resolvem conjugação geral, movimentos de Markov nem otimalidade global.

Nenhuma alegação de originalidade, prioridade ou novidade. Bibliografia preliminar. Estudo em andamento.

## Correção de compatibilidade do verificador — 15/12/2026
A primeira reexecução integral da Stage499 terminou com falha somente na comparação estrutural do dicionário de contagens da Stage487. A saída independente reproduz todos os contadores operacionais, mas não emite o campo derivado legado endpoints_with_strict_improvement, que permanece no certificado histórico com valor zero. O verificador agora remove apenas esse alias redundante antes da comparação e exige explicitamente que, quando presente, ele seja zero. Nenhuma contagem operacional foi relaxada: todos os demais campos, hashes, perfis por raiz e resultados continuam comparados exatamente. A reexecução confirmou que os cálculos 487 e 488 completam e que a divergência era de esquema do certificado, não dos resultados.

## Homologação final da reconciliação — 15/12/2026
A execução GitHub Actions 49598707096 terminou com conclusão success. O log confirma a reexecução independente da Stage488 e a mensagem: "Stage 499 PASS: Stage 487/488 certificates match independent source reruns; Stage 487 cut accounting reconciled." Assim, os shards 0 e 1 estão reconciliados. O workflow não publicou artefato nesta execução; a evidência preservada é o log de CI e os certificados de origem já versionados. Isso não homologa os shards 2–5, que pertencem à Etapa 501.
