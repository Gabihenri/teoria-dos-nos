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
