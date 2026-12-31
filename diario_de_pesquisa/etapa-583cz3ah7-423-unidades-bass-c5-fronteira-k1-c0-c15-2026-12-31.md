# Etapa 583-CZ.3-AH.7.423 — unidades de Bass de C₅ e redução do limite da fronteira em C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo

Partimos exclusivamente da lacuna deixada pela etapa AH.7.422: ampliar o subgrupo conhecido na imagem
\[
K_1(A)\longrightarrow K_1(C_0),\qquad
A=\mathbb Z[t]/(t^5-1),\quad C_0=\mathbb F_3\times\mathbb F_{81}.
\]
Não repetimos a construção dos pullbacks nem o cálculo de \(K_1(C_0)\). O objetivo é usar unidades explícitas adicionais de \(A\), sem alegar que elas esgotam \(A^\times\).

## 2. Unidades cíclicas de Bass

Seja \(N=1+t+t^2+t^3+t^4\). Para \(k\) coprimo a 5 e \(m\) tal que \(k^m\equiv1\pmod5\), a unidade cíclica de Bass é
\[
u_{k,m}(t)=(1+t+\cdots+t^{k-1})^m+
\frac{1-k^m}{5}N.
\]
Tomamos os três pares \((k,m)=(2,4),(3,4),(4,2)\). Os coeficientes são inteiros, pois \(5\mid(k^m-1)\). Pela fórmula padrão das unidades de Bass, cada \(u_{k,m}\) é unidade de \(\mathbb Z[C_5]\).

A avaliação no componente trivial \(t=1\) é
\[
k^m+\frac{1-k^m}{5}\cdot5=1.
\]
Nos componentes não triviais, \(N=0\), de modo que a imagem em \(\mathbb F_{81}\) é \((1+\bar t+\cdots+\bar t^{k-1})^m\).

## 3. Reduções exatas em \(\mathbb F_{81}\)

Escrevemos
\[
\mathbb F_{81}=\mathbb F_3[x]/(x^4+x^3+x^2+x+1),\qquad \bar t=x.
\]
A aritmética é feita reduzindo cada produto pelo polinômio \(\Phi_5(x)\). As três imagens são:
\[
u_{2,4}\longmapsto (1+x)^4=2x^2,
\]
\[
u_{3,4}\longmapsto (1+x+x^2)^4=1+x+x^2+x^3,
\]
\[
u_{4,2}\longmapsto (1+x+x^2+x^3)^2=x^3.
\]
Em \(\mathbb F_{81}^{\times}\), seus ordens são, respectivamente, \(10,10,5\). Além disso, \(x\) tem ordem 5. O subgrupo gerado por essas quatro imagens tem exatamente 10 elementos; em particular, contém um elemento de ordem 2, que é \(-1\). Esse tamanho foi obtido por enumeração exata das potências no quociente polinomial, não por aproximação numérica.

As unidades de Bass têm primeira coordenada 1 em \(\mathbb F_3^\times\). Portanto, junto com \(t\) e \(-1\) da etapa 422, suas imagens geram
\[
H'=\langle(-1,-1),(1,x),(1,2x^2),
(1,1+x+x^2+x^3),(1,x^3)\rangle
\subseteq\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]
O subgrupo gerado no segundo fator tem ordem 10 e contém \(-1\); a primeira coordenada \(-1\) de \((-1,-1)\) fornece um fator independente de ordem 2. Logo
\[
|H'|=2\cdot10=20.
\]

## 4. Consequência para a fronteira

Como \(H'\) é levantado por unidades explícitas de \(A\), temos
\[
20\mid |\operatorname{im}\Delta|,\qquad
\Delta:K_1(A)\oplus K_1(B)\to K_1(C_0).
\]
Da etapa AH.7.408, \(|K_1(C_0)|=160\). Pela exatidão do quadrado de Milnor,
\[
|\operatorname{im}\partial|
=\frac{160}{|\operatorname{im}\Delta|}.
\]
Consequentemente,
\[
\boxed{|\operatorname{im}\partial|\mid8.}
\]
O limite anterior, divisor de 16, foi assim melhorado para divisor de 8.

## 5. Limites e classificação

**Demonstrado nesta etapa:** as três unidades de Bass indicadas são unidades de \(A\); suas reduções geram, com \(t\) e \(-1\), um subgrupo de ordem 20 em \(K_1(C_0)\); portanto a ordem da imagem da fronteira divide 8.

**Ainda não demonstrado:** que essas unidades geram toda a imagem de \(K_1(A)\); a contribuição de \(K_1(B)\); o valor exato de \(|\operatorname{im}\partial|\); a estrutura de \(K_1(R)\); e a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\). Não se conclui que a fronteira seja nula.

A enumeração finita aqui é uma verificação algébrica exata das potências no corpo \(\mathbb F_{81}\). Não foi executado o script do repositório nem CI remota nesta etapa.

## 6. Próxima lacuna

Investigar a imagem de \(K_1(B)\to K_1(C_0)\) e, em paralelo, estabelecer se as unidades de Bass usadas já dão a imagem completa relevante de \(A^\times\). Só depois será legítimo determinar o quociente exato que identifica \(\operatorname{im}\partial\).
