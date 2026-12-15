# Etapa 498 — síntese e auditoria de escopo da trilha experimental 487–494 — 15/12/2026

## Objetivo
Consolidar os experimentos na branch stage486-four-strand-depth-two-pilot sem mesclar indiscriminadamente essa branch à main.

Branch auditada: stage486-four-strand-depth-two-pilot; HEAD 5cca827a034c9411b5e95ae67c4787e4c66a79de. A branch permanece separada.

## Etapas 487–488 — auditorias independentes
- Stage 487: reprodução independente do shard 0/64; workflow 49582020030 aprovado, artefato 16902335304.
- Stage 488: reprodução independente do shard 1/64; workflow 49583713227 aprovado, artefato 16901622300. Os pilotos do shard 1 também passaram (49583019066 e 49583096362).
- Cobertura independente efetiva: **2 de 64 shards**, não 64/64.

**Pendência Stage 487:** o certificado versionado contém counts.candidate_cut_comparisons = 116864, mas o campo duplicado no nível superior registra 116684; baseline_root_cut_comparisons = 180. A soma 116684 + 180 = 116864 e o total de rotações perfiladas também é 116864. A síntese preserva a divergência sem corrigir silenciosamente; requer reconciliação com artefato bruto e script original.

O certificado independente da Stage 488 está retido como artefato do Actions, mas não foi localizado como JSON versionado na árvore inspecionada. Por isso, números detalhados não foram promovidos.

## Etapas 489–490 — vizinhança local
- Stage 489: profundidade 2, teto de comprimento 18, 454 palavras, 7.992 cortes; todos com pico 14.
- Stage 490: profundidade 4, mesmo teto, 16.827 palavras, 301.612 cortes; todos com pico 14.

São buscas finitas em torno de uma palavra de 16 letras em quatro fios. Não provam limite inferior global, não incluem Markov e a Stage 490 não reotimiza suporte Laurent ou coeficientes.

## Stage 491 — Catalan em quatro fios
O autômato de fronteira tem C4 = 14 estados. Seis letras são necessárias e suficientes para alcançar todos; foram encontrados 16 padrões mínimos de índices e testadas 64 atribuições de sinais por padrão, totalizando 1.024 execuções exatas. É um resultado sobre o autômato especificado, não sobre número mínimo de cruzamentos de um enlace.

## Stage 492 — conjugação literal
Para a concatenação literal gamma beta gamma^-1, o corte após gamma reduz livremente a beta. Foram enumerados 937 conjugadores reduzidos até comprimento quatro. Isso não cobre grafias arbitrárias relacionadas por Artin ou movimentos de Markov.

## Stage 493 — Catalan em cinco fios
O autômato tem C5 = 42 estados. A primeira profundidade que alcança todos é 10; 768 padrões mínimos foram encontrados. Na sondagem de uma estabilização positiva específica, cinco dos 17 cortes atingem 42 estados. A minimalidade refere-se à alcançabilidade de estados, não à não anulação universal dos coeficientes Laurent.

## Stage 494 — estabilizações de Markov
A palavra-base de quatro fios tem pico 14 em todos os 16 cortes. As estabilizações beta sigma_4 e beta sigma_4^-1 reproduzem os fatores esperados -A^3 e -A^(-3) em todos os 17 cortes de cada uma. Cinco cortes em cada estabilização atingem 42 estados.

A largura observada muda de 14 para 42 sob estabilização, embora o fecho represente o mesmo enlace. Logo, essa largura de DP depende da apresentação/algoritmo e **não é invariante topológico**.

## Separação topológica
A palavra-base de quatro fios das etapas 489–494 é distinta da candidata Borromeana. A Stage 495 constatou que seu fecho tem duas componentes e não é Borromeu. A Stage 497 identificou separadamente o fecho de três fios (sigma_1 sigma_2^-1)^3 como Borromeu.

## Verificador e certificado
- scripts/borromean_stage498_experimental_trail_synthesis.py
- certificados/borromean_stage498_sintese_trilha_experimental.json

O verificador checa as identidades aritméticas do resumo e mantém explícita a divergência Stage 487. Não reexecuta as buscas extensas nem substitui os artefatos originais.

## Decisão
Trilha 487–494 consolidada documentalmente, com pendências explícitas. Não mesclar a branch experimental à main. Pendências: reconciliar os campos Stage 487; preservar e inspecionar o artefato Stage 488; não extrapolar 2/64 para 64/64.

Nenhuma alegação de originalidade ou prioridade. Bibliografia preliminar. Estudo em andamento.
