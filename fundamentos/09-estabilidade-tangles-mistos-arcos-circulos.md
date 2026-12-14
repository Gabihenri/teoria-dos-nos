# Estabilidade quantitativa de tangles mistos: arcos e círculos

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição demonstrada para componentes disjuntas, com arcos de colares fixos e círculos fechados; cotas explícitas suficientes.

## 1. Configuração

Seja \(B^3\) a bola fechada. Considere uma união finita
\[
T=\bigcup_{i=1}^{n}C_i
\]
de componentes suaves, dois a dois disjuntas, cada uma das quais é:
- um arco próprio \(a_i:[0,L_i]\to B^3\), com extremos marcados distintos na fronteira e colares fixos; ou
- um círculo parametrizado por comprimento de arco \(c_i:\mathbb R/L_i\mathbb Z\to\operatorname{int}(B^3)\).

Todos os colares dos arcos são disjuntos. Os círculos são compactos e inteiramente interiores. Cada componente é regular e injetiva no seu domínio (com a identificação periódica no círculo).

Defina a separação entre componentes:
\[
\Delta=\min_{i\ne j}\operatorname{dist}(C_i,C_j)>0
\]
quando \(n\ge2\).

## 2. Cotas individuais para círculos

Para um círculo \(c:\mathbb R/L\mathbb Z\to\mathbb R^3\), parametrizado por comprimento de arco, suponha
\[
\|c'(s)\|=1,\qquad \|c''(s)\|\le\kappa.
\]
A distância paramétrica circular é
\[
d_L(s,u)=\min\{|s-u|,L-|s-u|\},
\]
usando representantes cuja diferença absoluta não exceda \(L\).

Defina
\[
\ell=\min\left\{\frac L2,\frac{\pi}{6\kappa}\right\}
\]
se \(\kappa>0\), e \(\ell=L/2\) se \(\kappa=0\). Se \(\ell<L/2\), defina
\[
\sigma_c(\ell)=
\min_{d_L(s,u)\ge\ell}\|c(s)-c(u)\|>0.
\]
Se \(\ell=L/2\), escreva \(\sigma_c=+\infty\): todos os pares distintos são cobertos pelo argumento local, usando o menor dos dois arcos paramétricos.

Seja \(d:\mathbb R/L\mathbb Z\to\mathbb R^3\) outra parametrização periódica suave. Se
\[
\sup_s\|d(s)-c(s)\|<\frac{\sigma_c}{4}
\quad(\text{quando }\sigma_c<\infty),
\qquad
\sup_s\|d'(s)-c'(s)\|<\frac14,
\tag{C}
\]
então a interpolação \(c_t=(1-t)c+td\) permanece uma família de embeddings de círculos.

