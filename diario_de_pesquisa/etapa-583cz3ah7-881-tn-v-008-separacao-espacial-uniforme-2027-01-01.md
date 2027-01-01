# AH.7.881 — Separação espacial uniforme e hipóteses de extensão relativa

**Data:** 01/01/2027  
**Estado:** homologada no escopo declarado; CI `53215873163` concluída com sucesso.  
**Pré-requisito reexecutado:** AH.858, incluindo AH.851/AH.853 e a auditoria dos segmentos adjacentes.

## Objetivo

Explicitar e certificar as hipóteses topológicas usadas para passar da família PL de AH.834/AH.858 a uma isotopia ambiente relativa aos seis extremos marcados. O foco desta etapa é a separação uniforme entre fios distintos, a compacidade uniforme da família e a fixação exata dos extremos; não se pretende construir uma conjugação ponto a ponto com a forma normal do Capítulo 33.

## Verificações exatas

O verificador `verificadores/tn_v_008_uniform_spatial_separation.py` reexecuta `verificadores/tn_v_008_spatial_lift_embedding.py`, que por sua vez reexecuta os certificados de eventos algébricos para auto-interseções não adjacentes e a auditoria de segmentos adjacentes.

Resultados confirmados na CI `53215873163`:
- seis extremos marcados fixos, com igualdade racional exata entre os painéis Before e After;
- 38 trajetórias de vértices PL correspondentes, todas afins no parâmetro temporal;
- toda a família projetada contida no quadrado fechado `[-100,100]^2`; o limite vale para os vértices por convexidade e, portanto, para cada segmento PL;
- níveis espaciais constantes `z_A=2`, `z_B=1`, `z_C=0`;
- separações verticais uniformes: `d_z(A,B)=1`, `d_z(B,C)=1`, `d_z(A,C)=2`;
- todos os fios contidos no bloco compacto `[-100,100]^2 × [0,2]`;
- AH.858 reexecutada com 32 pares de segmentos adjacentes, sem dobra de retorno, sobreposição ou segmento degenerado; a cobertura algébrica AH.853 e a classificação de eventos AH.851 também passaram.

Como os níveis z são distintos e constantes, pontos de fios diferentes nunca coincidem, e a distância euclidiana entre quaisquer dois fios distintos é uniformemente pelo menos 1. Para cada fio individual, AH.851/AH.853 excluem auto-interseções entre segmentos não adjacentes nos instantes algébricos e nas células abertas, enquanto AH.858 trata os segmentos adjacentes e seus eventos de colinearidade/degeneração.

## Consequência topológica

Cada instante define, assim, uma união de três arcos PL embutidos e disjuntos em `R^3`. As correspondências de vértices dão uma família contínua de parametrizações; os seis extremos são fixos em todo o intervalo. Trata-se de uma isotopia de um 1-complexo compacto (três intervalos) relativa ao seu conjunto de seis extremos. Pelo teorema PL de extensão de isotopias, a isotopia do tangle estende-se a uma isotopia ambiente de `R^3` que fixa esses seis pontos.

Esta conclusão é relativa aos seis extremos, não à fronteira inteira do disco de projeção. A extensão ambiente não é construída explicitamente por fórmula nesta etapa; sua existência decorre do teorema de extensão aplicado à isotopia PL certificada.

## Limites preservados

- A isotopia certificada é a da candidata PL obtida pelo transporte comum e interpolação linear AH.834/AH.858 entre os dois painéis do SVG.
- A etapa não demonstra que a projeção intermediária tenha exatamente um único evento triplo e nenhum outro evento singular; o que se certifica é uma isotopia espacial de embeddings, não a classificação completa do filme de projeção.
- Não há conjugação ambiente ponto a ponto entre essa candidata e a forma normal analítica do Capítulo 33.
- A conclusão não transforma AH.854 em homologada, não remove os limites de AH.855–856 e não resolve `Wh(C15)`.

## Arquivos e rastreabilidade

- Verificador: `verificadores/tn_v_008_uniform_spatial_separation.py`.
- Workflow: `.github/workflows/tn-v-008-uniform-spatial-separation.yml`.
- CI: `53215873163` — success.

**Conclusão:** a candidata PL específica do TN-V-008 satisfaz as hipóteses de uma isotopia de três arcos embutidos, com seis extremos fixos, e admite extensão a isotopia ambiente relativa a esses extremos. A ponte geométrica ponto a ponto com a forma normal do Capítulo 33 continua aberta.