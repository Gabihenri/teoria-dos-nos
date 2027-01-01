# AH.7.871 — correspondência PL individual dos fios com marcos rotulados

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.871 constrói uma correspondência PL explícita, fio a fio, entre cada poligonal transportada do SVG ao disco comum (AH.833) e uma poligonal da forma normal corrigida (AH.867). Em cada fio são marcados, na ordem de orientação, os dois cruzamentos rotulados e os extremos inicial/final.

Para cada painel, os parâmetros de origem dos marcos são extraídos exatamente dos cruzamentos entre segmentos PL. Na poligonal-alvo, os marcos são os quatro vértices (dois extremos e dois cruzamentos) listados na ordem correspondente. A aplicação entre intervalos de parâmetros é definida linearmente em cada um dos três subintervalos. O verificador prova que todos os incrementos dos parâmetros de origem e destino são estritamente positivos; logo, cada aplicação é um homeomorfismo PL crescente do intervalo.

A construção dá, para cada fio, uma equivalência PL que preserva orientação, extremos marcados e os dois cruzamentos rotulados. As alturas da forma normal permanecem distintas, A>B>C, de modo que os três fios-alvo são disjuntos em 3D.

**Limite essencial:** são três homeomorfismos individuais de arcos. Não foi provado que se estendam conjuntamente a um único homeomorfismo ambiente do 3-bola, nem que respeitem uma triangulação ambiente comum. A obstrução planar rotulada AH.861 permanece válida e não é contornada por esta construção. O resultado é uma correspondência componente a componente, não uma conjugação ambiente.

Verificador: `verificadores/tn_v_008_strandwise_pl_landmark_map.py`. Workflow: `.github/workflows/tn-v-008-strandwise-pl-landmark-map.yml`.
