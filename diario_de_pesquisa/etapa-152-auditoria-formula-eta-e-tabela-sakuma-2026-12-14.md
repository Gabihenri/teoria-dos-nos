# Etapa 152 — Auditoria da fórmula de eta e da tabela de Sakuma — 14/12/2026

## 1. Objetivo e correção de rumo

A Etapa 151 propôs calcular os polinômios \(\eta\) das duas inversões fortes do figure-eight a partir das curvas \(\theta(4_1,H)\) e \(\theta(4_1,F^2H)\). Antes de construir essas projeções, auditamos integralmente o procedimento da Seção 2 de Sakuma e comparamos a fórmula explícita da Proposição 2.3 com a atribuição dos polinômios no apêndice.

A auditoria encontrou uma incompatibilidade algébrica de sinal entre essas duas partes do texto, para os parâmetros que a Proposição 3.6 associa ao figure-eight. A incompatibilidade é detectável no coeficiente de \(t^3\), que não pode ser alterado pelo termo corretivo \(r(t)\), de grau no máximo dois. Por isso, não é seguro usar a tabela como calibrador da fórmula, nem usar a fórmula como se a atribuição da tabela estivesse automaticamente validada.

Esta etapa não atribui \(H\) a \(h_1\) ou \(h_2\). Registra a inconsistência e estabelece a ordem correta de trabalho.

## 2. Definição topológica do invariante

Sakuma considera uma vizinhança tubular equivariante \(N\) do nó e uma longitude preferida \(l\subset\partial N\), escolhida de modo que \(h(l)\cap l=\varnothing\). No quociente \(p:S^3\to S^3/h\cong S^3\), define:
\[
O=p(\operatorname{Fix}(h)),\qquad L=p(l).
\]
O enlace \(L(K,h)=O\cup L\) tem dois componentes e número de ligação zero. O polinômio é:
\[
\eta_{(K,h)}(t)=
\sum_{i\in\mathbb Z}
\operatorname{lk}(\widetilde L,t^i\widetilde L)t^i,
\]
onde \(\widetilde L\) é uma elevação de \(L\) ao recobrimento cíclico infinito do exterior de \(O\).

Logo, \(\eta\) é um invariante da classe de equivalência orientada do par \((K,h)\), não uma função apenas do conjunto de quatro pontos fixos no toro cusp.

## 3. O algoritmo diagramático de Sakuma

A Seção 2 apresenta seis passos:

1. Desenhar uma projeção da curva \(\theta(K,h)=p(\operatorname{Fix}(h))\cup p(K)\), com \(O\) como reta vertical e os dois vértices da \(\theta\)-curva no topo e na base.
2. Construir a região pseudo-fundamental do recobrimento cíclico de \(E(O)\).
3. Orientar e indexar os arcos: o arco superior recebe índice zero e orientação para baixo; os índices seguintes são propagados pela regra direita/esquerda do artigo.
4. Para cada cruzamento \(P\), calcular \(d_P=\operatorname{index}(\alpha)-\operatorname{index}(\beta)\) e o sinal \(\varepsilon_P\), conforme a passagem do arco inferior em relação ao superior.
5. Formar \(\widetilde\eta=\sum_P\varepsilon_Px_{d_P}\).
6. Substituir \(x_i=t^{i-1}-2t^i+t^{i+1}\) e aplicar a correção final descrita na página 182.

O método exige a projeção completa da \(\theta\)-curva e a informação de sobre/por baixo em cada cruzamento. A lista de pontos fixos periféricos e a ação simplicial sobre o link cusp não fornecem esses dados.

## 4. Substituição independente na Proposição 2.3

