# AH.7.659-C15 — multiplicidades de incidência após deduplicação geométrica

**Data:** 01/01/2027  
**Estado:** Verificado computacionalmente no arranjo afim finito recortado.  
**CI:** `53083993580` — concluída com sucesso; job `164380036696`.

## Objetivo

Recalcular as multiplicidades nos 67 vértices comuns dos arranjos transportado e padrão, contando cada hiperplano geométrico distinto uma única vez. O verificador importa a reconstrução e a deduplicação exatas de AH.658.

## Resultados

Histogramas de multiplicidade nos 67 vértices comuns:

- Transportado: `{4: 24, 5: 36, 6: 7}`.
- Padrão: `{4: 13, 5: 22, 6: 16, 7: 9, 8: 5, 9: 2}`.

Definindo `Δ(v) = m_transportado(v) - m_padrão(v)`, o histograma assinado é:

`{-3: 5, -2: 13, -1: 23, 0: 23, 1: 3}`.

Assim, entre os 67 vértices comuns:

- 3 têm multiplicidade maior no arranjo transportado;
- 23 têm multiplicidades iguais;
- 41 têm multiplicidade maior no arranjo padrão.

## Correção das interpretações anteriores

Este resultado substitui, para a interpretação geométrica, as comparações de multiplicidade calculadas sobre registros de equações em AH.641–AH.649. Em particular, não se deve reutilizar o balanço anterior de 57 diferenças positivas, 9 nulas e 1 negativa como comparação entre hiperplanos geométricos distintos.

As contagens de vértices de AH.640 permanecem válidas: 126 no transportado, 155 no padrão e 67 comuns. A deduplicação não removeu vértices, mas alterou as multiplicidades de incidência.

AH.653–AH.655 continuam sendo resultados sobre fingerprints/vizinhanças dos registros enumerados, não uma classificação do arranjo geométrico deduplicado nem do grupo completo de automorfismos.

## Limites

A CI verifica contagens exatas no conjunto finito de 67 vértices comuns dos dois arranjos afins recortados. Não prova equivalência ou não-equivalência topológica global e não determina o grupo completo de automorfismos.

## Reprodutibilidade

Verificador: `verificadores/ah7659_c15_deduplicated_incidence_multiplicities.py`.  
Base geométrica: `verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py`.  
Workflow: `.github/workflows/ah7659-c15-deduplicated-incidence-multiplicities.yml`.  
Commit testado: `0a6cb1b28349d89cb2a49ea2d1ab99f7c460ed3f`.
