# Etapa 583-AP — escalabilidade do índice corrigido por prefixos

**Data:** 15/12/2026  
**CI:** [execução 49670092178](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49670092178), sucesso.  
**Artefato:** `borromean-stage583ap-correct-index-scaling`, ID `16941127344`.

O índice corrigido de prefixos foi medido em processos isolados, com liberação das arenas do construtor de (D_2) antes da leitura de RSS.

| Palavras | Chaves de prefixo | Postings | RSS incremental do índice |
|---:|---:|---:|---:|
| 5.000 | 54.692 | 150.624 | 13.696 KiB |
| 10.000 | 109.447 | 297.566 | 26.628 KiB |
| 25.000 | 273.636 | 741.392 | 68.536 KiB |
| 50.000 | 547.278 | 1.497.642 | 149.892 KiB |

O índice cresceu quase linearmente nos prefixos lexicográficos testados. O pico total de RSS por processo ficou em aproximadamente 259 MiB, incluindo o pico anterior da construção de (D_2). A medição não cobre o índice completo; a etapa AQ mede isso diretamente.

**Limite:** a amostra é prefixo lexicográfico e não prova custo idêntico para uma amostra aleatória nem decide (C^6).
