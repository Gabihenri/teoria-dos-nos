# Raio geométrico explícito de estabilidade para arcos

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição quantitativa para a preservação de embeddings e isotopia de arcos; a extensão ambiente relativa à fronteira permanece condicionada à auditoria específica indicada ao final.

## 1. Parametrização e hipóteses

Seja \(a:[0,L]\to\operatorname{int}(B^3)\cup\{p_-,p_+\}\) um arco suave próprio, parametrizado pelo comprimento de arco:
\[
\|a'(s)\|=1,\qquad 0\leq s\leq L.
\]
Suponha que a curvatura esteja limitada:
\[
\|a''(s)\|\leq\kappa
\]
para todo \(s\). A curva encontra a fronteira apenas nos extremos e possui colares fixados. As perturbações \(b\) coincidem com \(a\) nesses colares e têm interior contido em \(\operatorname{int}(B^3)\).

Defina
\[
\ell_0=
\begin{cases}
\min\{L,\pi/(6\kappa)\},&\kappa>0,\\
L,&\kappa=0.
\end{cases}
\]
Se \(\ell_0<L\), defina a separação global
\[
\sigma(\ell_0)=
\min_{\substack{s,u\in[0,L]\\|s-u|\geq\ell_0}}
\|a(s)-a(u)\|>0.
\]
A positividade decorre da injetividade de \(a\) e da compacidade do conjunto de pares. Se \(\ell_0=L\), todos os pares distintos são tratados pelo argumento local e não é necessário um parâmetro global; nesse caso, escrevemos \(\sigma=+\infty\).

## 2. Proposição — cota explícita suficiente

**Proposição.** Seja \(b:[0,L]\to B^3\) uma curva suave que respeita os colares e a condição de interioridade acima. Se as duas desigualdades dimensionais separadas
\[
\sup_s\|b(s)-a(s)\|<\frac{\sigma(\ell_0)}4,
\qquad
\sup_s\|b'(s)-a'(s)\|<\frac14
\]
forem satisfeitas, com a primeira omitida quando \(\sigma=+\infty\), então a interpolação
\[
a_t=(1-t)a+tb,\qquad 0\leq t\leq1,
\]
é uma família de embeddings próprios. Portanto, \(a\) e \(b\) são isotópicos como arcos, estacionariamente nos colares.

As duas cotas são mantidas separadas porque têm unidades distintas: a primeira é um comprimento e a segunda é adimensional na parametrização por comprimento de arco. Se for desejada uma única condição, pode-se definir a norma normalizada
\[
\|b-a\|_{*,a}:=
\max\left\{
\frac{4\sup_s\|b(s)-a(s)\|}{\sigma(\ell_0)},
4\sup_s\|b'(s)-a'(s)\|
\right\}
\]
quando \(\sigma<\infty\); para \(\sigma=+\infty\), conserva-se apenas o segundo termo. A exigência \(\|b-a\|_{*,a}<1\) equivale às cotas anteriores. As constantes são suficientes, não ótimas.

## 3. Demonstração

### 3.1 Pares de parâmetros próximos

Considere \(s<u\) com \(u-s\leq\ell_0\). Como \(\|a''\|\leq\kappa\), a variação angular da tangente em um intervalo de comprimento no máximo \(\ell_0\) é limitada por
\[
\angle(a'(r),a'(s))\leq\kappa|r-s|\leq\pi/6
\]
quando \(\kappa>0\). Para \(\kappa=0\), a tangente é constante.

