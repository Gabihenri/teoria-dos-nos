# Etapa 500 — planejamento determinístico de capacidade para os shards restantes — 15/12/2026

## Objetivo
Calcular a partição exata dos 469 representantes de tranças de quatro fios em 64 shards e estimar o custo da expansão, sem iniciar ainda as 62 execuções restantes.

## Base observada
- Shard 0: 8 raízes, 116.864 avaliações de perfil, 147,282 s (Stage487).
- Shard 1: 8 raízes, 119.752 avaliações de perfil, 123,538 s (Stage488); pico RSS reportado de 72.796 kB.
- São apenas duas observações, ambas de shards com oito raízes. Não há amostra medida de shard com sete raízes.

## Partição determinística
O script Stage500 reenumera as 1.555 palavras brutas de comprimento até 4, reduz por ação fiel de Artin e distribui os 469 representantes shortlex por índice módulo 64. A distribuição aritmética esperada é:
- 21 shards com oito raízes;
- 43 shards com sete raízes;
- 469 raízes cobertas uma única vez.

O script calcula e registra SHA-256 da lista ordenada de representantes de cada shard. Os hashes serão materializados pelo workflow e guardados no artefato de planejamento; não são presumidos neste diário.

## Estimativa operacional
A média simples dos dois tempos observados é aproximadamente 135,41 s por shard. Extrapolada linearmente para os 62 shards restantes, isso corresponde a cerca de 2,33 horas de CPU. Usar o pior tempo observado (147,282 s) resulta em aproximadamente 2,54 horas de CPU. Paralelismo ideal de oito jobs reduziria a estimativa aritmética para cerca de 0,29 h de tempo de parede, mas isso ignora filas, limites de concorrência, variação de custo e sobrecarga.

A memória máxima de 72.796 kB foi observada apenas no shard 1. Não é uma garantia de limite superior para os demais shards.

## Plano de execução proposto
1. Gerar e revisar os 64 hashes e cardinalidades.
2. Executar primeiro os shards 2–5 como lote piloto de quatro jobs, com paralelismo inicial 4 e timeout de 15 min por job.
3. Exigir verificação da ação de Artin, igualdade exata dos polinômios, integridade do hash e artefato por shard.
4. Medir tempo e memória do lote piloto.
5. Só então decidir o tamanho e o paralelismo dos lotes seguintes.

## Critérios de parada
Interromper expansão se algum shard apresentar hash/cardinalidade divergente, falha de igualdade exata do polinômio, melhoria não explicada, timeout ou consumo de memória substancialmente superior à amostra atual. Investigar o shard isoladamente antes de prosseguir.

## Limites
Esta etapa é planejamento e enumeração determinística, não execução dos shards 2–63. Os dois resultados existentes continuam sendo apenas 2/64. A busca continua limitada a quatro fios, profundidade BFS 2 e comprimento intermediário máximo 8; não resolve conjugação geral, movimentos de Markov nem otimalidade global.

Nenhuma alegação de originalidade, prioridade ou novidade. Bibliografia preliminar. Estudo em andamento.

## Execução e artefato do plano
O workflow [Stage 500 run 49597104745](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49597104745) concluiu com sucesso. Artefato Actions: `borromean-stage500-capacity-plan`, ID `16907886478`, SHA-256 do ZIP `1a3bc9bfe120747e7651579db2e002f378ef2d4d3ddda48bb9a5ae8473b41074`; SHA-256 do JSON extraído `7bd1ed6d20d37a8ae1cabe96b355c8bdca72038970d45ab9b7cf1254a82efa93`. O arquivo contém os 64 hashes SHA-256, cardinalidades e parâmetros do plano.

O primeiro e o segundo disparos falharam por dependência SymPy ausente e por tentar importar uma função de hash que não existia no módulo. O workflow foi corrigido para instalar SymPy e o planejador passou a implementar localmente o SHA-256 da lista de representantes. A terceira execução passou integralmente, inclusive upload do artefato.
