# Reach de arcos: caracterização exata e relação com a separação \(\sigma\)

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** resultado bibliográfico estabelecido e comparação conceitual; nenhuma equivalência entre \(\sigma\) e reach é afirmada.

## 1. Resultado central da literatura

A referência principal é:

J. Cantarella, J. H. G. Fu, R. B. Kusner e J. M. Sullivan, “Ropelength criticality”, *Geometry & Topology* 18 (2014), 1973–2043, DOI 10.2140/gt.2014.18.1973.

O artigo trabalha com curvas \(C^1\) que são subvariedades compactas unidimensionais com fronteira embutidas em \(\mathbb R^3\). Cada componente pode ser um círculo ou um arco. Portanto, a teoria não exige que o fio seja fechado.

Para um ponto interior \(x\) de uma curva \(L\), o cone tangente \(T_xL\) é a reta tangente. Em um extremo de arco, \(T_xL\) é a semirreta tangente apontando para dentro da curva. O cone normal é
\[
N_xL=\{p\in\mathbb R^3:
\langle p-x,q-x\rangle\leq0
\text{ para todo }q\in T_xL\}.
\]
No interior, esse cone é o plano normal; no extremo, é um semiespaço fechado.

O artigo demonstra (Lema 2.2) que o reach pode ser caracterizado pela primeira ocorrência de um ponto equidistante de dois pontos distintos da curva, com o centro pertencendo ao cone normal de um deles.

## 2. Fórmula com correção de extremidade

Para \(x\ne y\in L\), considere o círculo que passa por \(x,y\) e é tangente à curva em \(x\). Seja \(r(x,y)\) seu raio, com a convenção de raio infinito quando o círculo degenera em reta.

Quando \(x\) é um extremo, define-se \(r^*(x,y)\) usando o menor círculo no plano determinado pela tangente em \(x\) e pelo ponto \(y\), cujo centro pertença ao cone normal \(N_xL\). Se \(y\in N_xL\), esse círculo especial tem diâmetro \(xy\). Para \(x\) interior, \(r^*(x,y)=r(x,y)\).

A fórmula demonstrada no Corolário 2.5 é
\[
\boxed{
\operatorname{reach}(L)=
\inf_{\substack{x,y\in L\\x\ne y}}r^*(x,y).
}
\]
Equivalentemente,
\[
\operatorname{reach}(L)=
\min\left\{
\inf_{x\ne y}r(x,y),\
\inf_{\substack{x\in\partial L\\y\ne x}}r^*(x,y)
\right\}.
\]
A segunda parcela é a correção de extremidade. Ela não pode ser descartada para arcos.

O Lema 2.6 mostra ainda que, em ponto onde existe curvatura,
\[
\lim_{y\to x}r(x,y)=\frac1{|\kappa(x)|}.
\]
Assim, a fórmula incorpora tanto a obstrução local de curvatura quanto a obstrução não local por pares de pontos.

## 3. Por que reach não é simplesmente \(\sigma/2\)

Na nossa construção,
\[
\sigma(\ell_0)=
\min_{|s-u|\geq\ell_0}\|a(s)-a(u)\|
\]
é um mínimo de distâncias entre pares selecionados pela diferença dos parâmetros.

Já o reach é um ínfimo de raios de círculos tangentes, com a condição de cone normal e a correção de extremidade. Essas definições selecionam pares geométricos diferentes.

Em particular, um par que realiza o mínimo de \(\sigma\) pode estar na fronteira do conjunto de restrição \(|s-u|\geq\ell_0\). Nesse caso, não precisa ser um par crítico da função distância. Portanto, não se pode concluir que sua distância seja pelo menos \(2\,\operatorname{reach}(L)\).

A relação correta neste estágio é:
- reach controla o raio de injetividade da vizinhança métrica e inclui curvatura e autoproximidade crítica;
- \(\sigma(\ell_0)\) controla a distância entre os pares afastados escolhidos pela nossa prova de estabilidade;
- ambos são positivos para um arco suave próprio embutido nas hipóteses consideradas, mas não são a mesma quantidade.

Não foi demonstrada uma desigualdade universal que substitua \(\sigma(\ell_0)\) por uma expressão apenas em função do reach.

## 4. Reformulação possível do raio de estabilidade

A demonstração anterior usa duas escalas independentes:
\[
\sup_s\|b(s)-a(s)\|<\frac{\sigma(\ell_0)}4,
\qquad
\sup_s\|b'(s)-a'(s)\|<\frac14.
\]

O resultado de reach sugere uma estratégia alternativa, ainda em aberto: construir uma isotopia por projeção tubular ou por campos vetoriais normais, em vez de usar exclusivamente a interpolação linear. Se o arco possui reach \(\rho>0\), sua vizinhança métrica de raio menor que \(\rho\) admite projeção métrica única sobre o arco. Contudo, para arcos com extremidades, essa vizinhança contém regiões de extremidade cuja geometria é governada pelos cones normais; não se pode tratá-la como um tubo normal cilíndrico uniforme sem hipóteses adicionais.

Uma possível proposição a investigar é: perturbações que sejam gráficos normais suficientemente pequenos sobre \(L\), com compatibilidade nos extremos, podem ser conectadas por isotopia dentro de uma vizinhança tubular controlada por \(\rho\). A formulação exata precisa especificar regularidade, comportamento nos extremos e se o deslocamento é normal ou apenas próximo em Hausdorff.

## 5. Consequência científica

A aplicação de reach a arcos já existe na literatura citada. Logo, não é novidade deste projeto dizer que o reach contempla fios abertos.

O problema específico que permanece interessante é comparar:
1. estabilidade de embeddings sob perturbações parametrizadas \(C^1\);
2. estabilidade de imagens geométricas sob perturbações controladas por reach;
3. estabilidade relativa quando as extremidades e os colares obedecem condições distintas;
4. extensão simultânea a várias componentes de um tangle, incluindo distância entre componentes.

A próxima etapa deve procurar uma condição quantitativa de perturbação expressa por reach que seja suficiente para isotopia relativa, ou demonstrar por contraexemplo que uma hipótese adicional é indispensável.

## 6. Fonte primária

Cantarella, J.; Fu, J. H. G.; Kusner, R. B.; Sullivan, J. M. “Ropelength criticality”. *Geometry & Topology* 18 (2014), 1973–2043. DOI: [10.2140/gt.2014.18.1973](https://doi.org/10.2140/gt.2014.18.1973).

Trechos relevantes: Seção 2, definição de curvas com fronteira e cones tangentes/normais; Lema 2.2; Corolário 2.5; Lema 2.6. O PDF da editora está disponível em https://msp.org/gt/2014/18-4/gt-v18-n4-p03-s.pdf.
