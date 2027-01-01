# AH.7.557-C15 — recomputação dos estabilizadores com a base saturada de M3

**Data:** 31/12/2026

## Objetivo

Recalcular os padrões e frequências dos estabilizadores usando a base integral corrigida de \(\ker_{\mathbb Z}(I+H_{M3})\) estabelecida em AH.556.

## Procedimento

O novo verificador importa a base corrigida diretamente de `ah7544_c15_stabilizer_subgroups.py`, enumera todas as tuplas binárias \((c,b,q)\) que satisfazem a auditoria completa de relações de AH.531 e recalcula o subgrupo de resíduos em \(\mathbb F_2^2\). Para cada tupla, verifica fechamento sob soma e presença do elemento neutro.

São conferidos também os totais de tuplas admissíveis: M1=128, M2=64 e M3=64. As frequências por tamanho são produzidas pelo programa e não são copiadas das tabelas anteriores, que dependiam da base não saturada de M3.

## Verificador

`verificadores/ah7557_c15_recompute_stabilizers_saturated_kernel.py`.

A CI correspondente precisa concluir com sucesso antes da homologação. Os valores novos de M3 deverão substituir as frequências antigas em qualquer síntese posterior. Não se presume que os padrões antigos permaneçam válidos.

## Consequências

A correção de AH.556 mostra que a contagem anterior de classes de resíduos para M3 estava baseada num sub-reticulado de índice 3. Esta etapa recalcula a imagem finita relevante com a base integral completa. A classificação permanece restrita ao ansatz de classe dois e não é uma classificação de todas as extensões centrais ou de \(H^2\).

## Próximo passo

Comparar os padrões recalculados com o transporte induzido por \(P\), verificar a covariância dos estabilizadores e corrigir os registros de AH.547–549 e AH.548 caso as frequências publicadas sejam afetadas.
