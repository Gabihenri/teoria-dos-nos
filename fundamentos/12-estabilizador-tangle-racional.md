# Estabilizador do tangle racional trivial sob tranças esféricas puras

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** cálculo algébrico demonstrado no modelo de inclinações; identificação geométrica do gerador sujeita à convenção de coordenadas explicitada.

## 1. Problema

Seja \(P\subset S^2\) um conjunto de quatro pontos rotulados e \(Q_0\) o tangle racional de inclinação \(0\). Consideramos isotopia relativa que fixa ponto a ponto toda a fronteira \(S^2\), como nos fundamentos anteriores.

Queremos calcular
\[
\operatorname{Stab}(Q_0)=
\{\beta\in P_4(S^2):\beta(Q_0)\sim_\partial Q_0\},
\]
onde \(P_4(S^2)=\pi_1(F_4(S^2),q_0)\) é o grupo de tranças esféricas puras.

## 2. Representação por inclinações

A classificação de Conway identifica classes de tangles racionais com
\[
\mathbb Q\cup\{\infty\}=\mathbb{Q}P^1.
\]
A ação de classes de mapeamento sobre inclinações é projetiva. Na convenção adotada, uma matriz
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}
\]
atua por
\[
A\cdot r=\frac{ar+b}{cr+d}.
\]

Para a esfera com quatro pontos marcados, a representação projetiva do grupo de mapeamento orientado identifica a ação nas inclinações com \(PSL(2,\mathbb Z)\). Sob a representação do grupo de tranças puras esféricas, o grupo de mapeamento puro é identificado com o subgrupo principal de congruência
\[
\Gamma(2)=
\left\{
[A]\in PSL(2,\mathbb Z): A\equiv I\pmod 2
\right\}.
\]
Aqui a congruência é entendida em \(SL(2,\mathbb Z)\), módulo a identificação \(A\sim -A\). A ação sobre inclinações é fiel nesse modelo projetivo.

## 3. Cálculo do estabilizador de \(0\)

Seja
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\Gamma(2).
\]
A condição \(A\cdot0=0\) equivale a
\[
\frac bd=0,
\]
portanto \(b=0\). Como \(\det A=1\), temos \(ad=1\), com \(a,d\in\mathbb Z\), logo \(a=d=1\) ou \(a=d=-1\). Em \(PSL(2,\mathbb Z)\), as matrizes \(A\) e \(-A\) representam o mesmo elemento. Podemos então escolher \(a=d=1\).

A condição \(A\equiv I\pmod2\) exige \(c\equiv0\pmod2\). Assim,
\[
\operatorname{Stab}_{\Gamma(2)}(0)
=
\left\{
\begin{pmatrix}1&0\\2n&1\end{pmatrix}:n\in\mathbb Z
\right\}
=
\left\langle
\begin{pmatrix}1&0\\2&1\end{pmatrix}
\right\rangle.
\]
A transformação correspondente é
\[
r\longmapsto\frac{r}{2nr+1}.
\]
Ela fixa \(0\) e, para \(n\ne0\), não fixa todas as inclinações.

Portanto, **na representação projetiva padrão e para o tangle racional \(Q_0\), o estabilizador da inclinação \(0\) é cíclico infinito**:
\[
\boxed{\operatorname{Stab}_{\Gamma(2)}(0)\cong\mathbb Z.}
\]

É necessário distinguir o grupo de tranças puras esféricas do grupo de mapeamento puro. A aplicação natural tem sequência exata central \(1\to\mathbb Z/2\to P_4(S^2)\to\operatorname{PMod}(S^2,4)\to1\). O núcleo é gerado pela trança esférica central de ordem dois e atua trivialmente nas inclinações. A pré-imagem do estabilizador cíclico é, portanto, uma extensão central de \(\mathbb Z\) por \(\mathbb Z/2\). Como qualquer levantamento do gerador tem imagem de ordem infinita, essa pré-imagem é \(\mathbb Z\times\mathbb Z/2\), não \(\mathbb Z\).

## 4. Interpretação geométrica

O gerador
\[
\begin{pmatrix}1&0\\2&1\end{pmatrix}
\]
é um par de torções de Dehn em torno da curva essencial cuja classe de inclinação é \(0\), com sinal determinado pela convenção. Geometricamente, é o movimento puro que torce em torno da curva que representa a separação associada à inclinação preservada.

É importante não confundir esse gerador com o Dehn twist usado no exemplo anterior para produzir
\[
r\longmapsto r+2,\qquad Q_0\longmapsto Q_2.
\]
Esse último é representado por uma matriz triangular superior, não pertence ao estabilizador de \(0\). O gerador do estabilizador é triangular inferior na convenção fracionária acima.

## 5. Verificações e limites

1. A condição \(A\cdot0=0\) foi reduzida exatamente a \(b=0\).
2. Determinante um e congruência módulo dois foram usados para obter \(a=d=1\) em \(PSL\) e \(c=2n\).
3. O subgrupo obtido é infinito cíclico, pois as matrizes para \(n\in\mathbb Z\) são distintas em \(PSL(2,\mathbb Z)\).
4. O cálculo classifica o estabilizador da inclinação \(0\) dentro da ação efetiva nas inclinações. Não classifica automaticamente o estabilizador de um tangle arbitrário, nem a ação em tangles não racionais.
5. O grupo de mapeamento puro, e não o grupo de tranças puras esféricas, é identificado com \(\Gamma(2)\). O grupo de tranças puras possui o núcleo central \(\mathbb Z/2\). Ao trocar a base de inclinações, o estabilizador efetivo aparece conjugado.

## 6. Próximo problema

Estender o cálculo para uma inclinação arbitrária \(p/q\). Como a ação é transitiva nas inclinações racionais projetivas, o estabilizador deve ser conjugado ao estabilizador de \(0\). A tarefa seguinte é escrever explicitamente esse conjugador e obter uma fórmula matricial para
\[
\operatorname{Stab}(Q_{p/q}).
\]
Depois, comparar estabilizadores de tangles racionais e não racionais.

## Referências

- P. R. Cromwell, *Knots and Links*, Cambridge University Press, 2004, capítulo 8, “Rational Tangles”, DOI: https://doi.org/10.1017/CBO9780511809767.010.
- “Thin links and Conway spheres”, *Compositio Mathematica* (2024), definição 3.3 e discussão da ação de \(PSL(2,\mathbb Z)\) nas inclinações de tangles racionais: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8.
- “Tangles, Relative Character Varieties, and Perturbed Flat Moduli Spaces”, *The Open Book Series* 5 (2022), discussão da esfera com quatro pontos marcados e ação de \(PSL(2,\mathbb Z)\): https://msp.org/obs/2022/5-1/obs-v5-n1-s.pdf.
- L. Chen e N. Salter, “Section problems for configurations of points on the Riemann sphere”, especialmente seção 2.6: sequência central entre tranças esféricas e grupos de mapeamento. https://nsalter.science.nd.edu/research/sphericalbraid.pdf.
- I. Romaidis e I. Runkel, “CFT Correlators and Mapping Class Group Averages”, *Communications in Mathematical Physics* (2024), seção 4.2.6: geradores de Dehn twists para a esfera com quatro pontos marcados. https://doi.org/10.1007/s00220-024-05111-6.
