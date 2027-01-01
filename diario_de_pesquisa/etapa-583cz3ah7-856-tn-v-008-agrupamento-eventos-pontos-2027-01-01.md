# AH.7.856 — agrupamento global de eventos algébricos por ponto geométrico

**Data:** 01/01/2027  
**Escopo:** eventos inter-fios da candidata PL TN-V-008 no disco-modelo comum.  
**Estado:** verificador implementado; CI pendente.

A AH.855 resolveu a contagem dos diagramas extremos ao contar pontos geométricos únicos. A AH.856 estende a mesma disciplina aos instantes intermediários: reúne os polinômios de orientação de todos os 394 pares de segmentos entre fios distintos, reconcilia raízes algébricas comuns por MDC e separa intervalos de raízes distintas. Em cada instante algébrico global, identifica exatamente quais extremos pertencem ao segmento oposto, usando sinais algébricos exatos para as desigualdades do parâmetro. Em seguida, compara as coordenadas algébricas dos pontos de contato e agrupa registros que representam o mesmo ponto geométrico.

Assim, a unidade reportada deixa de ser o par de segmentos e passa a ser o evento (instante algébrico, par de fios, ponto geométrico), mantendo a multiplicidade de incidências segmentares como dado de auditoria.

**Limite:** a etapa não prova por si só que o número de cruzamentos é preservado em todas as células abertas, nem verifica a informação de altura (over/under), colisões espaciais ou extensão ambiente. Os eventos em que vários fios se encontram exigem interpretação topológica adicional; agrupamento algébrico não substitui a análise de tipo de movimento.

Verificador: `verificadores/tn_v_008_global_event_point_grouping.py`. Workflow: `.github/workflows/tn-v-008-global-event-point-grouping.yml`.
