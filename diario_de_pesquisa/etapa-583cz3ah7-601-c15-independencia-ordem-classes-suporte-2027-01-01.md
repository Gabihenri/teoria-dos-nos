# AH.7.601-C15 — independência da ordem de enumeração das classes de suporte

**Data:** 01/01/2027

## Objetivo

Auditar se a partição finita de segmentos em classes de suportes transladados depende da ordem em que os segmentos são enumerados.

## Método

A relação binária de AH.595 é aplicada diretamente a todos os pares. A partição é construída por união de pares equivalentes. Compara-se a partição resultante em quatro ordens determinísticas: ordem original, ordem inversa, intercalação de índices pares e ímpares e ordenação lexicográfica por uma chave canônica dos extremos e da direção.

Além disso, verifica-se para cada par de registros que a relação binária coincide com a pertença à mesma classe da partição canônica.

## Critério

As partições são comparadas como conjuntos de conjuntos de chaves geométricas estáveis, independentes dos índices temporários da enumeração.

## Limites

A auditoria testa independência da ordem para a relação finita implementada e para quatro permutações determinísticas. Não demonstra completude da enumeração no toro nem que a relação represente todas as identificações geométricas necessárias para arestas maximais.

## Contexto operacional

AH.594 teve seu caminho de importação corrigido em AH.600. A aprovação desta etapa depende de CI; a cadeia anterior ainda requer reexecuções independentes para homologação.

## Próximo passo

AH.602: auditar invariância da partição sob translações inteiras e escolha de representantes, sem depender apenas da ordem dos registros.
