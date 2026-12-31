# Etapa 583-CZ.3-AH.7.452-C15 — representantes de extensão para as classes de \(H^2\)

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7452_c15_h2_extensions.py\`

> **Escopo e desambiguação:** esta etapa continua exclusivamente o cálculo C15. Ela não altera os registros C21 e não afirma que as extensões abstratas construídas sejam grupos fundamentais de espaços lens ou grupos de autoequivalências.

## 1. Pergunta

A AH.7.451-C15 calculou
\[
H^2(G,L)\cong(\mathbb Z/2)^4,
\qquad G=\langle r,s\rangle\cong C_2\times C_2,
\quad L=\operatorname{Wh}(C_{15}),
\]
com \(\rho(r)=M\) e \(\rho(s)=I\). Pela interpretação clássica de \(H^2(G,L)\), suas classes classificam extensões de grupos
\[
1\longrightarrow L\longrightarrow E\longrightarrow G\longrightarrow1
\]
que induzem a ação prescrita de \(G\) em \(L\), consideradas equivalentes por isomorfismos que preservam núcleo e quociente. A pergunta desta etapa é tornar explícitos representantes dessas classes.

## 2. Apresentação por levantamentos

Escolhemos levantamentos \(R,S\in E\) dos geradores \(r,s\). Escrevemos a lei de conjugação e as relações:
\[
R\ell R^{-1}=M\ell,\qquad
S\ell S^{-1}=\ell\quad(\ell\in L),
\]
\[
R^2=A\in L,\qquad S^2=C\in L,\qquad
RSR^{-1}=B\,S,\quad B\in L.
\]
Usamos notação aditiva em \(L\). A associatividade e a compatibilidade com as ações impõem:
\[
(M-I)A=0,\qquad
(I+M)B=0,\qquad
(M-I)C=2B.
\]
A primeira condição diz que \(A\) é fixo pela ação de \(r\). A segunda decorre de conjugar duas vezes \(S\) por \(R\), já que \(r^2=1\) no quociente. A terceira decorre de comparar \(R S^2 R^{-1}\) com \((R S R^{-1})^2\).

## 3. Correspondência com os seis parâmetros de \(H^2\)

A parametrização da AH.7.451-C15 pode ser escrita:
\[
\begin{aligned}
A&=(0,0,c_3,c_4),\\
B&=(-m,-2n,m,3n),\\
C&=(m,2n,a_3,a_4),
\end{aligned}
\qquad m,n,a_3,a_4,c_3,c_4\in\mathbb Z.
\]
As três condições de compatibilidade acima são satisfeitas exatamente. Alterar os levantamentos \(R,S\) altera os parâmetros por
\[
(2u_1,\ u_2,\ 2u_3,\ 2u_4,\ 2(v_1+v_3),\ 3v_2+2v_4).
\]
Portanto as quatro paridades
\[
m\bmod2,\quad a_3\bmod2,\quad a_4\bmod2,\quad c_3\bmod2
\]
são invariantes da classe de extensão, e podem ser escolhidas independentemente. Isso recupera as quatro coordenadas de \((\mathbb Z/2)^4\).

## 4. Quatro representantes explícitos

Na ordem \((A,B,C)=(R^2,\text{parâmetro de conjugação},S^2)\), escolhemos os representantes:

| Classe | \(A\) | \(B\) | \(C\) | Paridade não nula |
|---|---|---|---|---|
| \(\varepsilon_m\) | \(0\) | \((-1,0,1,0)\) | \((1,0,0,0)\) | \(m\) |
| \(\varepsilon_3\) | \(0\) | \(0\) | \((0,0,1,0)\) | \(a_3\) |
| \(\varepsilon_4\) | \(0\) | \(0\) | \((0,0,0,1)\) | \(a_4\) |
| \(\varepsilon_c\) | \((0,0,1,0)\) | \(0\) | \(0\) | \(c_3\) |

Cada linha satisfaz as três identidades de compatibilidade. As quatro classes são independentes porque cada uma tem exatamente uma das quatro paridades geradoras igual a 1. Logo são representantes de uma base de \(H^2(G,L)\).

## 5. O que a realização significa — e o que não significa

**Demonstrado:** as quatro classes de \(H^2(G,L)\) possuem representantes explícitos como extensões abstratas de \(G\) por \(L\), com a ação fixada pela AH.7.449-C15. Não são apenas classes formais de um quociente de matrizes: cada uma determina dados de extensão compatíveis com uma apresentação por levantamentos.

**Não demonstrado:** que alguma dessas extensões seja o grupo de deck de um espaço, o grupo fundamental de uma variedade, ou que venha de uma família de autoequivalências de \(L(15,1)\). A classificação por \(H^2\) é algébrica; a realização topológica exige condições adicionais, incluindo uma ação geométrica e um espaço que realize a extensão.

A classe da torção geométrica estudada na AH.7.450-C15 permanece trivial em \(H^1\). A construção de extensões em \(H^2\) não altera esse fato nem cria novas torções de Whitehead de mapas.

## 6. Verificação exata

O verificador \`verificadores/ah7452_c15_h2_extensions.py\` confirma, por aritmética inteira:
1. \((M-I)A=0\);
2. \((I+M)B=0\);
3. \((M-I)C=2B\);
4. as condições para a família geral de seis parâmetros;
5. a independência das quatro paridades que sobrevivem às mudanças de levantamentos.

A verificação é algébrica e reproduzível. Não substitui uma construção geométrica de espaços.

Não se faz alegação de originalidade ou prioridade.
