# Ação módulo 2 do twist e preservação dos tipos de punctures

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** cálculo algébrico demonstrado; identificação da marcação geométrica pela paridade deve ser lida na convenção da cobertura.

## 1. Ação da matriz na rede

Na convenção adotada,
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
D(m,n)=(m+2n,n).
\]
Reduzindo módulo 2,
\[
D\equiv I_2\pmod 2,
\qquad D(m,n)\equiv(m,n)\pmod 2.
\]
Portanto, a ação de \(D\) fixa cada classe de paridade da rede \(\mathbb Z^2/2\mathbb Z^2\), não apenas o conjunto das classes.

## 2. Interpretação topológica

A redução módulo 2 é a ação induzida na cobertura toroidal de dois duplos punctures. A identidade módulo 2 é compatível com a classe de mapeamento que fixa individualmente os punctures da esfera de quatro punctures. Isso esclarece a linguagem da legenda da Figura 5: “Dehn twist interchanging the lower two punctures” deve ser entendida como twist ao redor de uma curva que envolve os dois punctures inferiores, e não como uma permutação que troca os dois pontos.

A matriz \(D\) é, portanto, compatível com uma torção pura (que não permuta os punctures), ao contrário de uma meia-torção que efetivamente os intercambiasse.

## 3. Consequência para as curvas especiais

A Figura 5(d) representa punctures especiais e ordinários por símbolos distintos. Como \(D\) preserva cada classe de paridade, ela não mistura as classes de punctures que sejam codificadas por essa paridade na cobertura. Isso elimina uma possível obstrução simples: a imagem de uma curva especial não é forçada a passar por punctures de tipo diferente apenas por uma permutação dos marcadores.

Mas isso **não prova** que \(D(\widetilde{\mathbf s}_{2n}(0))\) seja isotópica a \(\widetilde{\mathbf s}_{2n}(0)\). A isotopia depende da posição da curva em relação a todos os punctures, não apenas da permutação dos punctures. A Figura 5(d) continua sendo esquemática e não fornece coordenadas completas dos arcos.

## 4. O que fica corrigido

A descrição anterior como “twist que intercambia os punctures” poderia sugerir uma transposição dos pontos. A formulação correta é “Dehn twist ao redor da curva que separa/envolve os dois punctures inferiores”. O twist fixa os punctures individualmente.

## 5. Fonte

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Figura 5 e Definição 2.4. DOI: https://doi.org/10.1007/s00208-023-02697-5.
