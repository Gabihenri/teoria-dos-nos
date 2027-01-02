# AH.7.886 — censo exato de cruzamentos únicos nas células abertas

**Data:** 02/01/2027  
**Escopo:** família PL interpolada TN-V-008 no disco comum; pares A–B, A–C e B–C.  
**Estado inicial:** verificador implementado; homologação condicionada à CI.

## Pergunta

AH.854 detectou mudanças nos indicadores por par de segmentos, e AH.855 mostrou que a contagem correta nos extremos é por pontos geométricos únicos (um cruzamento para cada par de fios). AH.856 agrupou eventos algébricos por instante e ponto, mas não contou os cruzamentos geométricos únicos em cada célula aberta do parâmetro.

AH.886 constrói a partição global do parâmetro a partir de todas as raízes algébricas dos determinantes de orientação dos 394 pares de segmentos. Entre intervalos isolantes disjuntos consecutivos, escolhe um racional exato e calcula todas as interseções próprias entre segmentos de fios distintos. As coordenadas racionais dos pontos são deduplicadas, de modo que a unidade de contagem é o ponto geométrico e não a incidência segmentar.

## Critério de verificação

- A partição inclui todas as raízes de orientação isoladas no intervalo do movimento.
- Cada célula aberta não vazia recebe um representante racional exato.
- Em cada representante, as interseções próprias são calculadas por determinantes racionais.
- Interseções que aparecem em mais de um par de segmentos são contadas uma única vez por par de fios.
- O censo deve ser constante em todas as células e coincidir com os três cruzamentos genéricos esperados (AB, AC, BC).

A verificação cobre a contagem genérica nas células abertas. Não classifica, por si só, o tipo local de cada evento algébrico, não certifica a coerência over/under e não substitui uma prova de isotopia ambiente.

## Dependências e limites

Reutiliza a construção exata do disco comum e a reconciliação de raízes da AH.854. AH.855 fornece a contagem geométrica nos extremos; AH.856 fornece a interpretação de contatos em vértices como pontos geométricos únicos. AH.885 demonstra isotopias PL individuais dos seis arcos, mas não um homeomorfismo planar único para os três fios.

**Não homologar AH.854 por consequência automática.** Mesmo com CI aprovada, a conclusão desta etapa deve permanecer restrita ao censo nas células abertas. A identificação original da colagem C15 e a classe em Wh(C15) continuam abertas.

Verificador: `verificadores/tn_v_008_unique_crossing_open_cell_census.py`.  
Workflow: `.github/workflows/tn-v-008-unique-crossing-open-cell-census.yml`.


## Resultado da CI — 02/01/2027

CI `53229600506`: **success**. A reconciliação exata encontrou 108 instantes algébricos distintos e 109 células abertas não vazias. Um representante racional exato foi avaliado em cada célula. Em todas, o número de pontos geométricos únicos de cruzamento foi AB=1, AC=1 e BC=1. A contagem genérica é, portanto, constante em todas as células abertas e coincide com o censo dos dois extremos em AH.855.

**Conclusão homologada:** preservação do censo de cruzamentos projetados genéricos em cada célula aberta da família PL TN-V-008. **Não concluído:** classificação local de todos os eventos nos instantes algébricos, coerência over/under e extensão ambiente específica derivada deste censo. AH.854 continua não homologada como auditoria completa; C15 e Wh(C15) permanecem em aberto.
