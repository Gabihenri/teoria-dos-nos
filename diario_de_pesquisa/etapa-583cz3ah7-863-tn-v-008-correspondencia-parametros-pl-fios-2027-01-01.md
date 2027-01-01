# AH.7.863 — correspondência PL dos parâmetros individuais dos fios

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação depende da execução.

A AH.859 compara a ordem combinatória dos cruzamentos, mas não registra os parâmetros exatos em que cada fio os percorre. A AH.863 amplia essa comparação sem pressupor uma equivalência planar global.

Para cada painel, são calculados exatamente os parâmetros dos dois cruzamentos em cada poligonal transportada ao disco comum. Esses parâmetros são pareados com os valores da forma normal do Capítulo 33:
- Before: (x_{AB}=0), (x_{AC}=1/4), (x_{BC}=1/8);
- After: (x_{AB}=0), (x_{AC}=-1/4), (x_{BC}=-1/8).

Em cada fio, os extremos marcados são associados a (x=-1/2) e (x=1/2). A rotina constrói a interpolação linear por partes entre os parâmetros-fonte e esses valores-alvo, exigindo estrita monotonicidade e inclinações positivas.

**Interpretação:** se aprovada, a etapa estabelece uma reparametrização PL crescente de cada arco individual que preserva a ordem e identifica os dois eventos de cruzamento rotulados. Isso fortalece a correspondência parametrizada por fio, mas não produz um único homeomorfismo do disco que transporte os três fios simultaneamente. A obstrução planar da AH.861 permanece válida, e não se afirma conjugação ambiente ponto a ponto.

Verificador: `verificadores/tn_v_008_strandwise_parameter_correspondence.py`. Workflow: `.github/workflows/tn-v-008-strandwise-parameter-correspondence.yml`.
