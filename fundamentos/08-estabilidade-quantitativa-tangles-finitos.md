# Estabilidade quantitativa de tangles finitos de arcos

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição demonstrada sob hipóteses de colares fixos, separação positiva entre componentes e cotas individuais de estabilidade.

## 1. Configuração

Seja \(B^3\) a bola fechada e sejam
\[
A=\bigcup_{i=1}^{n}a_i([0,L_i])
\]
uma união finita de arcos suaves próprios, dois a dois disjuntos. Cada
\[
a_i:[0,L_i]\longrightarrow B^3
\]
é parametrizado pelo comprimento de arco, tem extremos em pontos marcados distintos de \(\partial B^3\), encontra a fronteira apenas nesses extremos e possui colares fixos. Supomos que os colares de componentes diferentes sejam disjuntos.

Para cada componente, suponha
\[
\|a_i'(s)\|=1,\qquad \|a_i''(s)\|\leq\kappa_i.
\]
Defina
\[
\ell_i=
\begin{cases}
\min\{L_i,\pi/(6\kappa_i)\},&\kappa_i>0,\\
L_i,&\kappa_i=0.
\end{cases}
\]
Quando \(\ell_i<L_i\), ponha
\[
\sigma_i=
\min_{\substack{s,u\in[0,L_i]\\|s-u|\geq\ell_i}}
\|a_i(s)-a_i(u)\|>0.
\]
Quando \(\ell_i=L_i\), escreva \(\sigma_i=+\infty\), omitindo a condição posicional correspondente.

A separação entre componentes é
\[
\Delta=\min_{i\ne j}\operatorname{dist}(a_i([0,L_i]),a_j([0,L_j])).
\]
Para \(n\geq2\), a compacidade e a disjunção dos arcos implicam \(\Delta>0\).

## 2. Proposição — estabilidade do tangle

**Proposição.** Para cada \(i\), seja \(b_i:[0,L_i]\to B^3\) uma perturbação suave que coincide com \(a_i\) nos colares fixos e satisfaz a condição de interioridade. Suponha:
\[
\sup_s\|b_i(s)-a_i(s)\|<\frac{\sigma_i}{4}
\quad\text{quando }\sigma_i<+\infty,
\tag{I}
\]
\[
\sup_s\|b_i'(s)-a_i'(s)\|<\frac14,
\tag{II}
\]
e, para todas as componentes,
\[
\sup_{i,s}\|b_i(s)-a_i(s)\|<\frac{\Delta}{2}.
\tag{III}
\]
Então, para todo \(t\in[0,1]\), a família
\[
a_{i,t}(s)=(1-t)a_i(s)+tb_i(s)
\]
é uma união de \(n\) arcos próprios, suaves e dois a dois disjuntos. Além disso, existe uma isotopia ambiente
\[
H_t:B^3\to B^3
\]
que fixa pontualmente \(\partial B^3\) e leva o tangle inicial ao final:
\[
H_1(A)=\bigcup_{i=1}^n b_i([0,L_i]).
\]
A isotopia ambiente pode ser escolhida estacionária nos colares fixos.

## 3. Demonstração

### 3.1 Cada componente permanece embutida

Fixe \(i\). As condições (I) e (II) são precisamente as cotas da proposição de estabilidade de um arco, aplicada a \(a_i,b_i\). Logo, para todo \(t\), cada \(a_{i,t}\) é um embedding próprio e regular. Em particular,
\[
\|a_{i,t}'(s)\|>\frac34.
\]

### 3.2 Componentes diferentes não se interceptam

Defina
\[
\varepsilon=\sup_{i,s}\|b_i(s)-a_i(s)\|.
\]
Pela condição (III), \(2\varepsilon<\Delta\). Para \(i\ne j\), quaisquer parâmetros \(s,u\), e todo \(t\), temos
\[
\begin{aligned}
\|a_{i,t}(s)-a_{j,t}(u)\|
&\geq \|a_i(s)-a_j(u)\|\\
&\quad-\|a_{i,t}(s)-a_i(s)\|
-\|a_{j,t}(u)-a_j(u)\|\\
&\geq\Delta-2\varepsilon>0.
\end{aligned}
\]
Portanto, componentes distintas permanecem disjuntas durante toda a deformação. Mais precisamente, a distância entre quaisquer duas componentes deformadas é pelo menos \(\Delta-2\varepsilon\).

