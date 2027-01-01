# AH.7.871 — correspondência PL individual dos fios com marcos rotulados

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.871 constrói uma correspondência PL explícita, fio a fio, entre cada poligonal transportada do SVG ao disco comum (AH.833) e uma poligonal da forma normal corrigida (AH.867). Em cada fio são marcados, na ordem de orientação, os dois cruzamentos rotulados e os extremos inicial/final.

Para cada painel, os parâmetros de origem dos marcos são extraídos exatamente dos cruzamentos entre segmentos PL. Na poligonal-alvo, os marcos são os quatro vértices (dois extremos e dois cruzamentos) listados na ordem correspondente. A aplicação entre intervalos de parâmetros é definida linearmente em cada um dos três subintervalos. O verificador prova que todos os incrementos dos parâmetros de origem e destino são estritamente positivos; logo, cada aplicação é um homeomorfismo PL crescente do intervalo.

A construção dá, para cada fio, uma equivalência PL que preserva orientação, extremos marcados e os dois cruzamentos rotulados. As alturas da forma normal permanecem distintas, A>B>C, de modo que os três fios-alvo são disjuntos em 3D.

**Limite essencial:** são três homeomorfismos individuais de arcos. Não foi provado que se estendam conjuntamente a um único homeomorfismo ambiente do 3-bola, nem que respeitem uma triangulação ambiente comum. A obstrução planar rotulada AH.861 permanece válida e não é contornada por esta construção. O resultado é uma correspondência componente a componente, não uma conjugação ambiente.

Verificador: `verificadores/tn_v_008_strandwise_pl_landmark_map.py`. Workflow: `.github/workflows/tn-v-008-strandwise-pl-landmark-map.yml`.


## Resultado da CI — 01/01/2027

CI AH.871 `53200695244`: **success**. Nos dois painéis, para cada fio A, B e C, os parâmetros exatos dos extremos e dos dois cruzamentos rotulados foram extraídos da poligonal transportada. Em cada fio, a aplicação linear por partes entre os quatro marcos tem três inclinações estritamente positivas. Portanto, obtém-se um homeomorfismo PL crescente do intervalo de parâmetros que envia, na ordem, extremo inicial, primeiro cruzamento, segundo cruzamento e extremo final aos quatro marcos da poligonal-alvo da forma normal corrigida.

Parâmetros de origem (em coordenada segmento+fração) obtidos pela CI:
- Before: A `[0, 5/12, 3, 16]`; B `[0, 3/2, 509627/141504, 9]`; C `[0, 203/134, 652/113, 10]`.
- After: A `[0, 407/1472, 1221/1472, 16]`; B `[0, 46/67, 41/26, 9]`; C `[0, 127/58, 601/134, 10]`.

As três poligonais-alvo têm níveis espaciais distintos A>B>C. O resultado estabelece equivalências PL componente a componente, preservando orientação, extremos e marcos de cruzamento.

**Limite:** os três homeomorfismos de arcos são construídos independentemente. A etapa não prova que eles se estendam simultaneamente a um único homeomorfismo ambiente da 3-bola, nem que respeitem uma triangulação ambiente comum. Não se afirma conjugação ambiente global.
