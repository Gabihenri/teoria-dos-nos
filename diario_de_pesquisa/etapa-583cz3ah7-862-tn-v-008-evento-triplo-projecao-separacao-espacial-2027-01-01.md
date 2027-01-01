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
