# Invariância do determinante de Seifert sob operações elementares

## 1. Objetivo e escopo

Este documento fecha uma lacuna algébrica da introdução ao polinômio de Alexander: mostra por que as operações matriciais que aparecem na equivalência-S de matrizes de Seifert preservam
\[
D_V(t)=\det(V-tV^T)
\]
a menos de unidades \(\pm t^n\).

Há duas afirmações logicamente distintas:

1. **Álgebra:** congruências unimodulares e ampliações elementares preservam (D_V) até uma unidade.
2. **Topologia:** matrizes de Seifert de nós isotópicos são equivalentes-S.

A primeira é demonstrada aqui por determinantes. A segunda é o teorema topológico clássico de equivalência-S; sua prova completa exige analisar isotopias de superfícies de Seifert e não será substituída por uma identidade matricial.

## 2. Mudança integral de base

Se (P\in GL_n(\mathbb Z)), a mudança de base transforma
\[
V' = P^T V P.
\]
Então
\[
V'-tV'^T=P^T(V-tV^T)P
\]
e, portanto,
\[
D_{V'}(t)=\det(P)^2D_V(t)=D_V(t),
\]
pois \(\det(P)=\pm1\).

Logo, a escolha de uma base integral de (H_1(F;\mathbb Z)) não altera o determinante.

## 3. Uma ampliação elementar

Considere a matriz ampliada
\[
V'=
\begin{pmatrix}
V & a & 0\\
b^T & c & 1\\
0^T & 0 & 0
\end{pmatrix},
\]
onde (V) é (n\times n), (a,b\in\mathbb Z^n) e (c\in\mathbb Z).

Escreva (B=V-tV^T). Então
\[
V'-tV'^T=
\begin{pmatrix}
B & a-tb & 0\\
b^T-ta^T & c(1-t) & 1\\
0^T & -t & 0
\end{pmatrix}.
\]
Expandindo o determinante pela última linha, o único elemento não nulo dessa linha é (-t), na penúltima coluna. O menor correspondente é bloco triangular:
\[
\begin{pmatrix}
B&0\\
b^T-ta^T&1
\end{pmatrix},
\]
cujo determinante é (det(B)). O sinal do cofator cancela o sinal negativo do elemento, e obtemos
\[
\boxed{D_{V'}(t)=tD_V(t).}
\]
Como (t) é uma unidade em \(\mathbb Z[t,t^{-1}]\), a classe do polinômio não muda.

A ampliação elementar conjugada/transposta produz a mesma conclusão até uma unidade \(\pm t^k\). Reduções são as operações inversas e, portanto, também preservam a classe.

## 4. Consequência algébrica

Se duas matrizes estão ligadas por uma sequência finita de:
- congruências por matrizes unimodulares;
- ampliações elementares;
- reduções elementares inversas,

então
\[
D_{V'}(t)=\pm t^kD_V(t)
\]
para algum inteiro (k).

Isso prova a invariância do determinante sob equivalência-S, uma vez que se tenha estabelecido que as matrizes de Seifert do mesmo nó são equivalentes-S.

## 5. Onde entra o teorema topológico

O teorema clássico de equivalência-S afirma que matrizes de Seifert de superfícies de Seifert de nós isotópicos estão relacionadas por mudanças integrais de base e ampliações/reduções elementares. A direção algébrica acima mostra então que o polinômio é um invariante do nó.

Não se deve inverter a lógica: a identidade dos determinantes, isoladamente, não prova o teorema topológico de equivalência-S. A demonstração topológica será estudada separadamente por meio de:
1. isotopia entre superfícies de Seifert;
2. adição/remoção de alças ou bandas que alteram o gênero;
3. efeito dessas modificações na base de homologia e na matriz de Seifert.

## 6. Checagens de consistência

- Em (t=1), (V-tV^T=V-V^T), que representa a forma de interseção algébrica da superfície. Para uma superfície de Seifert de um nó, essa forma é unimodular simplética; em particular, seu determinante é 1.
- Para uma matriz de Seifert de dimensão (2g), o grau de (D_V(t)) é no máximo (2g).
- A substituição (t\mapsto t^{-1}) relaciona o determinante à transposta:
\[
D_V(t^{-1})=\det(V-t^{-1}V^T)
=t^{-2g}\det(tV-V^T).
\]
Como (2g) é par, o fator de sinal desaparece; a relação com (D_V(t)) é compatível com a simetria do polinômio normalizado. A prova da simetria também pode ser obtida da estrutura simplética e da equivalência-S.

## 7. Estatuto lógico

**Demonstrado neste documento:** invariância do determinante sob congruência unimodular e sob a ampliação em bloco explicitada; preservação até unidade sob sequências dessas operações.

**Teorema clássico utilizado, ainda não provado aqui:** equivalência-S das matrizes de Seifert associadas ao mesmo nó.

**Pendente:** formalizar a prova topológica de equivalência-S e auditar as convenções de sinais/normalização em bibliografia primária ou texto padrão. Não há alegação de novidade.
