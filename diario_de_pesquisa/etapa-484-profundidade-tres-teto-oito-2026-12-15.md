# Etapa 484 — profundidade três com teto de comprimento oito

Data: 2026-12-15  
Base: etapa 483 homologada, com 20/20 shards e auditoria independente dos hashes.

## Pergunta

A ausência de melhoria estrita observada na etapa 483 persiste ao aumentar a profundidade da busca em largura de dois para três, mantendo constante o teto intermediário de comprimento oito e o mesmo conjunto de raízes shortlex de comprimento até quatro?

## Protocolo

- Mesmas raízes shortlex e mesma deduplicação pela ação fiel de Artin da etapa 483.
- Mesmas relações da apresentação padrão de Artin e inserções/cancelamentos livres.
- Profundidade BFS aumentada para três.
- Teto de comprimento intermediário mantido em oito.
- Dois fios: quatro shards; três fios: dezesseis shards.
- Cada aresta será verificada pela ação fiel de Artin; os extremos serão comparados à raiz.
- Preservação exata do bracket de fecho e avaliação de todos os cortes cíclicos.

## Risco computacional

A etapa 483 acumulou 19.720 extremos de segunda camada somados por raiz no caso de três fios. A terceira camada pode crescer rapidamente. O workflow usa shards independentes, timeout de 120 minutos por job e não cancela execuções em andamento. Os resultados serão agregados apenas após a inspeção de todos os certificados.

## Limites

Mesmo que todos os shards passem, o resultado será limitado à profundidade três, teto oito, raízes de comprimento até quatro e dois/três fios. Não será uma prova de otimalidade global, nem incluirá solução geral do problema de conjugação ou movimentos de Markov.

## Estado inicial

Branch experimental: stage484-artin-depth-three-length-eight. A branch main não será modificada.



## Auditoria parcial — quatro shards de dois fios

Os quatro shards de dois fios concluíram com sucesso. Os quatro certificados foram baixados, inspecionados e passaram em todos os controles internos. A enumeração independente reproduziu as cardinalidades e os quatro hashes SHA-256 das partições de raízes.

Totais parciais (que neste caso cobrem integralmente as nove raízes de dois fios):

- 9 raízes;
- 394 extremos não triviais somados por raiz;
- 996 transições dirigidas;
- 1.680 inserções livres podadas pelo teto oito;
- 18.064 cortes cíclicos perfilados;
- 18.392 avaliações DP exatas;
- 0 raízes com melhoria estrita.

Distribuição de extremos novos por camada BFS, somada por raiz: camada 1 = 38; camada 2 = 154; camada 3 = 202. A comparação com a etapa 483 mostra que a terceira camada acrescentou 202 extremos neste conjunto, e que a expansão passou a podar inserções livres por causa do teto oito. Não houve melhoria estrita.

Os 16 shards de três fios ainda estão em execução. Portanto, não há conclusão agregada da etapa 484.
