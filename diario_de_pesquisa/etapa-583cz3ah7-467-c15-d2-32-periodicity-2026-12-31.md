# Etapa 583-CZ.3-AH.7.467-C15 — igualdade entre imagem entrante e núcleo de saída

**Data:** 31/12/2026  
**Sequência:** Cartan–Leray \(E_r^{p,q}=H^p(C_2,\Lambda^qT_i^*)\)  
**Verificador:** \`verificadores/ah7467_c15_d2_32_periodicity.py\`

## 1. Diferencial de saída e periodicidade

A AH.7.464 calculou
\[
d_2^{1,3}:E_2^{1,3}\longrightarrow E_2^{3,2}
\]
e provou que sua imagem tem ordem \(4,2,2\) em \(M_1,M_2,M_3\), respectivamente. Para determinar \(E_3^{3,2}\), também é necessário considerar
\[
d_2^{3,2}:E_2^{3,2}\longrightarrow E_2^{5,1}.
\]
A periodicidade de dois para a cohomologia de \(C_2\), compatível com o produto cup e a contração equivariante, identifica essa aplicação com a mesma matriz de \(d_2^{1,2}\) calculada na AH.7.462. Logo \(d_2^{3,2}\) é sobrejetiva.

## 2. Núcleos e imagens

As ordens dos grupos, calculadas por Smith, são:
\[
\begin{array}{c|c|c|c|c}
&|E_2^{3,2}|&|E_2^{5,1}|&
|\ker d_2^{3,2}|&|\operatorname{im}d_2^{1,3}|\\\hline
M_1&16&4&4&4\\
M_2&4&2&2&2\\
M_3&4&2&2&2
\end{array}
\]
A sobrejetividade fornece \(|\ker d_2^{3,2}|=|E_2^{3,2}|/|E_2^{5,1}|\). Além disso, a identidade \(d_2\circ d_2=0\) da sequência espectral garante
\[
\operatorname{im}d_2^{1,3}\subseteq\ker d_2^{3,2}.
\]
Como os dois subgrupos finitos têm a mesma ordem em cada modelo, eles são iguais. Portanto
\[
\boxed{E_3^{3,2}=\ker d_2^{3,2}/\operatorname{im}d_2^{1,3}=0.}
\]

## 3. Consequência

O alvo de
\[
d_3^{0,4}:E_3^{0,4}\to E_3^{3,2}
\]
é nulo. Assim \(d_3^{0,4}=0\) nos três modelos. A conclusão depende da igualdade entre imagem entrante e núcleo de saída, e não apenas da sobrejetividade do mapa de saída.

**Demonstrado:** sobrejetividade de \(d_2^{3,2}\), igualdade entre imagem entrante e núcleo de saída por comparação exata de ordens e \(E_3^{3,2}=0\).

**Em aberto:** outros termos e diferenciais da sequência, estabilização completa e extensões aditivas.
