# AH.7.658-C15 — auditoria de deduplicação geométrica dos hiperplanos

**Data:** 01/01/2027  
**Estado:** Demonstrado computacionalmente no arranjo afim finito recortado.  
**CI:** `53083609535` — concluída com sucesso; job `164378812815`.

## Objetivo

Recalcular os vértices de posto quatro após identificar equações proporcionais que representam um mesmo hiperplano geométrico. A deduplicação é feita antes da reconstrução das incidências.

## Resultados certificados

| Medida | Scaffold transportado | Scaffold padrão |
|---|---:|---:|
| Registros brutos de equações | 64 | 38 |
| Hiperplanos geométricos distintos | 56 | 36 |
| Vértices de posto quatro antes da deduplicação | 126 | 155 |
| Vértices após deduplicação | 126 | 155 |
| Vértices perdidos | 0 | 0 |

Histogramas das multiplicidades de incidência após deduplicação:

- Transportado: `{4: 56, 5: 63, 6: 7}`.
- Padrão: `{4: 70, 5: 47, 6: 22, 7: 9, 8: 5, 9: 2}`.

A interseção dos conjuntos de vértices permanece com 67 elementos: 59 exclusivos do arranjo transportado e 88 exclusivos do padrão.

## Interpretação e correções de escopo

A deduplicação não altera os conjuntos de vértices de posto quatro neste domínio finito, mas altera a contagem correta de hiperplanos e as multiplicidades de incidência. Portanto:

1. AH.640 conserva as contagens dos conjuntos de vértices (126, 155 e 67 comuns), mas suas referências a multiplicidades devem ser lidas à luz desta auditoria.
2. AH.641–AH.649, que comparam multiplicidades ou diferenças de multiplicidade calculadas a partir dos registros brutos, não devem ser usadas como resultados geométricos finais. Permanecem como resultados sobre a representação por registros, até recálculo específico.
3. AH.653–AH.655 descrevem fingerprints e vizinhanças de registros de equações. Essas etapas não classificam automaticamente hiperplanos geométricos distintos; a duplicação de representações precisa ser considerada em qualquer inferência sobre automorfismos.
4. AH.656 e AH.657 já incorporam a distinção entre registros e hiperplanos geométricos, dentro dos respectivos escopos.

**Limite:** a CI verifica uma reconstrução combinatória exata de arranjos afins finitos recortados. Não demonstra equivalência nem não-equivalência topológica global, nem classifica o grupo completo de automorfismos do objeto topológico.

## Reprodutibilidade

Verificador: `verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py`.  
Workflow: `.github/workflows/ah7658-c15-geometric-hyperplane-dedup-audit.yml`.  
Commit testado: `f8dc517b73f99c04158cf71bba678bb56224cee3`.
