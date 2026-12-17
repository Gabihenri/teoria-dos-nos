# Etapa 583-CZ.3-AH.7.322 — cinco rótulos residuais numa componente com gerador de tamanho três

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.7.320 (limite (2^{|B_i|}-1)) e AH.7.321 (quatro rótulos).

## 1. Resultado

**Encontrada e certificada uma testemunha com cinco rótulos residuais distintos numa única componente conexa**, mantendo (|B_i|=3). A construção tem dez geradores e seis vértices essenciais. A busca determinística, com semente 7322 e orçamento de 1.000 famílias, encontrou a primeira testemunha na tentativa 820.

Isso melhora a testemunha AH.7.321 (quatro rótulos), mas não prova que cinco seja o máximo.

## 2. Família explícita

Seja (U=\{1,\ldots,10\}). A família é:
\[
\begin{aligned}
B_1&=\{1,2,3,4,8,9\},&
B_2&=\{1,2,8\},\\
B_3&=\{8,9,10\},&
B_4&=\{3,4,7\},\\
B_5&=\{1,5,6,7,8,10\},&
B_6&=\{2,4,5,6\},\\
B_7&=\{1,5,6,8,10\},&
B_8&=\{3,9,10\},\\
B_9&=\{2,6,9\},&
B_{10}&=\{4,6,8\}.
\end{aligned}
\]
A união dos dez geradores é (U). O grafo de sobreposição dos geradores é conexo e contém interseção de cardinalidade pelo menos dois. O gerador redundante é (B_3=\{8,9,10\}), com cardinalidade três.

## 3. Fibras inferior e superior

A união inferior é:
\[
Y=\{2,3,4,6,8,9,10\},\qquad
\Phi^{-1}(Y)=\{896,900\}.
\]
Os representantes diferem pelo índice zero-based 2 (índice matemático 3), e:
\[
I=896\lor900=900=\{3,8,9,10\}.
\]

A união superior é:
\[
Z=\{2,3,4,5,6,7,8,9,10\},
\]
com fibra exata:
\[
\Phi^{-1}(Z)=\{44,172,300,428,556,680,684,812,936,940\}.
\]
A diferença é (Z\setminus Y=\{5,7\}). A enumeração de todos os subconjuntos externos a (I) mostra que a única fatia externa com esse resíduo é:
\[
J=40=\{4,6\}.
\]

## 4. Coberturas e componente essencial

A enumeração exata de todos os (K\subseteq I) que satisfazem
\[
\bigcup_{j\in K\cup J}B_j=Z
\]
produz:
\[
\mathcal K_J=\{4,132,260,388,516,640,644,772,896,900\}.
\]
As coberturas essenciais para o índice redundante 3 são:
\[
\mathcal E_J=\{4,132,260,388,516,772\}.
\]
O grafo de adjacência por diferença de exatamente um índice tem arestas:
\[
\begin{aligned}
E=\{&(4,132),(4,260),(4,516),(132,388),\\
&(260,388),(260,772),(516,772)\}.
\end{aligned}
\]
Ele é conexo; portanto, a única componente é:
\[
C=\{4,132,260,388,516,772\}.
\]

## 5. Cinco rótulos residuais

Para cada vértice essencial:
\[
M(K)=Z\setminus\left(
\bigcup_{j\in K\setminus\{3\}}B_j
\cup\bigcup_{j\in J}B_j
\right).
\]
O cálculo direto dá:
\[
\begin{array}{c|c}
K&M(K)\\\hline
4&\{8,9,10\}\\
132&\{8\}\\
260&\{8,10\}\\
388&\{8\}\\
516&\{9,10\}\\
772&\{10\}
\end{array}
\]
Assim, os cinco rótulos distintos realizados na mesma componente são:
\[
\boxed{
\{8\},\ \{10\},\ \{8,10\},\ \{9,10\},\ \{8,9,10\}.
}
\]
Há duas folhas unitárias incomparáveis, e também os rótulos intermediários \(\{8,10\}\) e \(\{9,10\}\) são incomparáveis. O rótulo máximo contém todos os outros. A estrutura não é uma cadeia.

Em cada aresta do grafo essencial, os rótulos nas extremidades são comparáveis por inclusão, conforme o lema local da AH.317. O verificador confere essa propriedade aresta a aresta.

## 6. Consequência matemática

Para (|B_i|=3), o limite universal da AH.320 é:
\[
|\mathcal M(C)|\le 2^3-1=7.
\]
A AH.322 prova que o limite não pode ser reduzido para quatro: há uma componente com cinco rótulos distintos. O máximo permanece entre cinco e sete:
\[
5\leq \max |\mathcal M(C)|\leq7.
\]
A construção não decide se seis ou sete são possíveis. A busca limitada tampouco prova sua impossibilidade.

## 7. Busca e certificado

A busca determinística usa semente 7322, 1.000 famílias ordenadas de dez subconjuntos não vazios de (U), e encontrou a testemunha na tentativa 820. É evidência exploratória, não prova de maximalidade.

O verificador independente enumera os 1.024 subconjuntos de índices e confere:
1. cobertura do universo e conectividade do grafo de sobreposição;
2. gerador redundante de cardinalidade três;
3. fibras exatas de (Y) e (Z);
4. unicidade da fatia externa;
5. todas as coberturas e todas as coberturas essenciais;
6. arestas e conectividade da componente;
7. cinco rótulos não vazios, distintos e contidos em (B_3);
8. comparabilidade dos rótulos em cada aresta.

Arquivos:
- `scripts/verify_stage583cz3ah7_322_five_labels_search.py`
- `scripts/verify_stage583cz3ah7_322_exact_witness.py`
- `scripts/tests/test_stage583cz3ah7_322_exact_witness.py`
- `.github/workflows/verify-stage583cz3ah7-322.yml`

## 8. Estado lógico

**Demonstrado por certificado exato:** existe uma família admissível 10×10, com (|B_3|=3), cuja única componente essencial contém cinco rótulos residuais distintos.

**Exploratório:** a busca com semente 7322 encontrou a testemunha na tentativa 820.

**Em aberto:** existência de seis ou sete rótulos na mesma componente; caracterização dos posets de inclusão realizáveis; eventual limite mais forte que sete; classificação de testemunhas mínimas.

A conjectura principal e a desigualdade (P\geq D) continuam abertas. A aprovação da CI valida os cálculos codificados e os testes, não substitui uma demonstração geral.
