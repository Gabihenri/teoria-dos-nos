# Polinômio de Alexander: definição por matriz de Seifert e primeiros cálculos

## 1. Escopo

Este texto inicia o estudo do polinômio de Alexander para nós orientados. A primeira formulação será a partir de uma superfície de Seifert e de sua matriz de enlace. A extensão a enlaces com várias componentes e a comparação entre versões de uma ou várias variáveis ficam para etapas posteriores.

Não se deve confundir o polinômio de Alexander de um nó com o número de enlace de duas componentes: são invariantes distintos, com domínios e capacidades discriminantes diferentes.

## 2. Superfície de Seifert e matriz

Seja (K\subset S^3\) um nó orientado. Uma superfície de Seifert (F\) é uma superfície compacta, conexa e orientável cuja borda é (K\). Escolha uma base
\[
[a_1],\ldots,[a_{2g}]\quad\text{de }H_1(F;\mathbb Z),
\]
onde (g) é o gênero de (F).

Para cada ciclo (a_i), denote por (a_i^+\) um deslocamento ligeiramente acima de F na direção normal positiva. A matriz de Seifert é
\[
V_{ij}=\operatorname{lk}(a_i^+,a_j).
\]
A convenção de índices e o sentido da normal podem trocar (V-tV^T) por uma forma equivalente; isso não altera o polinômio normalizado como classe de equivalência.

Define-se
\[
\Delta_K(t)=\det(V-tV^T),
\]
considerado a menos de multiplicação por uma unidade de \(\mathbb Z[t,t^{-1}]\), isto é, por \(\pm t^n\). Com a normalização simétrica usual, escolhe-se o representante que satisfaz
\[
\Delta_K(t)=\Delta_K(t^{-1}),\qquad \Delta_K(1)=1.
\]
Para nós, essa normalização existe.

## 3. Por que a definição não depende da superfície escolhida

O resultado de invariância é algébrico-topológico: superfícies de Seifert e bases diferentes produzem matrizes relacionadas por operações que preservam o determinante até unidades de \(\mathbb Z[t,t^{-1}]\). Mudanças de base conjugam a matriz por operações unimodulares; estabilizações de Seifert correspondem a adições de blocos que alteram o determinante apenas por uma unidade.

Este documento registra o mecanismo e a fórmula, mas não pretende substituir uma prova completa do teorema de invariância. A demonstração detalhada das transformações de matrizes será uma etapa própria.

## 4. Nó trivial

O nó trivial admite uma superfície de Seifert que é um disco. Nesse caso, (H_1(F;\mathbb Z)=0), a matriz de Seifert tem dimensão zero e o determinante da matriz vazia é, por convenção, 1. Portanto,
\[
\boxed{\Delta_U(t)=1.}
\]

## 5. Tréfoil: cálculo-modelo

Uma matriz de Seifert possível para uma orientação do tréfoil é
\[
V=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
Logo,
\[
V-tV^T=
\begin{pmatrix}
1-t&t\\
-1&1-t
\end{pmatrix}
\]
e
\[
\det(V-tV^T)=(1-t)^2+t=t^2-t+1.
\]
Assim, na normalização simétrica,
\[
\boxed{\Delta_{3_1}(t)=t^{-1}-1+t}
\]
ou, multiplicando por (t), o representante (t^2-t+1). A classe módulo \(\pm t^n\) é o objeto invariante.

Como (1\ne t^2-t+1), o tréfoil não é o nó trivial. Isso fornece um detector que distingue nós que o número de enlace não se aplica a distinguir (o número de enlace é definido para pares de componentes).

## 6. Propriedades que serão demonstradas

Para todo nó orientado:
1. \(\Delta_K(t)\) é bem definido a menos de \(\pm t^n\).
2. É simétrico: \(\Delta_K(t)\doteq\Delta_K(t^{-1})\).
3. \(\Delta_K(1)=1\).
4. Se K é o nó trivial, \(\Delta_K(t)=1\).
5. Se \(\Delta_K(t)\ne1\), K não é trivial; a recíproca não vale em geral, pois existem nós não triviais com polinômio de Alexander igual a 1.

O símbolo \(\doteq\) indica igualdade a menos de unidade.

## 7. Limitações e cautelas

- O polinômio de Alexander é um invariante, não uma classificação completa de nós.
- Igualdade de polinômios não implica isotopia.
- A fórmula por matriz de Seifert aqui está formulada para nós; para enlaces com várias componentes, é preciso tratar com cuidado as versões multivariáveis e suas normalizações.
- O cálculo do determinante não prova, sozinho, a independência da escolha de F; isso depende do teorema algébrico de invariância.
- A matriz apresentada é um dado de cálculo para o tréfoil e será submetida a verificação independente na etapa computacional seguinte.

## 8. Bibliografia-base a consolidar

A etapa bibliográfica deverá conferir enunciados, convenções e provas em textos clássicos de teoria dos nós, incluindo uma referência padrão de introdução à teoria algébrica dos nós e uma fonte específica para matrizes de Seifert e o módulo de Alexander. Nenhuma alegação de originalidade é feita.

## 9. Estatuto

**Clássico:** definição por matriz de Seifert, normalização, exemplos do nó trivial e do tréfoil.  
**Derivado aqui:** cálculo explícito do determinante a partir da matriz indicada.  
**Pendente:** prova completa de invariância sob mudanças de superfície de Seifert; auditoria bibliográfica com referências precisas; extensão a enlaces e comparação com outros invariantes.
