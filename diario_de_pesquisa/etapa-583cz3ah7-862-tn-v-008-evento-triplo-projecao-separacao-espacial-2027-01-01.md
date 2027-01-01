# AH.7.862 — evento triplo da projeção e separação espacial

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; resultado pendente.

A AH.861 mostrou que não há equivalência planar dos grafos projetados que preserve simultaneamente os fios e a identidade dos três cruzamentos. A AH.862 muda o objeto da comparação: em vez de tentar transportar um grafo planar rotulado, verifica diretamente o evento tridimensional da forma normal do Capítulo 33.

No modelo
\[
A(x)=(x,0,1),\quad B(x)=(x,x,0),\quad C_t(x)=(x,-x+t,-1),
\]
as abscissas projetadas dos cruzamentos são
\[
x_{AB}=0,\quad x_{AC}=t,\quad x_{BC}=t/2.
\]
Para t≠0 são distintas; em t=0 coincidem em (0,0). Os pontos espaciais correspondentes são (0,0,1), (0,0,0) e (0,0,-1), portanto distintos.

A transformação
\[
F_t(x,y,z)=(x,y+t z(z-1)/2,z)
\]
tem inversa explícita e jacobiano de determinante 1. Ela fixa A e B e envia C_0 exatamente a C_t. Assim, o evento triplo ocorre somente na projeção; não há colisão espacial.

**Limite:** esta certificação é para o modelo analítico normal-form do Capítulo 33. Não identifica ponto a ponto esse modelo com as seis poligonais específicas do SVG TN-V-008. Essa correspondência geométrica permanece uma questão distinta.

Verificador: `verificadores/tn_v_008_projection_triple_event.py`. Workflow: `.github/workflows/tn-v-008-projection-triple-event.yml`.


## Resultado da CI — 01/01/2027

CI AH.862 `53197831267`: **success**. A execução simbólica exata confirmou as abscissas projetadas (x_{AB}=0), (x_{AC}=t), (x_{BC}=t/2); em (t=0), os três cruzamentos projetados coincidem em ((0,0)), enquanto os pontos espaciais são ((0,0,1)), ((0,0,0)) e ((0,0,-1)), distintos. A transformação ambiente (F_t(x,y,z)=(x,y+t z(z-1)/2,z)) tem jacobiano de determinante 1, inversa explícita, fixa A e B e leva (C_0) a (C_t).

A AH.862 certifica, portanto, que no modelo normal-form o evento triplo é uma singularidade da projeção e não uma colisão dos fios. Não estabelece uma identificação ponto a ponto com as poligonais SVG TN-V-008.


## Retificação de escopo — AH.866

A transformação explícita (F_t) da AH.862 não fixa os seis extremos da versão compacta (x\in[-1/2,1/2]): os dois extremos de C deslocam-se por ((0,t,0)). Portanto, a conclusão correta da AH.862 é isotopia ambiente da configuração não marcada, não isotopia relativa aos seis extremos. A prova de isotopia relativa aos extremos da AH.858 refere-se à candidata PL distinta e não é transferida automaticamente para a forma normal do Capítulo 33.
