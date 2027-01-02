# AH.7.856 — agrupamento global de eventos algébricos por ponto geométrico

**Data:** 01/01/2027  
**Escopo:** eventos inter-fios da candidata PL TN-V-008 no disco-modelo comum.  
**Estado:** CI aprovada após correção do predicado; resultado anterior de supercontagem preservado como histórico.

A AH.855 resolveu a contagem dos diagramas extremos ao contar pontos geométricos únicos. A AH.856 estende a mesma disciplina aos instantes intermediários: reúne os polinômios de orientação de todos os 394 pares de segmentos entre fios distintos, reconcilia raízes algébricas comuns por MDC e separa intervalos de raízes distintas. Em cada instante algébrico global, identifica exatamente quais extremos pertencem ao segmento oposto, usando sinais algébricos exatos para as desigualdades do parâmetro. Em seguida, compara as coordenadas algébricas dos pontos de contato e agrupa registros que representam o mesmo ponto geométrico.

Assim, a unidade reportada deixa de ser o par de segmentos e passa a ser o evento (instante algébrico, par de fios, ponto geométrico), mantendo a multiplicidade de incidências segmentares como dado de auditoria.

**Limite:** a etapa não prova por si só que o número de cruzamentos é preservado em todas as células abertas, nem verifica a informação de altura (over/under), colisões espaciais ou extensão ambiente. Os eventos em que vários fios se encontram exigem interpretação topológica adicional; agrupamento algébrico não substitui a análise de tipo de movimento.

Verificador: `verificadores/tn_v_008_global_event_point_grouping.py`. Workflow: `.github/workflows/tn-v-008-global-event-point-grouping.yml`.


## Resultado CI — 01/01/2027

CI `53196252523`: **success**. A reconciliação global produziu 108 instantes algébricos distintos para os eventos de orientação dos 394 pares de segmentos. Em 5 instantes foram encontrados contatos finitos de extremos em segmentos opostos. Os 10 registros de incidência foram agrupados em 5 pontos geométricos únicos por igualdade algébrica exata de coordenadas: 3 eventos para A–C e 2 para B–C; nenhum para A–B. Em todos os cinco casos, duas incidências segmentares representam o mesmo ponto geométrico, isto é, uma passagem pelo vértice da subdivisão PL e não dois pontos distintos.

O resultado explica os 14 contatos brutos reportados na AH.854: a auditoria AH.856 encontra 10 registros de incidência depois de reunir as raízes globais e agrupa-os em cinco eventos geométricos. A AH.854 permanece não homologada como certificado completo, pois a AH.856 ainda não certifica a contagem dos cruzamentos em todas as células abertas nem a coerência over/under.


## Retificação de estado — 02/01/2027

A tentativa de alteração da chamada de sinal no commit `d2766bf` foi incorreta: a assinatura efetiva em `tn_v_008_self_intersection_event_classification.py` é `sign_at_root(poly, root_poly, interval)`, portanto a chamada original deste verificador já estava na ordem correta. A tentativa foi revertida no commit `577c14d`. As CIs AH.856 `53232525514`, AH.889 `53232525806` e AH.890 `53232525525` passaram no commit de reversão. Isso não resolve a divergência AH.856/AH.841: os dois pipelines ainda precisam de comparação registro a registro, com as mesmas raízes, intervalos, segmentos e testes de incidência. O resultado 4/8/4 não deve ser interpretado como reconciliação com a AH.841.

AH.854 permanece não homologada. Esta etapa não demonstra nascimento/morte de cruzamentos, não certifica exaustividade e não conclui isotopia ambiente.
