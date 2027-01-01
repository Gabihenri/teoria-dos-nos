# AH.7.676-C15 — auditoria independente por determinantes de Cramer

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito.  
**Verificador:** `verificadores/ah7676_c15_independent_cramer_adjacency_audit.py`  
**Workflow/CI:** [53094927376](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53094927376) — sucesso.  
**Commit auditado:** `bbe87b4fb11d0f3928be37a1215b986eedf21a95`.

## Objetivo

Recalcular de forma independente os grafos simples de adjacência da AH.675, substituindo o solucionador linear anterior por determinantes racionais exatos via regra de Cramer. Para cada par de hiperplanos, os testemunhos de interseção no cubo são obtidos pela adição de duas equações de faces e resolução exata dos sistemas quadrados.

## Resultados reproduzidos

| Família | Vértices | Arestas | Histograma de graus | Multiplicidades dos testemunhos |
|---|---:|---:|---|---|
| Transportada | 48 | 30 | `{0:38, 3:1, 4:1, 5:3, 7:2, 8:3}` | `{4:24, 6:6}` |
| Padrão | 31 | 156 | `{0:8, 3:1, 6:1, 9:1, 10:1, 11:1, 13:4, 14:4, 15:3, 16:4, 17:1, 19:1, 20:1}` | `{3:40, 4:46, 5:28, 6:19, 7:10, 8:9, 9:3, 10:1}` |

Os números de vértices, arestas e histogramas de graus coincidem com a AH.675. O verificador independente também repete a auditoria de deduplicação geométrica e de vértices de posto quatro da AH.658, sem perda de vértices após a deduplicação: 126 transportados e 155 padrão, com 67 comuns.

## Correção durante a auditoria

A primeira execução falhou porque o novo solucionador interpretou o lado direito dos registros de hiperplanos sem considerar a convenção de duplicação. A conversão foi corrigida para dividir o termo independente por dois antes da aplicação da regra de Cramer. A execução corrigida passou integralmente. A falha inicial foi do verificador novo, não uma mudança nos dados geométricos da AH.675.

## Limites

O certificado cobre testemunhos racionais finitos de interseção por pares no domínio recortado e os invariantes dos grafos resultantes. Não demonstra equivalência nem não-equivalência topológica global, não classifica embeddings e não determina a classe de torção de Whitehead pertinente a C15, que permanece em aberto.