Para \(I_1(\alpha_1,\ldots,\alpha_n;c_1,\ldots,c_n)\), Sakuma escreve:
\[
c_i=2c'_i+\delta_i,\quad \delta_i\in\{0,1\},\qquad
\varepsilon_i=\prod_{j=1}^{i}(-1)^{\delta_j},
\]
e:
\[
\eta(t)=-
\sum_{i=1}^{n}\left\{
c'_iD\!\left(\sum_{j=1}^{i}\varepsilon_j\alpha_j\right)
+\delta_iW\!\left(\varepsilon_i\sum_{j=1}^{i}\varepsilon_j\alpha_j\right)
\right\}+r(t),
\]
com:
\[
D(a)=x_{-a}+x_a,\qquad
W(a)=
\begin{cases}
\sum_{k=1}^{a}D(k),&a\geq1,\\
0,&a=0,-1,\\
-\sum_{k=1}^{|a|-1}D(k),&a\leq-2.
\end{cases}
\]
O texto afirma que \(r(t)\) tem grau no máximo dois.

### 4.1 Parâmetros do primeiro modelo

A Proposição 3.6, aplicada a \(5/2=[2,2]\), fornece o primeiro modelo \(I_1(2;1)\). Substituindo \(\alpha_1=2\), \(c_1=1\):
\[
c'_1=0,\quad\delta_1=1,\quad\varepsilon_1=-1.
\]
Assim:
\[
\sum_{j=1}^{1}\varepsilon_j\alpha_j=-2,\qquad
\varepsilon_1\sum_{j=1}^{1}\varepsilon_j\alpha_j=2.
\]
Logo:
\[
\eta_{I_1(2;1)}(t)=-W(2)+r(t)
=-D(1)-D(2)+r(t).
\]
Como \(D(2)=x_{-2}+x_2\) e \(x_2=t-2t^2+t^3\), o coeficiente de \(t^3\) é:
\[
\boxed{[t^3]\eta_{I_1(2;1)}=-1.}
\]
O termo \(r(t)\), de grau no máximo dois, não pode alterar esse coeficiente.

### 4.2 Parâmetros do segundo modelo

A Proposição 3.6 fornece o segundo modelo \(I_1(-2;-1)\). Substituindo \(\alpha_1=-2\), \(c_1=-1\):
\[
c'_1=-1,\quad\delta_1=1,\quad\varepsilon_1=-1.
\]
Então:
\[
\sum_{j=1}^{1}\varepsilon_j\alpha_j=2,\qquad
\varepsilon_1\sum_{j=1}^{1}\varepsilon_j\alpha_j=-2.
\]
Portanto:
\[
\eta_{I_1(-2;-1)}(t)
=-\{-D(2)-D(1)\}+r(t)
=D(2)+D(1)+r(t),
\]
e:
\[
\boxed{[t^3]\eta_{I_1(-2;-1)}=+1.}
\]

## 5. Comparação com o apêndice

O apêndice de Sakuma registra para \(4_1\), na ordem:
\[
[2,-1,-1,1],\qquad[-2,1,1,-1].
\]
A nota imediatamente anterior à tabela declara que, quando \(q^2\not\equiv1\pmod p\), o primeiro polinômio corresponde ao modelo da primeira expressão da Proposição 3.6 e o segundo ao modelo da segunda expressão.

Na notação simétrica \([a_0,a_1,a_2,a_3]=a_0+\sum_{i=1}^{3}a_i(t^i+t^{-i})\), os coeficientes de \(t^3\) são:
\[
[t^3][2,-1,-1,1]=+1,\qquad
[t^3][-2,1,1,-1]=-1.
\]
Isso é o oposto do resultado da substituição direta na Proposição 2.3:
\[
\begin{array}{c|c|c}
\text{Modelo}&\text{Proposição 2.3: coef. de }t^3&
\text{Apêndice, atribuição declarada}\\\hline
I_1(2;1)&-1&+1\\
I_1(-2;-1)&+1&-1
\end{array}
\]

A diferença não pode ser absorvida por \(r(t)\), pois o texto limita seu grau a dois. Também não é explicada apenas por substituir \(t\) por \(t^{-1}\), uma vez que os polinômios são simétricos.