### 3.3 Isotopia ambiente relativa à fronteira

A união dos subarcos centrais, obtidos removendo pequenas porções contidas nos colares fixos, é uma subvariedade compacta suave unidimensional, possivelmente desconexa, inteiramente contida no interior de \(B^3\). A família \(a_{i,t}\) define uma isotopia dessa união, estacionária em vizinhanças das extremidades de cada subarco central.

O teorema de extensão de isotopia para subvariedades compactas no interior (Hirsch, *Differential Topology*, Capítulo 8, §1, Teorema 1.3) estende essa isotopia a uma isotopia ambiente de suporte compacto. Como os campos de velocidade são nulos em vizinhanças dos extremos dos subarcos centrais, a extensão pode ser escolhida nula nos colares. Seu suporte fica afastado de \(\partial B^3\).

A isotopia ambiente resultante fixa toda a fronteira ponto a ponto, mantém os colares comuns e leva cada componente inicial à correspondente componente final. Assim, leva o tangle inicial ao tangle final. \(\square\)

## 4. Raio suficiente global

As condições podem ser resumidas por um limite uniforme para o deslocamento:
\[
\varepsilon<
\min\left\{
\frac{\Delta}{2},
\min_{i:\,\sigma_i<\infty}\frac{\sigma_i}{4}
\right\},
\]
além do controle tangencial
\[
\max_i\sup_s\|b_i'(s)-a_i'(s)\|<\frac14.
\]
Se o conjunto interno do mínimo for vazio, considera-se apenas \(\Delta/2\). Para \(n=1\), a condição envolvendo \(\Delta\) é omitida e recupera-se o resultado de um arco.

A cota é suficiente e conservadora. Não é ótima, não é um invariante topológico e depende da representação geométrica parametrizada escolhida.

## 5. O que o resultado controla

Sob as hipóteses, preserva-se a classe do tangle por isotopia ambiente relativa à fronteira. Consequentemente, preservam-se:
- o número de componentes;
- a incidência de cada arco nos pontos marcados da fronteira;
- a classe de isotopia relativa do sistema completo;
- a ausência de interseções espaciais entre componentes.

Não se preserva necessariamente:
- o número de cruzamentos de uma projeção escolhida;
- os ângulos projetados;
- o comprimento, a curvatura ou a energia;
- a configuração durante uma evolução física que permita contato, corte, reconexão ou movimento das extremidades fora das regras fixadas.

## 6. Limites e extensões

A proposição considera um número finito de arcos com extremos marcados distintos e colares fixos. Não cobre ainda:
1. componentes circulares junto com arcos;
2. componentes com pontos de fronteira compartilhados;
3. extremidades móveis;
4. contatos físicos e reconexões;
5. tangles localmente não triviais com condições de contorno diferentes;
6. limites uniformes quando o número de componentes cresce sem limite.

Para incluir círculos, a prova individual precisa usar uma versão de estabilidade para embeddings de \(S^1\); a estimativa entre componentes continua válida. Para pontos de fronteira compartilhados, a distância \(\Delta\) é zero e a demonstração não se aplica: será necessário um modelo de colares e incidências compatíveis.

## 7. Classificação do resultado

**Proposição demonstrada:** estabilidade de um tangle finito de arcos disjuntos sob perturbações parametrizadas que respeitam colares, cotas individuais de estabilidade e uma cota de deslocamento menor que metade da separação inicial entre componentes.

**Não afirmado:** que a condição seja necessária, ótima, ou expressável somente pelo reach de cada componente. A separação entre componentes é um dado independente e indispensável para este argumento.

## Referências

- M. W. Hirsch, *Differential Topology*, Graduate Texts in Mathematics 33, Springer-Verlag, 1976, Chapter 8, §1, Theorem 1.3 (extensão de isotopia para subvariedades compactas no interior).
- J. Cantarella, J. H. G. Fu, R. B. Kusner e J. M. Sullivan, “Ropelength criticality”, *Geometry & Topology* 18 (2014), 1973–2043, DOI: [10.2140/gt.2014.18.1973] (reach de curvas, incluindo componentes em arco).
- Fundamentos VI, “Raio geométrico explícito de estabilidade para arcos”, neste repositório (cotas individuais usadas na demonstração).
