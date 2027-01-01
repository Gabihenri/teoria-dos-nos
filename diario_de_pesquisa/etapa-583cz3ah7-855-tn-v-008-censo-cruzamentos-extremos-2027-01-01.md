# AH.7.855 — censo geométrico dos cruzamentos nos extremos

**Data:** 01/01/2027  
**Escopo:** diagramas inicial e final da candidata TN-V-008, transportados para o disco PL comum.  
**Estado:** verificador implementado; CI pendente.

A AH.854 contou cruzamentos estritos por pares de segmentos. Esse indicador não é invariante sob a troca do segmento representante quando um cruzamento coincide com um vértice PL. A AH.855 corrige a unidade de contagem nos extremos: calcula todas as interseções fechadas entre segmentos de dois fios, agrupa por coordenada racional exata e conta pontos geométricos únicos. As multiplicidades de incidência por segmentos são preservadas no relatório para auditoria.

O verificador reutiliza o transporte exato já estabelecido em AH.833, sem alterar a candidata nem os diagramas SVG. Para cada par A–B, A–C e B–C, compara o número de pontos geométricos únicos nos painéis inicial e final.

**Limite:** esta etapa resolve apenas a contagem geométrica nos extremos. Não agrupa ainda eventos algébricos intermediários, não verifica alturas (over/under) e não prova isotopia ambiente.

Verificador: `verificadores/tn_v_008_vertex_aware_endpoint_census.py`. Workflow: `.github/workflows/tn-v-008-vertex-aware-endpoint-census.yml`.