Escreva \(T_s=a'(s)\), que é unitário. Para todo \(r\in[s,u]\),
\[
T_s\cdot a'(r)\geq\cos(\pi/6)=\frac{\sqrt3}{2}.
\]
Além disso,
\[
\|a_t'(r)-a'(r)\|
=t\|b'(r)-a'(r)\|<\varepsilon_* \leq\frac14.
\]
Logo,
\[
T_s\cdot a_t'(r)>
\frac{\sqrt3}{2}-\frac14>0.
\]
Integrando,
\[
T_s\cdot(a_t(u)-a_t(s))
=\int_s^u T_s\cdot a_t'(r)\,dr>0.
\]
Assim, \(a_t(u)\ne a_t(s)\). Isso exclui autointerseções entre parâmetros cuja distância paramétrica seja no máximo \(\ell_0\).

### 3.2 Pares de parâmetros afastados

Se \(|s-u|\geq\ell_0\), então
\[
\|a(s)-a(u)\|\geq\sigma(\ell_0).
\]
Por outro lado,
\[
\|a_t(s)-a(s)\|
=t\|b(s)-a(s)\|<\varepsilon_*,
\]
e analogamente para \(u\). Portanto,
\[
\begin{aligned}
\|a_t(s)-a_t(u)\|
&\geq\|a(s)-a(u)\|\\
&\quad-\|a_t(s)-a(s)\|-\|a_t(u)-a(u)\|\\
&>\sigma(\ell_0)-2\varepsilon_*\\
&\geq \frac{\sigma(\ell_0)}2>0.
\end{aligned}
\]
Não há identificação de parâmetros afastados.

### 3.3 Regularidade e conclusão

Para todo \(r,t\),
\[
\|a_t'(r)\|\geq\|a'(r)\|-\|a_t'(r)-a'(r)\|
>1-\frac14=\frac34.
\]
Logo, \(a_t\) é regular. As duas etapas anteriores mostram que é injetiva. Como \([0,L]\) é compacto e \(B^3\) é Hausdorff, cada \(a_t\) é um embedding.

A família é estacionária nos colares, pois \(a=b\) neles. A condição de interioridade, junto à convexidade de \(B^3\), mantém os pontos interiores da interpolação no interior. Portanto, obtivemos uma isotopia de arcos próprios. \(\square\)

## 4. Interpretação e dependência geométrica

A cota suficiente depende de duas escalas:

- **Escala local:** \(\ell_0\), controlada pela curvatura máxima. Ela garante que trechos curtos não possam voltar sobre si durante a interpolação.
- **Escala global:** \(\sigma(\ell_0)\), que mede a distância mínima entre pontos cujos parâmetros estão suficientemente afastados.

A expressão
\[
\varepsilon_*=\min\{1/4,\sigma(\ell_0)/4\}
\]
é uma cota conservadora na parametrização por comprimento de arco. Não é um invariante topológico e não é afirmada como raio ótimo.

A separação \(\sigma\) é relacionada ao conceito de *thickness/reach*, mas não deve ser identificada automaticamente com o alcance tubular: o alcance também envolve o comportamento focal/local da curva e a injetividade da aplicação normal.

## 5. O que foi demonstrado e o que permanece pendente

**Demonstrado nesta proposição:** a interpolação linear permanece uma família de embeddings próprios sob a cota apresentada, respeitadas as condições de colar e interioridade.

**Não concluído apenas por esta demonstração:** que a isotopia de arcos se estende a uma isotopia ambiente de \(B^3\) que fixa toda a fronteira ponto a ponto. Para essa conclusão é necessário aplicar uma versão do teorema de extensão de isotopia para subvariedades próprias/neat, relativa ao colar e à fronteira. A versão exata e suas hipóteses serão verificadas antes de promover a conclusão ambiente a teorema estabelecido.

Também não se obtém:
- limite universal independente do arco;
- limite de cruzamentos de uma projeção;
- limite máximo de emaranhamento físico;
- estabilidade quando as pontas se movem, quando há contato, corte ou reconexão.

## 6. Próxima etapa

1. Verificar uma formulação publicada do teorema de extensão de isotopia para arcos próprios com fronteira e colar fixos.
2. Comparar \(\sigma(\ell_0)\) com estimativas via alcance tubular e espessura.
3. Construir exemplos em que a cota se degrada quando a curva aproxima dois trechos não adjacentes.
4. Formular a versão PL com distância entre arestas e ângulos de vértices.
5. Estender a análise a uma união finita de arcos (tangle), incluindo a separação entre componentes.

## 7. Referência de base para a extensão de isotopia

M. W. Hirsch, *Differential Topology*, Graduate Texts in Mathematics 33, Springer, 1976, Chapter 8, §1, especialmente o teorema de extensão de isotopia. A formulação específica para subvariedades próprias com fronteira fixa/colar deve ser identificada e conferida diretamente; a citação geral não substitui essa verificação.


## 8. Auditoria conceitual: reach e thickness

Para uma curva fechada suave, a espessura (*thickness*) é o raio do maior tubo normal embutido. A literatura a relaciona ao menor entre o raio mínimo de curvatura e metade da menor distância autocrítica (*doubly-critical self-distance*). Equivalentemente, a espessura coincide com o alcance (*reach*) da curva como subconjunto do espaço euclidiano. Essa formulação não autoriza substituir automaticamente a separação \(\sigma(\ell_0)\) por \(2\,\mathrm{reach}\): \(\sigma\) é um mínimo sobre pares definidos por distância no parâmetro, enquanto o alcance é caracterizado por unicidade da projeção métrica e inclui condições de extremidade para arcos.

Para arcos, há uma referência especialmente relevante: Cantarella, Fu, Kusner e Sullivan tratam curvas compactas \(C^1\) que podem ter componentes em arco, definem cones tangentes/normais nos extremos e obtêm uma caracterização do alcance por raios de círculos tangentes, incluindo um termo especial de extremidade. Portanto, a teoria existente contempla arcos, mas a geometria dos extremos não pode ser ignorada.

**Consequência para este projeto:** a hipótese de colares fixos é uma condição de contorno mais rígida do que a simples existência de um arco. Antes de identificar o nosso raio de estabilidade com o reach/thickness, será necessário comparar:
1. o conjunto de pares usados em \(\sigma(\ell_0)\);
2. os pares críticos do alcance;
3. o termo de extremidade associado aos cones normais;
4. a classe de perturbações que preserva os colares.

### Referências

- J. Cantarella, J. H. G. Fu, R. B. Kusner e J. M. Sullivan, “Ropelength criticality”, *Geometry & Topology* 18 (2014), 1973–2043. DOI: [10.2140/gt.2014.18.1973](https://doi.org/10.2140/gt.2014.18.1973). A seção 2 define reach para curvas com componentes arco e apresenta a caracterização por cones normais e raios de círculos tangentes.
- J. Cantarella, X. F. Faber e C. A. Mullikin, “Upper bounds for ropelength as a function of crossing number”. A seção 2 expõe a fórmula de thickness em termos de curvatura e distância autocrítica, e sua relação com reach.
- F. Federer, “Curvature measures”, *Transactions of the American Mathematical Society* 93 (1959), 418–491. DOI: [10.1090/S0002-9947-1959-011_FEATURE](https://doi.org/10.1090/S0002-9947-1959-0110078-1). Referência fundadora para conjuntos de alcance positivo; os dados bibliográficos/DOI devem ser conferidos antes da versão final.


## 9. Corolário — extensão ambiente quando os colares são fixos

A ressalva da Seção 5 pode ser resolvida sob as hipóteses já adotadas na proposição: a perturbação coincide com o arco original em colares dos dois extremos.

**Corolário.** Nas hipóteses da Proposição da Seção 2, suponha que \(a\) e \(b\) coincidam em vizinhanças dos extremos (os colares fixos). Então existe uma isotopia ambiente
\[
H_t:B^3\longrightarrow B^3,\qquad H_0=\operatorname{id}_{B^3},
\]
tal que
\[
H_t|_{\partial B^3}=\operatorname{id}_{\partial B^3}
\quad\text{e}\quad
H_1(a([0,L]))=b([0,L]).
\]
A isotopia pode ser escolhida com suporte afastado dos colares fixos.

**Demonstração.** A Seção 3 já construiu a isotopia de embeddings próprias
\[
a_t(s)=(1-t)a(s)+tb(s).
\]
Como \(a=b\) nos colares dos extremos, \(a_t=a\) nessas vizinhanças para todo \(t\).

Escolha \(\delta>0\) de modo que \(a_t\) seja estacionária em \([0,\delta]\cup[L-\delta,L]\). Considere o subarco compacto central
\[
V=a([\delta/2,L-\delta/2]).
\]
Ele está contido no interior de \(B^3\), e a restrição de \(a_t\) a esse subarco é uma isotopia suave de embeddings cujo traço permanece em \(\operatorname{int}(B^3)\).

Pelo teorema de extensão de isotopia de Hirsch (*Differential Topology*, Capítulo 8, §1, Teorema 1.3), uma isotopia de um subvariedade compacta cujo traço permanece no interior estende-se a uma isotopia ambiente com suporte compacto. Na construção do teorema, o campo vetorial ambiente estende o campo de velocidade ao longo do subarco. Como a velocidade é nula em vizinhanças das extremidades de \(V\), a extensão pode ser escolhida nula nessas vizinhanças; seu suporte fica no interior e afastado dos colares fixos.

A isotopia ambiente resultante é a identidade perto de \(\partial B^3\), leva o trecho central inicial ao trecho central final e deixa os colares comuns fixos. Portanto leva o arco inteiro \(a([0,L])\) a \(b([0,L])\) e fixa pontualmente toda a fronteira de \(B^3\). \(\square\)

**Precisão da conclusão.** O corolário não afirma que qualquer isotopia de arcos com extremos na fronteira admite extensão relativa. A extensão foi obtida porque a isotopia é estacionária em colares, permitindo reduzi-la a um subarco compacto inteiramente interior. Se os colares se moverem, ou se apenas os dois pontos extremos forem fixos sem controle local, será necessário outro enunciado relativo e uma nova verificação.

### Referência para a extensão

M. W. Hirsch, *Differential Topology*, Graduate Texts in Mathematics 33, Springer-Verlag, 1976, Capítulo 8, §1, Teorema 1.3, p. 180. O teorema afirma que uma isotopia de um subvariedade compacta que permanece no interior de uma variedade ambiente estende-se a uma difeotopia de suporte compacto. Texto consultado: [cópia digital do livro](https://virtualmath1.stanford.edu/~ralph/math215b/Hirsch.pdf), linhas correspondentes ao Teorema 1.3.
