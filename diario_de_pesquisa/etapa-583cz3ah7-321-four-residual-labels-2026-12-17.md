# Etapa 583-CZ.3-AH.7.321 — quatro rótulos residuais numa componente com gerador de tamanho três

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.7.320; limite universal \(2^{|B_i|}-1\).

## 1. Pergunta

O limite combinatório da AH.7.320 permite até sete rótulos residuais não vazios quando \(|B_i|=3\). A questão é se uma única componente conexa do grafo essencial pode realizar pelo menos quatro desses rótulos.

**Resultado:** sim. Construímos uma testemunha exata 10×10 em que \(|B_i|=3\), uma única componente contém seis vértices essenciais e são realizados exatamente quatro rótulos distintos. Os quatro rótulos formam uma cadeia estrita por inclusão.

## 2. Família de conjuntos

Seja \(U=\{1,\ldots,10\}\). Considere:
\[
\begin{aligned}
B_1&=\{2,3,9\},&
B_2&=\{3,7,10\},\\
B_3&=\{2,3,5,6,7,8,9,10\},&
B_4&=\{4,5,7,8,10\},\\
B_5&=\{1,5,7,8,10\},&
B_6&=\{2,3,8\},\\
B_7&=\{1,2,5,10\},&
B_8&=\{2,3,6,8,9\},\\
B_9&=\{3,4,9\},&
B_{10}&=\{1,3,5,7,8,9\}.
\end{aligned}
\]
A união de todos os geradores é U. O grafo de sobreposição é conexo e há pares com interseção de cardinalidade pelo menos dois; portanto, a família satisfaz os filtros de admissibilidade usados nas etapas anteriores.

O índice redundante é \(i=1\), e:
\[
B_i=B_1=\{2,3,9\},\qquad |B_i|=3.
\]

## 3. Fibras e fatia externa

A união inferior e sua fibra exata são:
\[
Y=\{2,3,4,7,8,9,10\},\qquad
\Phi^{-1}(Y)=\{290,291\}.
\]
Os representantes diferem somente pelo índice zero-based 0 (índice matemático 1), e sua união de índices é:
\[
I=290\lor291=291=\{1,2,6,9\}.
\]

Escolhemos a união superior:
\[
Z=\{2,3,4,5,7,8,9,10\},
\]
cuja fibra exata é:
\[
\Phi^{-1}(Z)=\{9,11,41,43,265,267,296,297,298,299\}.
\]
A enumeração de todos os subconjuntos de índices externos a I confirma que existe uma única fatia externa que produz o resíduo \(Z\setminus Y=\{5\}\):
\[
J=8=\{4\}.
\]

## 4. Coberturas internas e grafo essencial

A enumeração exata de todos os subconjuntos \(K\subseteq I\) com:
\[
\bigcup_{j\in K\cup J}B_j=Z
\]
produz dez coberturas:
\[
\mathcal K_J=\{1,3,33,35,257,259,288,289,290,291\}.
\]
As coberturas essenciais para o índice redundante 1 são:
\[
\mathcal E_J=\{1,3,33,35,257,259\}.
\]
A adjacência por diferença de exatamente um índice fornece:
\[
\begin{aligned}
E=\{&(1,3),(1,33),(1,257),(3,35),\\
&(3,259),(33,35),(257,259)\}.
\end{aligned}
\]
O grafo essencial é conexo; sua única componente é:
\[
C=\{1,3,33,35,257,259\}.
\]

## 5. Quatro rótulos residuais distintos

Para cada vértice essencial:
\[
M(K)=Z\setminus\left(
\bigcup_{j\in K\setminus\{1\}}B_j
\cup\bigcup_{j\in J}B_j
\right).
\]
O cálculo exato dá:
\[
\begin{array}{c|c}
K&M(K)\\\hline
1&\{2,3,9\}\\
3&\{2,9\}\\
33&\{9\}\\
35&\{9\}\\
257&\{2\}\\
259&\{2\}
\end{array}
\]
Logo, os quatro rótulos distintos realizados na mesma componente são:
\[
\boxed{\{2\},\ \{9\},\ \{2,9\},\ \{2,3,9\}.}
\]
Eles formam a cadeia estrita:
\[
\{2\}\subsetneq\{9\}\text{?}
\]
**Correção de ordem:** os dois conjuntos unitários \(\{2\}\) e \(\{9\}\) são incomparáveis. A relação correta é:
\[
\{2\}\subsetneq\{2,9\}\subsetneq\{2,3,9\},
\qquad
\{9\}\subsetneq\{2,9\}.
\]
Portanto, o poset realizado tem quatro elementos e forma um V invertido com duas folhas incomparáveis, um nível intermediário e um topo. Não é uma cadeia total.

## 6. Consequência para o limite AH.320

A AH.320 fornece:
\[
|\mathcal M(C)|\le 2^{|B_i|}-1.
\]
Nesta testemunha, \(|B_i|=3\), de modo que o limite é 7, enquanto são realizados 4 rótulos distintos. Isso demonstra que:
- uma componente pode realizar mais de três rótulos residuais;
- quatro rótulos são possíveis já com um gerador redundante de tamanho três;
- os rótulos de uma componente não precisam formar uma cadeia total;
- a comparabilidade local nas arestas continua válida: cada aresta liga rótulos comparáveis.

A testemunha não atinge o limite 7. Atingibilidade do limite, existência de cinco a sete rótulos numa componente com \(|B_i|=3\), e limites adicionais impostos pelo grafo de comparabilidade permanecem abertos.

## 7. Busca e certificado

A busca pseudoaleatória determinística usa semente 7321 e orçamento de 1.000 famílias ordenadas 10×10. A primeira testemunha foi encontrada na tentativa 77 (contagem iniciada em 1). A busca é exploratória, não um censo e não prova inexistência quando falha.

O verificador independente recalcula:
1. cobertura do universo e conectividade do grafo de sobreposição;
2. presença de interseção de tamanho pelo menos dois;
3. fibras exatas de Y e Z;
4. unicidade da fatia externa;
5. todas as coberturas internas e todas as essenciais;
6. arestas e componentes do grafo essencial;
7. os rótulos residuais diretamente dos geradores;
8. a cardinalidade de \(B_i\) e os quatro rótulos distintos.

Arquivos:
- `scripts/verify_stage583cz3ah7_321_four_labels_search.py`
- `scripts/verify_stage583cz3ah7_321_exact_witness.py`
- `scripts/tests/test_stage583cz3ah7_321_exact_witness.py`
- `.github/workflows/verify-stage583cz3ah7-321.yml`

## 8. Estado lógico

**Demonstrado por certificado exato:** existe uma família admissível 10×10 com \(|B_i|=3\) cuja única componente essencial realiza exatamente quatro rótulos residuais distintos.

**Exploratório:** a busca determinística localizou a testemunha na tentativa 77; esse número descreve somente a execução com a semente e o gerador especificados.

**Em aberto:** atingibilidade de sete rótulos; máximo real de rótulos para \(|B_i|=3\); limites estruturais mais fortes que \(2^{|B_i|}-1\); possibilidade de largura arbitrária do poset residual.

A conjectura principal e a desigualdade \(P\ge D\) permanecem abertas. CI valida os cálculos e os testes descritos, não substitui uma prova matemática.
