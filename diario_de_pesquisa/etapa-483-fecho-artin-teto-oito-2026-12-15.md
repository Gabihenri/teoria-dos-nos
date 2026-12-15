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
