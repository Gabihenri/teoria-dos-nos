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
