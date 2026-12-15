# Etapa 483 — fecho da apresentação de Artin com teto de comprimento oito

Data: 2026-12-15  
Base: resultados auditados da etapa 482.

## Pergunta

A ausência de melhoria observada com profundidade dois e comprimento intermediário máximo seis persiste quando permitimos que duas inserções livres sucessivas atinjam palavras de comprimento oito?

A etapa 482 registrou 39.824 inserções livres podadas pelo teto seis no caso de três fios. Isso justifica isolar o efeito do teto de comprimento antes de aumentar a profundidade.

## Protocolo

- Mesmo conjunto de raízes shortlex: elementos representados por palavras de comprimento até quatro.
- Mesmas relações completas da apresentação de Artin e cancelamentos livres.
- Busca em largura até profundidade dois.
- Teto de comprimento intermediário aumentado de seis para oito.
- Dois fios: quatro shards; três fios: dezesseis shards.
- Verificação exata de cada aresta pela ação fiel de Artin.
- Comparação de todos os cortes cíclicos e preservação exata do colchete do fecho.

## Critério de interpretação

A comparação com a etapa 482 isola o impacto de ampliar o teto de comprimento, mantendo a profundidade e as raízes constantes. Mesmo com todos os shards aprovados, o resultado será apenas sobre o novo domínio finito e não implicará fecho completo nem otimalidade global.

## Estado

Script e workflow publicados na branch experimental `stage483-artin-length-eight-closure`. Execução automática iniciada pelo push do workflow. Nenhum resultado foi homologado ainda; `main` permanece intocada.


## Parcial de execução — dois fios

Os quatro shards de dois fios concluíram com sucesso. A enumeração independente dos representantes reproduziu as quatro cardinalidades e os quatro hashes da partição já auditada para o mesmo conjunto de raízes.

Totais parciais para dois fios:

- 9 raízes;
- 192 extremos não triviais somados por raiz;
- 328 transições dirigidas;
- 0 inserções livres podadas pelo teto oito;
- 8.588 cortes cíclicos perfilados;
- 8.916 avaliações DP exatas;
- 0 raízes com melhoria estrita.

O número de extremos é uma soma por raiz, não uma união global deduplicada. A comparação com a etapa 482 mostra mais extremos e transições com o teto ampliado, embora o número de cortes candidatos seja o mesmo neste subconjunto. O resultado de três fios ainda está em execução; nenhuma conclusão agregada da etapa foi emitida.


## Auditoria parcial ampliada — quatro shards de três fios

Na atualização seguinte, os shards 4, 8, 10 e 15 de três fios também concluíram com sucesso. Seus certificados foram baixados e inspecionados. Os cinco controles booleanos de cada certificado estão verdadeiros: contabilização das palavras, verificação das arestas pela ação fiel de Artin, igualdade dos extremos à raiz, preservação exata do bracket de fecho e teste da largura selecionada.

A enumeração independente local reproduziu os hashes de todos os quatro shards de três fios concluídos, além dos quatro hashes de dois fios. Para três fios, esses quatro shards cobrem 28 das 115 raízes; portanto, esta auditoria continua parcial.

Totais parciais dos quatro shards de três fios:

- 28 representantes/raízes;
- 5.256 extremos não triviais somados por raiz;
- 9.163 transições dirigidas;
- 0 inserções livres podadas pelo teto oito;
- 204.458 cortes cíclicos perfilados;
- 205.322 avaliações DP exatas;
- 0 raízes com melhoria estrita.

Os totais não devem ser interpretados como valores globais dos 115 representantes. A busca continua com 12 shards de três fios pendentes. Os resultados parciais de dois fios permanecem inalterados.



## Homologação integral — todos os 20 shards

A execução do workflow terminou com sucesso: 20/20 jobs, sem falhas. Foram baixados e inspecionados os 20 artefatos (quatro shards de dois fios e dezesseis de três fios). Todos os certificados passaram em seus controles internos.

Também foi refeita, de modo independente, a enumeração das palavras até comprimento quatro e a deduplicação pela ação fiel de Artin. Os totais reproduzidos foram 31 palavras brutas e 9 elementos para dois fios; 341 palavras brutas e 115 elementos para três fios. A partição round-robin dos representantes gerou exatamente as cardinalidades esperadas e os 20 hashes SHA-256 dos shards coincidiram com os certificados do workflow.

### Totais finais auditados

| Indicador | Dois fios | Três fios |
|---|---:|---:|
| Raízes/representantes | 9 | 115 |
| Extremos não triviais somados por raiz | 192 | 21.356 |
| Transições dirigidas geradas | 328 | 37.212 |
| Inserções livres podadas pelo teto | 0 | 0 |
| Cortes cíclicos candidatos perfilados | 8.588 | 830.240 |
| Avaliações DP exatas | 8.916 | 833.780 |
| Raízes com melhoria estrita | 0 | 0 |

O total de extremos é somado por raiz; não é a cardinalidade de uma união global de extremos. O teto oito eliminou a poda de inserções livres que ocorria na etapa 482 com teto seis. Apesar do aumento substancial do bairro explorado, não apareceu melhoria estrita do objetivo em nenhuma das 124 raízes.

O certificado agregado, com os 20 hashes e a auditoria independente, foi salvo em certificados/borromean_stage483_independent_shard_audit.json. Workflow: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49568934054.

### Conclusão e limites

A evidência agora sustenta a ausência de melhoria no fecho limitado por BFS de profundidade dois e comprimento intermediário máximo oito, para as raízes shortlex de comprimento até quatro, em dois e três fios. Não é uma prova de otimalidade global: a profundidade continua limitada, não se resolve o problema geral de conjugação, e movimentos de Markov não foram incluídos.

A etapa 483 está homologada. A branch main foi conferida antes e depois da auditoria e permaneceu em e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea; nenhuma alteração foi feita nela.
