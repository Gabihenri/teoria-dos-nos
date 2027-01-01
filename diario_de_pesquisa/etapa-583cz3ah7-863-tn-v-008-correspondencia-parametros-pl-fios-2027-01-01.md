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


## Resultado da CI — 01/01/2027

CI AH.863 `53198033894`: **success**. Foram construídas seis reparametrizações PL crescentes, uma para cada fio em cada painel, com inclinações estritamente positivas. Os parâmetros-fonte exatos dos dois cruzamentos e os extremos foram pareados com os parâmetros (x) da forma normal do Capítulo 33.

Resumo dos nós-alvo:
- Before: A ((-1/2,0,1/4,1/2)), B ((-1/2,0,1/8,1/2)), C ((-1/2,1/8,1/4,1/2)).
- After: A ((-1/2,-1/4,0,1/2)), B ((-1/2,-1/8,0,1/2)), C ((-1/2,-1/4,-1/8,1/2)).

As listas são ordenadas ao longo de cada fio, e cada reparametrização é afim por partes entre os nós correspondentes. Isso estabelece uma correspondência paramétrica individual de arcos, não um homeomorfismo planar comum nem uma conjugação ambiente ponto a ponto.
