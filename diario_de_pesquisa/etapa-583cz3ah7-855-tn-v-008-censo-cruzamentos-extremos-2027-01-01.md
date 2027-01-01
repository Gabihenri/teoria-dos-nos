# AH.7.855 — censo geométrico dos cruzamentos nos extremos

**Data:** 01/01/2027  
**Escopo:** diagramas inicial e final da candidata TN-V-008, transportados para o disco PL comum.  
**Estado:** verificador implementado; CI pendente.

A AH.854 contou cruzamentos estritos por pares de segmentos. Esse indicador não é invariante sob a troca do segmento representante quando um cruzamento coincide com um vértice PL. A AH.855 corrige a unidade de contagem nos extremos: calcula todas as interseções fechadas entre segmentos de dois fios, agrupa por coordenada racional exata e conta pontos geométricos únicos. As multiplicidades de incidência por segmentos são preservadas no relatório para auditoria.

O verificador reutiliza o transporte exato já estabelecido em AH.833, sem alterar a candidata nem os diagramas SVG. Para cada par A–B, A–C e B–C, compara o número de pontos geométricos únicos nos painéis inicial e final.

**Limite:** esta etapa resolve apenas a contagem geométrica nos extremos. Não agrupa ainda eventos algébricos intermediários, não verifica alturas (over/under) e não prova isotopia ambiente.

Verificador: `verificadores/tn_v_008_vertex_aware_endpoint_census.py`. Workflow: `.github/workflows/tn-v-008-vertex-aware-endpoint-census.yml`.


## Resultado CI — 01/01/2027

CI `53196100980`: **success**. Em ambos os diagramas extremos, o censo exato por coordenadas racionais encontrou exatamente um ponto geométrico de interseção para cada par A–B, A–C e B–C. No painel inicial, o cruzamento A–C aparece em dois pares de segmentos adjacentes, mas corresponde a um único ponto; essa é a explicação da contagem estrita A–C = 0 no diagnóstico AH.854. Nos outros pares, cada cruzamento tem um único representante segmentar. No painel final, os três pontos têm um representante segmentar cada.

Isso corrige a discrepância das contagens **nos extremos**: A–B 1→1, A–C 1→1 e B–C 1→1, com contagem geométrica de pontos únicos. Não resolve os eventos intermediários: a AH.854 segue não homologada e a deduplicação por ponto algébrico ao longo de todo o parâmetro permanece pendente.
