# Etapa 583-CZ.3-AH.7.433 — posto de Wh(C15) e suporte ciclotômico da torção residual

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

A AH.7.432 demonstrou que a classe residual de \(F=F_3^{(4)}\) tem ordem infinita. Esta etapa determina o posto de todo \(\operatorname{Wh}(C_{15})\) e localiza em quais componentes ciclotômicas a classe pode contribuir. Não pretende produzir, ainda, uma base integral nem coordenadas inteiras.

## 2. Posto de Wh(C15)

Para um grupo finito \(G\), o teorema de Bass dá
\[
\operatorname{rank}\operatorname{Wh}(G)=r(G)-q(G),
\]
onde \(r(G)\) é o número de representações reais irredutíveis e \(q(G)\) o número de representações racionais irredutíveis (equivalentemente, para \(G\) abeliano, o número de classes de pares \(\{g,g^{-1}\}\) menos o número de subgrupos cíclicos).

Para \(C_{15}=\langle t\rangle\):
- as classes de pares inversos são \(1\), mais os sete pares \(\{t^k,t^{-k}\}\), portanto \(r(C_{15})=8\);
- os subgrupos cíclicos são determinados pelos divisores \(1,3,5,15\), portanto \(q(C_{15})=4\).

Logo
\[
\boxed{\operatorname{Wh}(C_{15})\cong\mathbb Z^4.}
\]
Aqui a ausência de torção usa o teorema clássico para grupos cíclicos finitos; o cálculo de posto, por si só, só determina a parte livre.

## 3. Avaliações exatas da unidade residual

Da AH.7.405,
\[
F=F_3^{(4)}=F_1^2-N,
\qquad F_1=1+t+t^2+t^3,
\qquad N=1+t+\cdots+t^{14}.
\]
Para qualquer raiz \(\zeta_d\) de ordem \(d>1\), com \(d\mid15\), temos \(N(\zeta_d)=0\), de modo que
\[
F(\zeta_d)=F_1(\zeta_d)^2.
\]

### Componente de ordem 3

Como \(1+\zeta_3+\zeta_3^2=0\),
\[
F_1(\zeta_3)=1+\zeta_3+\zeta_3^2+\zeta_3^3=1,
\qquad
\boxed{F(\zeta_3)=1.}
\]

### Componente de ordem 5

Como \(1+\zeta_5+\zeta_5^2+\zeta_5^3=-\zeta_5^4\),
\[
\boxed{F(\zeta_5)=\zeta_5^8=\zeta_5^3.}
\]
Esta é uma raiz da unidade e, portanto, representa a classe trivial no quociente por unidades triviais do componente ciclotômico.

### Componente de ordem 15

\[
\boxed{F(\zeta_{15})=(1+\zeta_{15}+\zeta_{15}^2+\zeta_{15}^3)^2.}
\]
Esta componente é a única das três não triviais após eliminar as componentes de ordem 3 e 5. A unidade é real positiva apenas após a normalização por uma raiz da unidade apropriada; para o homomorfismo logarítmico usamos diretamente os módulos absolutos, que não dependem dessa normalização.

## 4. Vetor logarítmico exato por fórmula e aproximação numérica

Escolhemos representantes dos pares conjugados de embeddings de \(\mathbb Q(\zeta_{15})\):
\[
k=1,2,4,7.
\]
O vetor logarítmico da componente de ordem 15 é
\[
\ell_k=2\log\left|1+\zeta_{15}^k+\zeta_{15}^{2k}+\zeta_{15}^{3k}\right|.
\]
Numericamente, com avaliação complexa de alta precisão:
\[
\boxed{
\ell\approx
(2.547555038879108,\;
1.788192414233886,\;
-2.547555038879108,\;
-1.788192414233886).
}
\]
A soma das quatro coordenadas é zero, como exige a norma absoluta igual a 1 da unidade. O vetor não é nulo, confirmando analiticamente a presença de uma componente de posto livre no campo ciclotômico de condutor 15. A prova de infinitude, contudo, permanece a prova algébrica da AH.7.432, não a aproximação decimal.

A componente de ordem 5 tem logaritmos nulos, pois \(F(\zeta_5)=\zeta_5^3\); a componente de ordem 3 também é trivial.

## 5. Consequências para a busca de coordenadas

O posto total é 4, mas o vetor de \(F\) está suportado apenas no fator de condutor 15, cujo subcampo real tem grau 4 e posto de unidades 3. Assim:
- uma base integral de \(\operatorname{Wh}(C_{15})\) precisa conter uma direção proveniente do fator de condutor 5;
- a classe residual \([F]^{-1}\) tem coordenada zero nessa direção de condutor 5;
- as três coordenadas restantes exigem uma base integral de unidades do campo real de condutor 15 e a normalização das raízes da unidade;
- o vetor logarítmico não fornece por si só coordenadas inteiras, nem prova que qualquer conjunto escolhido de unidades ciclotômicas seja unimodular.

Esta decomposição reduz o problema: em vez de construir simultaneamente quatro direções, basta coordenatizar a classe no reticulado de unidades do componente de condutor 15, preservando a direção de condutor 5 como zero.

## 6. Classificação epistemológica

**Demonstrado algebricamente:**
1. \(\operatorname{rank}\operatorname{Wh}(C_{15})=4\);
2. \(F(\zeta_3)=1\);
3. \(F(\zeta_5)=\zeta_5^3\), raiz da unidade;
4. a componente potencialmente não trivial está em condutor 15.

**Calculado numericamente:** o vetor logarítmico nas quatro embeddings reais do campo de condutor 15, com soma zero e valor não nulo.

**Em aberto:** uma base integral explícita de \(\operatorname{Wh}(C_{15})\), a matriz de regulador correspondente e as coordenadas inteiras de \([F]^{-1}\) nas três direções de condutor 15.

Não houve CI remota nesta etapa.

## 7. Referências

- W. Lück, *The Projective Class Group and the Whitehead Group*, Remark 5.19, para a fórmula do posto de \(\operatorname{Wh}(G)\) e a ausência de torção no caso cíclico: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/owsem.pdf.
- W. Lück, *A Basic Introduction to Surgery Theory*, Example 8.8, para \(\operatorname{rank}\operatorname{Wh}(G)=r(G)-q(G)\): https://webhomes.maths.ed.ac.uk/~v1ranick/books/surgery.pdf.
- Etapa AH.7.405, para a construção e o inverso integral de \(F_3^{(4)}\).
- Etapa AH.7.432, para a prova algébrica da ordem infinita.

## 8. Encadeamento editorial

Atualiza o capítulo 30: a classe residual não só tem ordem infinita, mas está concentrada no componente ciclotômico de condutor 15; o posto total do grupo de Whitehead é 4, dos quais três graus livres estão associados ao campo real de condutor 15 e um ao de condutor 5. As coordenadas integrais continuam explicitamente pendentes.


## Nota de precisão integral — auditoria de continuidade 31/12/2026

As avaliações \(F(\zeta_3)=1\) e \(F(\zeta_5)=\zeta_5^3\) mostram que as projeções da classe para os componentes racionais de condutores 3 e 5 são triviais após quociente por raízes da unidade. Isso não autoriza, sem uma decomposição integral certificada da ordem \(\mathbb Z[C_{15}]\), afirmar que a coordenada numa “direção integral de condutor 5” é zero em uma base integral arbitrária. A formulação segura é a trivialidade das projeções racionais nessas componentes; as coordenadas integrais dependem da colagem e permanecem em aberto.
