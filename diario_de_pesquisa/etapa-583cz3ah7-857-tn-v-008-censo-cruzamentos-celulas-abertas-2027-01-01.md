# AH.7.857 — censo geométrico de cruzamentos em todas as células abertas

**Data:** 01/01/2027  
**Estado:** verificador implementado; CI pendente.

A AH.7.856 reuniu os instantes algébricos globais e identificou contatos de extremos em segmentos opostos. A AH.7.857 toma um ponto racional estritamente interior a cada componente do complemento da lista global de raízes. Em cada amostra, calcula todas as interseções fechadas dos segmentos de cada par de fios no disco-modelo comum e deduplica os resultados por coordenadas racionais exatas.

A propriedade testada é a cardinalidade do conjunto de pontos geométricos distintos, não o número de pares de segmentos que representam cada ponto. O teste exige exatamente um ponto de cruzamento geométrico para AB, AC e BC em cada célula.

**Limite lógico:** a amostragem racional em cada célula, embora cada célula seja delimitada por todos os zeros dos polinômios de orientação considerados, não substitui por si só uma prova de constância da incidência em toda a célula, a menos que se conclua a análise semialgébrica das condições de inclusão. Tampouco classifica a ordem over/under, colisões espaciais ou isotopia ambiente. A homologação será limitada ao censo exato nas amostras e à cobertura das células construídas.

Verificador: `verificadores/tn_v_008_global_open_cell_crossing_census.py`. Workflow: `.github/workflows/tn-v-008-global-open-cell-crossing-census.yml`.


## Resultado CI — 01/01/2027

CI `53196507539`: **success**. A lista global contém 108 instantes algébricos distintos e, portanto, 109 células complementares em (0,1). Em uma amostra racional exata de cada célula, o censo por coordenadas deduplicadas encontrou exatamente um ponto geométrico de cruzamento para cada par A–B, A–C e B–C. Nas 109 amostras, a multiplicidade por pares de segmentos também foi 1 para cada par de fios.

**Interpretação restrita:** o resultado é um censo exato nas 109 amostras, não uma demonstração automática de constância em cada célula inteira. Os instantes algébricos ainda precisam de classificação topológica completa; a ordem over/under e a isotopia ambiente não foram certificadas.


## 5. Auditoria lógica de cobertura — 02/01/2027

A leitura do verificador `tn_v_008_global_open_cell_crossing_census.py` confirma que a AH.857 constrói os limites globais a partir dos intervalos produzidos por `audit.root_groups(polys)`, toma um ponto racional em cada intervalo complementar e conta interseções fechadas por coordenadas exatas. O teste verifica uma amostra por célula e obtém um ponto geométrico único para AB, AC e BC em cada amostra.

**Limite formal reafirmado:** o código não demonstra que a incidência permanece constante em toda célula. O fato de todos os quatro determinantes relevantes serem não nulos em uma amostra não certifica, sem análise adicional, a inclusão dos parâmetros de interseção nos intervalos [0,1] ao longo da célula inteira. Portanto, a AH.857 é um censo exato das amostras e não um certificado completo de constância de cruzamentos.

A AH.853 tem escopo diferente: separa raízes por MDC e certifica células para pares não adjacentes de segmentos do mesmo fio, concluindo ausência de auto-interseção nesse domínio. Não pode ser transferida automaticamente para os pares de fios distintos.

**Próxima obrigação técnica:** construir um verificador global por par de segmentos que, em cada célula aberta, prove a invariância dos sinais dos quatro determinantes e trate explicitamente as condições de parâmetro de interseção (0<u<1), (0<v<1). O certificado deve enumerar todas as raízes relevantes, reconciliar raízes compartilhadas e demonstrar que cada condição de inclusão é constante no intervalo. Até lá, a cardinalidade de cruzamentos AB/AC/BC permanece certificada apenas nas amostras racionais.

Nenhuma conclusão de isotopia planar relativa à fronteira ou isotopia ambiente é autorizada por esta etapa.
