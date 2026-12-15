# Etapa 167 — Auditoria do mapa de fronteira entre os charts de Purcell e MSY — 14/12/2026

## 1. Objetivo

Construir ou determinar se é possível construir, a partir das fontes publicadas, um homeomorfismo marcado entre o chart do tangle racional de slope \(2/5\) em Morimoto–Sakuma–Yokota (MSY) e o pillowcase \(NW,NE,SW,SE\) usado por Purcell. O objetivo não é apenas identificar os tangles abstratos, mas transportar endpoints, emparelhamento complementar e involução.

## 2. Dados efetivamente publicados por MSY

Em §2, Figura 2.1(b), MSY representa um tangle racional de slope \(\beta/\alpha\), e o caso em foco é \(2/5\). O texto diz explicitamente que, se esquecermos o chart na fronteira, um tangle racional é apenas um tangle trivial de dois fios; a Figura 2.1(c) mostra esse tangle trivial e um arco \(\tau\), chamado core.

O ponto lógico é importante: MSY distingue o tangle racional com chart de fronteira do tangle trivial obtido ao esquecer esse chart. A Figura 2.1(c) não pode ser usada para recuperar os rótulos dos quatro endpoints, porque o chart que os distinguiria foi deliberadamente esquecido.

Na mesma seção, MSY define \(g\) como a rotação de \(\pi\) em torno do eixo vertical do tangle e, no Lema 2.4, para \(\beta\) par, afirma que \(g\) preserva cada componente de \(t\), que \(t\cap\operatorname{Fix}(g)=\{v_1,v_2\}\), e que o quociente com o arco fixo adicionado tem slope \((\beta/2)/\alpha\). Para \(2/5\), o slope quociente é \(1/5\).

Esses dados especificam a ação no interior do tangle e seu efeito sobre o slope do quociente. Eles não fornecem, por si sós, uma tabela dos quatro endpoints do chart MSY nem a matriz de mudança de coordenadas no pillowcase.

## 3. Dados efetivamente publicados por Purcell

Purcell, §10.1, define o pillowcase com endpoints \(NW,NE,SW,SE\). A construção dos tangles racionais começa com os pares \(NE\leftrightarrow SE\) e \(NW\leftrightarrow SW\) quando a profundidade da fração contínua é par; os cruzamentos são então introduzidos por homeomorfismos explicitados na construção.

As Definições 10.5 e 10.6 fixam:
\[
\operatorname{num}(T):
\quad NW\leftrightarrow NE,\quad SW\leftrightarrow SE,
\]
\[
\operatorname{denom}(T):
\quad NW\leftrightarrow SW,\quad NE\leftrightarrow SE,
\]
e definem um 2-bridge link como o fechamento denominador de um tangle racional.

A fração
\[
[0,2,2]=\frac25
\]
leva ao diagrama \(K[2,2]\), que é o diagrama de quatro cruzamentos do figure-eight. Assim, \(P_v\) é o emparelhamento denominador no chart de Purcell. Isso é um resultado naquele chart, não uma identificação automática do chart de MSY.

## 4. Por que a igualdade de slope não fornece o mapa marcado

A classificação de Conway/Purcell associa classes de tangles racionais a \(\mathbb Q\cup\{\infty\}\). Ela permite reconhecer o tipo racional quando a convenção de slope foi fixada. Porém, para a questão atual precisamos de mais dados:

1. uma identificação dos quatro pontos da fronteira;
2. uma orientação da esfera de quatro furos;
3. uma escolha dos dois geradores de inclinação (ou, equivalentemente, da base de homologia no double cover);
4. a ação de \(g\) nessa mesma marcação.

Uma igualdade numérica de slopes, sem declarar como os charts são identificados, não escolhe uma bijeção dos quatro endpoints. As simetrias do pillowcase podem permutar os três emparelhamentos perfeitos. Por isso, não é válido concluir que \(P_v^{\mathrm{MSY}}\) é a imagem literal de \(P_v^{\mathrm{Purcell}}\) apenas porque ambos os tangles são chamados \(2/5\).

## 5. O que pode ser afirmado agora

- **Purcell:** o fechamento denominador do tangle \([0,2,2]=2/5\) é \(K[2,2]\), o figure-eight; o emparelhamento é \(P_v\).
- **MSY:** o tangle tem slope \(2/5\); a meia-volta \(g\) preserva os dois fios e o quociente descrito no Lema 2.4 tem slope \(1/5\).
- **Compatibilidade de tipos:** as duas fontes tratam do tangle racional de slope \(2/5\) e do figure-eight no contexto 2-bridge.
- **Não demonstrado:** uma bijeção marcada entre os quatro endpoints MSY e \(NW,NE,SW,SE\) que preserve a convenção de slope e transporte \(g\) para a meia-volta considerada no chart de Purcell.
- **Não demonstrado:** a identificação do emparelhamento complementar MSY com \(P_v\), nem a extensão global da involução ao fechamento.
- **Não demonstrado:** a correspondência com \(H\) ou \(G\) no modelo SnapPy \(m004\).

## 6. Correção de escopo da Etapa 166

A conclusão da Etapa 166 deve ser lida estritamente no chart de Purcell: \(P_v\) é o fechamento denominador ali definido e produz o 2-bridge figure-eight. A compatibilidade geométrica com uma meia-volta que troca os dois arcos é uma construção no modelo padrão desse chart.

Não se deve transferir essa conclusão ao chart MSY sem a conjugação marcada. A Etapa 166 já registrava essa lacuna, mas esta etapa a torna explícita e impede que a expressão “fechamento \(P_v\) do tangle MSY” seja usada como se estivesse provada.

## 7. Caminho matemático para fechar a lacuna

O próximo avanço deve produzir dados concretos, não apenas comparar desenhos:

1. Fixar no pillowcase MSY uma base \((\mu,\lambda)\) para o double cover toroidal da esfera de quatro furos.
2. Extrair da construção do slope \(2/5\) a curva primitiva correspondente a \(2\mu+5\lambda\), ou a convenção equivalente, deixando explícito qual vetor representa o slope.
3. Calcular a ação da meia-volta vertical \(g\) nessa base e nos quatro pontos de ramificação.
4. Construir uma matriz \(A\in GL(2,\mathbb Z)\) que transporte a base MSY à base de Purcell; verificar \(A\) sobre o vetor de slope e sobre a involução.
5. Só então transportar os endpoints e identificar qual dos três emparelhamentos é o tangle complementar do fechamento \(S(5,2)\).

Se a fonte não fornece dados suficientes para determinar \(A\), será necessário reconstruir o chart diretamente a partir do diagrama original ou de uma descrição coordenada equivalente. Não escolheremos a matriz por conveniência.

## 8. Estado da investigação

A lacuna está agora localizada: não é a classificação abstrata do tangle racional nem o cálculo local do quociente \(1/5\), mas a mudança de coordenadas marcada da fronteira de quatro punctures e a conjugação da involução nessa mudança.

O puncture especial \(*\) de KWZ permanece uma questão separada. Mesmo após identificar os quatro endpoints e a involução, ainda será necessário transportar a marcação específica de \(*\) usada na parametrização de KWZ.

## 9. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, §2, Figura 2.1(b)–(c), Lema 2.4, pp. 670–673. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- J. S. Purcell, *Hyperbolic Knot Theory*, §10.1, Definições 10.2–10.7 e Lema 10.8, pp. 196–198. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.2.2.
- Diário de pesquisa, Etapas 163–166.
