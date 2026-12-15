# Etapa 481 — auditoria independente dos oito shards

Data: 2026-12-15

## Resultado operacional

A execução original do GitHub Actions, run `49562390704`, encerrou com `success`. Os oito jobs (quatro shards para dois fios e quatro para três fios) concluíram e publicaram certificados.

## Cobertura e hashes

A enumeração independente por ação fiel de Artin recompôs:
- Dois fios: 31 palavras brutas, 9 elementos de trança; partição [3, 2, 2, 2].
- Três fios: 341 palavras brutas, 115 elementos de trança; partição [29, 29, 29, 28].

Os oito hashes SHA-256 dos representantes shortlex, em ordem de shard, coincidiram com os certificados publicados. Assim, a partição determinística cobriu cada representante exatamente uma vez.

## Métricas agregadas dos certificados

| Fios | Representantes | Palavras não triviais somadas por raiz | Caminhos | Cortes candidatos | Avaliações de perfil | Melhorias |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 9 | 192 | 290 | 8.588 | 8.920 | 0 |
| 3 | 115 | 21.356 | 35.582 | 830.240 | 833.784 | 0 |

Os totais de palavras não triviais são somas por raiz; não representam deduplicação global entre raízes.

Todos os certificados declaram igualdade exata da ação de Artin nos extremos e preservação exata do colchete do fecho. Não foi encontrada melhoria em nenhuma raiz dentro do fecho local de profundidade dois.

## Conclusão e limites

A etapa 481 está homologada para o domínio finito explicitado: representantes shortlex dos elementos de trança com comprimento de palavra até quatro, em dois e três fios, sob até duas aplicações sucessivas das famílias de reescrita da etapa 480.

Isto não prova otimalidade global. Permanecem fora do experimento: fecho completo de equivalência, relações de Yang–Baxter de sinais mistos, conjugação geral de tranças e movimentos de Markov.

Certificado agregado: `certificados/borromean_stage481_independent_shard_audit.json`.
Execução: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49562390704
