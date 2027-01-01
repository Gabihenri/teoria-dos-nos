# AH.7.859 — correspondência combinatória entre o modelo do Capítulo 33 e TN-V-008

**Data:** 01/01/2027  
**Estado:** verificador implementado; CI pendente.

A AH.858 certificou uma isotopia ambiente para a candidata PL específica do SVG TN-V-008, com alturas constantes A>B>C. O Capítulo 33 contém outra realização espacial, em forma normal:
\[
A(x)=(x,0,1),\quad B(x)=(x,x,0),\quad C_t(x)=(x,-x+t,-1).
\]
A AH.859 verifica a ponte combinatória entre essas duas realizações, sem confundir igualdade de diagramas com conjugação pontual.

No modelo do Capítulo 33, as abscissas são x_AB=0, x_AC=t e x_BC=t/2. O cálculo exato dos caminhos SVG, após transporte ao disco PL comum, determina a ordem dos cruzamentos ao longo de cada fio e deduplica incidências em vértices. A comparação usa t=+1/4 para o painel SVG Before e t=−1/4 para o painel SVG After, porque a direção temporal gráfica do SVG é oposta ao parâmetro t do modelo do Capítulo 33.

A correspondência exigida é:
- Before / t=+1/4: A: AB<AC; B: AB<BC; C: BC<AC.
- After / t=−1/4: A: AC<AB; B: BC<AB; C: AC<BC.
- Em ambos: alturas A>B>C, isto é, A sobre B e C, e B sobre C.

**Limite:** a aprovação certifica a ordem de cruzamentos rotulados e a informação over/under. Não constrói, por si só, uma conjugação ambiente ponto a ponto, nem um mapa específico de fronteira fixa entre as duas realizações geométricas distintas. A isotopia ambiente da candidata PL permanece sustentada pela AH.858; a do modelo normal-form, pela construção analítica do Capítulo 33.

Verificador: `verificadores/tn_v_008_ch33_combinatorial_correspondence.py`. Workflow: `.github/workflows/tn-v-008-ch33-combinatorial-correspondence.yml`.


## Resultado CI — 01/01/2027

CI AH.859 `53196999467`: **success**. O painel SVG Before coincide, em ordem de cruzamentos rotulados ao longo dos três fios, com a forma normal do Capítulo 33 em `t=+1/4`; o painel SVG After coincide com `t=-1/4`. Em ambos os painéis, a ordem de altura é A>B>C. Logo, a direção temporal gráfica do SVG é oposta ao sentido crescente do parâmetro do modelo do Capítulo 33.

O resultado estabelece correspondência combinatória dos diagramas (ordem de cruzamentos e dados over/under). Não estabelece conjugação ambiente ponto a ponto, nem fornece um mapa específico de fronteira fixa entre as realizações geométricas.
