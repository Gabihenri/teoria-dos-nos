# AH.7.569-C15 — tabela completa do produto cup em grau \((1,1)\) com coeficientes \(\mathbb F_2\)

**Data:** 01/01/2027

## Objetivo

A AH.568 identificou todos os produtos necessários para os quadrados e para \(x_1\smile x_2\), mas deixou explicitamente em aberto o produto entre as duas classes adicionais de \(H^1(M_1;\mathbb F_2)\). Esta etapa calcula a tabela bilinear completa
\[
H^1(M_i;\mathbb F_2)\otimes H^1(M_i;\mathbb F_2)
\longrightarrow H^2(M_i;\mathbb F_2)
\]
nas bases de caracteres de AH.7516 e nas bases de \(H^2\) de AH.567.

## 1. Bases e convenções

As bases de \(H^1(\mathbb F_2)\) são:
- M1: \((x_1,x_2,u_1,u_2)\), com \(u_1,u_2\) as duas classes que não levantam a coeficientes integrais;
- M2: \((x_1,x_2,u)\);
- M3: \((x_1,x_2,u)\).

As bases de \(H^2(\mathbb F_2)\) são as de AH.567, na ordem:
- M1: \(([b_3],[b_1],[b_0],[c_{13}],[c_{03}],[c_{01}])\);
- M2: \(([b_3],[c_{03}],[c_{02}+b_2],[c_{01}+b_2])\);
- M3: \(([b_3],[c_{03}],[c_{02}+c_{23}+b_2],[c_{01}+c_{13}+b_2])\).

## 2. Produto entre as classes adicionais de M1

O cálculo cochain-level e o pareamento completo de AH.568 dão
\[
\boxed{u_1\smile u_2=[c_{01}]\ne0.}
\]
A classe é não nula porque \([c_{01}]\) é um vetor de base de \(H^2(M_1;\mathbb F_2)\). A comutatividade graduada em característica dois dá \(u_2\smile u_1=u_1\smile u_2\).

Este é o produto que faltava na AH.7513. Ele acrescenta a última direção independente à imagem do mapa cup de M1.

## 3. Tabela completa em coordenadas

Cada entrada abaixo é o vetor de coordenadas do produto da classe da linha pela classe da coluna, na base AH.567.

### M1

\[
\begin{array}{c|cccc}
\smile&x_1&x_2&u_1&u_2\\\hline
x_1&0&b_3+b_1&b_0&b_1\\
x_2&b_3+b_1&0&c_{03}+c_{01}&b_1+c_{13}\\
u_1&b_0&c_{03}+c_{01}&b_0&c_{01}\\
u_2&b_1&b_1+c_{13}&c_{01}&b_1
\end{array}
\]

### M2

\[
\begin{array}{c|ccc}
\smile&x_1&x_2&u\\\hline
x_1&0&0&c_{03}\\
x_2&0&0&b_3\\
u&c_{03}&b_3&b_3
\end{array}
\]

### M3

\[
\begin{array}{c|ccc}
\smile&x_1&x_2&u\\\hline
x_1&0&0&b_3+c_{03}\\
x_2&0&0&c_{03}\\
u&b_3+c_{03}&c_{03}&b_3
\end{array}
\]

Os quadrados das classes integrais são nulos, em concordância com AH.472. Os quadrados das classes adicionais coincidem com os Bocksteins reduzidos calculados em AH.568.

## 4. Dimensão da imagem do mapa cup

O posto do subespaço gerado por todas as entradas das tabelas é:
\[
\dim\operatorname{im}(\smile)=
\begin{cases}
6,&M_1,\\
2,&M_2,\\
2,&M_3.
\end{cases}
\]
Assim, em M1 o produto cup de grau \((1,1)\) gera todo \(H^2(M_1;\mathbb F_2)\). Em M2/M3, a imagem é o subespaço bidimensional gerado por \([b_3]\) e \([c_{03}]\). As dimensões restantes de \(H^2\) não são geradas por produtos de classes de grau um.

## 5. Verificação e classificação

Verificador: \`verificadores/ah7569_c15_complete_mod2_h1_cup_table.py\`.

- **Verificado:** todas as entradas da tabela por avaliação em ciclos bar que geram \(H_2(-;\mathbb F_2)\).
- **Demonstrado:** \(u_1u_2=[c_{01}]\ne0\) em M1.
- **Verificado:** simetria das tabelas em característica dois, quadrados e postos 6/2/2.
- **Fechado:** o mapa completo \(H^1(\mathbb F_2)\otimes H^1(\mathbb F_2)\to H^2(\mathbb F_2)\).
- **Em aberto:** produtos cup de graus superiores e a estrutura multiplicativa integral além de \((1,1)\).
- **Fora do escopo:** \(\operatorname{Wh}(C_{15})\), ainda não resolvido.

## Homologação

**Homologada computacionalmente:** CI `53065582941`, job `164320701403`, concluída com `success` no commit `450193964c61eeb1a8b1dca1ddc10a432d80f749`. O log confirmou todas as entradas das tabelas, simetria, o produto (u_1u_2=[c_{01}]
e0), e os postos 6, 2 e 2 da imagem cup.