**Conclusão da auditoria:** existe uma incompatibilidade interna, objetiva e localizada, entre a fórmula da Proposição 2.3 e a atribuição dos polinômios no apêndice, sob a identificação literal dos parâmetros feita pela Proposição 3.6. Não concluímos se a origem é erro tipográfico, convenção de sinais não explicitada ou erro na nota da tabela. A fonte não oferece errata localizada nas buscas realizadas.

## 6. Consequência para a identificação de H e G

A Proposição 3.4(2) estabelece que as duas inversões inequivalentes de um nó anfiquiral com período dois têm polinômios \(\eta\) opostos. Isso confirma a oposição entre os dois valores da tabela, mas não resolve qual deles pertence à involução marcada \(H\).

A Etapa 151 permanece válida quanto à distinção combinatória:
\[
\operatorname{Fix}(H|T^2)=\{Q_0,Q_2,m_4,m_{11}\},
\]
\[
\operatorname{Fix}(G|T^2)=\{Q_1,Q_3,\mu_a,\mu_b\}.
\]
O que fica suspenso é a atribuição dos rótulos \(h_1,h_2\) por meio do polinômio \(\eta\).

Não se deve usar a tabela do apêndice para atribuir um sinal a \(H\) até que a discrepância seja resolvida por uma fonte independente ou pela reconstrução diagramática integral.

## 7. O que falta para executar o algoritmo geometricamente

Para cada involução, ainda precisamos construir:
- a projeção da \(\theta\)-curva com eixo fixo vertical;
- a identificação dos dois vértices da \(\theta\)-curva;
- a sequência de arcos no pseudo-domínio fundamental;
- a orientação e o índice de cada arco;
- a lista completa de cruzamentos com sobre/por baixo e sinal.

O eixo hiperbólico calculado na Etapa 150 e os pontos fixos do link não determinam, por si sós, uma projeção regular da \(\theta\)-curva. Para obtê-la, precisamos de um domínio fundamental geométrico do quociente da involução, ou de um diagrama de Sakuma com um homeomorfismo marcado que o identifique à triangulação \(m004\).

## 8. Resultados e classificação

- **Confirmado:** definição de \(\eta\) como invariante do enlace \(O\cup L\) no quociente.
- **Confirmado:** algoritmo de seis passos da Seção 2.
- **Verificado algebricamente:** a substituição literal de \(I_1(2;1)\) na Proposição 2.3 dá coeficiente \(t^3=-1\).
- **Verificado algebricamente:** a substituição literal de \(I_1(-2;-1)\) dá coeficiente \(t^3=+1\).
- **Verificado na tabela:** a atribuição declarada no apêndice dá os sinais opostos para esses modelos.
- **Lacuna bibliográfica:** não localizada errata ou explicação que reconcilie a fórmula e a atribuição.
- **Lacuna geométrica:** ainda não construído o diagrama marcado de \(\theta(4_1,H)\) ou \(\theta(4_1,G)\).
- **Não determinado:** se \(H=h_1\) ou \(h_2\).
- **Não determinado:** qual extremo do tangle quociente recebe o puncture especial \(*\).

## 9. Próxima etapa

A Etapa 153 deve auditar as convenções das Figuras 2.5 e 3.2, a definição de \(I_1\), a orientação dos half-twists e a nota do apêndice. O objetivo é decidir se a divergência vem de uma convenção de parâmetros ou de um erro editorial. Em paralelo, deve-se procurar uma realização marcada do quociente de \(m004\) que permita desenhar a \(\theta\)-curva sem inferir cruzamentos a partir do toro cusp.

Somente depois dessa auditoria será seguro retomar o cálculo de \(\eta\) para \(H\) e \(G\).

## 10. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196: Seção 2, Proposições 2.3, 3.4 e 3.6, Figuras 2.5 e 3.2, apêndice, tabela I. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 138–151.