**Prova.** Para pares com \(d_L(s,u)\le\ell\), escolha o arco paramétrico mais curto entre eles e oriente a integração do ponto inicial \(v\) ao ponto final \(w\). A variação da tangente ao longo desse arco é no máximo \(\kappa\ell\le\pi/6\). Logo, com \(T=c'(v)\),
\[
T\cdot c'(r)\ge\cos(\pi/6)=\sqrt3/2.
\]
A cota derivativa em (C) implica
\[
T\cdot c_t'(r)>\sqrt3/2-1/4>0.
\]
Integrando ao longo do arco escolhido, \(c_t(v)\ne c_t(w)\). Para pares com \(d_L(s,u)\ge\ell\), quando essa classe não é vazia, a cota posicional fornece
\[
\|c_t(s)-c_t(u)\|>\sigma_c-2(\sigma_c/4)=\sigma_c/2>0.
\]
Além disso, \(\|c_t'\|>3/4\). Portanto \(c_t\) é regular e injetiva no círculo compacto, logo é embedding. \(\square\)

## 3. Proposição — estabilidade do tangle misto

Para cada componente arco, imponha as cotas individuais do resultado de estabilidade de arcos: deslocamento menor que \(\sigma_i/4\), quando \(\sigma_i<\infty\), e erro derivativo menor que \(1/4\). Para cada componente circular, imponha (C).

Sejam \(B_i\) as componentes finais, parametrizadas de forma compatível com as componentes iniciais, e suponha adicionalmente
\[
\varepsilon:=\max_i\sup_x\|b_i(x)-a_i(x)\|<\frac{\Delta}{2},
\tag{S}
\]
onde \(a_i,b_i\) denotam as parametrizações correspondentes (para círculos, parâmetros em \(\mathbb R/L_i\mathbb Z\)).

Então a interpolação componente a componente:
1. mantém cada arco próprio e cada círculo embutido;
2. mantém componentes distintas disjuntas;
3. define uma isotopia do tangle misto;
4. estende-se a uma isotopia ambiente de \(B^3\) que fixa pontualmente \(\partial B^3\).

Para \(n=1\), omite-se (S) e a condição com \(\Delta\).

## 4. Demonstração

A estabilidade individual de cada arco decorre da proposição quantitativa anterior. Para os círculos, aplica-se a demonstração da Seção 2.

Para componentes diferentes, a desigualdade triangular fornece, para quaisquer parâmetros e \(t\in[0,1]\),
\[
\operatorname{dist}(C_{i,t},C_{j,t})
\ge \operatorname{dist}(C_i,C_j)-2\varepsilon
\ge\Delta-2\varepsilon>0.
\]
Logo, nenhuma colisão entre componentes ocorre durante a interpolação.

Para obter a isotopia ambiente relativa à fronteira, em cada arco remova pequenos trechos situados nos colares fixos. A união dos subarcos centrais com todos os círculos é uma subvariedade compacta suave, possivelmente desconexa, inteiramente contida em \(\operatorname{int}(B^3)\). A isotopia é estacionária nas vizinhanças das extremidades dos subarcos centrais. O Teorema 1.3 de Hirsch, Capítulo 8, §1, estende essa isotopia a uma difeotopia de \(B^3\) com suporte compacto. Como o suporte está no interior, a difeotopia fixa toda a fronteira. Nos colares, a isotopia original é estacionária; portanto, a extensão pode ser tomada sem alterar esses trechos. Isso prova a afirmação. \(\square\)

## 5. Interpretação e limitações

A estabilidade do tangle misto depende de três controles:
- estabilidade interna de cada componente (curvatura local e separação de pontos afastados);
- separação global positiva \(\Delta\) entre componentes;
- condições de contorno estacionárias nos colares dos arcos.

A cota \(\varepsilon<\Delta/2\) é suficiente e conservadora. Não é necessária nem ótima. A proposição não abrange:
- arcos com extremos compartilhados;
- extremidades móveis;
- círculos que cruzem a fronteira;
- reconexões, cortes ou contatos físicos;
- componentes cuja distância inicial seja zero;
- tangles infinitos ou famílias sem separação uniforme.

A proposição tampouco identifica as cotas \(\sigma_i\) com reach. Para círculos, o reach pode fornecer outra descrição geométrica da espessura, mas a demonstração aqui usa explicitamente a parametrização e a separação de pares.

## 6. Classificação

**Proposição demonstrada:** estabilidade quantitativa de uma união finita de arcos próprios com colares fixos e círculos interiores, sob cotas individuais \(C^1\) e separação positiva entre componentes.

**Não afirmado:** otimalidade das constantes, necessidade das condições, ou novidade da extensão de isotopia para uniões finitas. A contribuição deste texto é a formulação quantitativa conjunta a partir das cotas individuais.

## Referências

- M. W. Hirsch, *Differential Topology*, Graduate Texts in Mathematics 33, Springer, 1976, Chapter 8, §1, Theorem 1.3, pp. 179–180: extensão de isotopia de subvariedade compacta cujo traço fica inteiramente no interior.
- J. Cantarella, J. H. G. Fu, R. B. Kusner e J. M. Sullivan, “Ropelength criticality”, *Geometry & Topology* 18 (2014), 1973–2043, DOI: [10.2140/gt.2014.18.1973](https://doi.org/10.2140/gt.2014.18.1973).
- Fundamentos VI e VIII deste repositório: cotas individuais para arcos e separação entre componentes.
