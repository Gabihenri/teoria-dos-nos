# Etapa 583-CZ.3-AH.7.300 — localização de C4 em torno de fibras duplas

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Objetivo

A AH.7.299 caracterizou uma fibra dupla como
\[
\Phi(S)=\Phi(S\cup\{i\})=Y,
\]
onde \(S\) é uma cobertura inclusion-minimal de \(Y\), e \(i\notin S\) é o único índice redundante para essa união.

Nesta etapa, classificamos a posição de pares \(C_4\) em relação a \(S\) e \(i\), e isolamos uma consequência estrutural quando o par \(C_4\) está inteiramente dentro de \(S\).

## 2. Lema: C4 dentro do cover mínimo força uma fibra grande na união total

**Proposição.** Seja \(\mathcal B=(B_1,\ldots,B_m)\) uma família de \(m\) geradores sobre um universo \(U\), com \(|U|=m\). Suponha que \(Y\) tenha uma fibra dupla exatamente
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\},
\]
e que existam \(a,b\in S\) com \(|B_a\cap B_b|\geq2\). Então a fibra da união total \(U\) tem pelo menos quatro elementos:
\[
\boxed{|\Phi^{-1}(U)|\geq4.}
\]

**Prova.**

Como a fibra de \(Y\) tem exatamente dois elementos, \(S\) é uma cobertura minimal de \(Y\): cada gerador \(B_j\), \(j\in S\), possui um elemento privado que não pertence a nenhum outro gerador de \(S\).

Escolha dois elementos distintos \(x_1,x_2\in B_a\cap B_b\). Como \(S\) é minimal, existem elementos privados \(p_a\in B_a\) e \(p_b\in B_b\). Eles são distintos entre si e não pertencem a \(B_a\cap B_b\). Cada um dos outros \(|S|-2\) geradores de \(S\) também possui um elemento privado, distinto de todos os anteriores. Portanto,
\[
|Y|\geq 2+2+(|S|-2)=|S|+2.
\]

Seja \(R=[m]\setminus(S\cup\{i\})\). Para cada \(j\in R\), necessariamente \(B_j\setminus Y\neq\varnothing\), pois, se \(B_j\subseteq Y\), a subfamília \(S\cup\{j\}\) seria uma terceira representação de \(Y\).

As partes externas
\[
C_j=B_j\setminus Y,\quad j\in R,
\]
cobrem \(U\setminus Y\). Além disso,
\[
|R|=m-|S|-1>m-|Y|=|U\setminus Y|.
\]
Uma cobertura de um conjunto finito por mais geradores do que elementos não pode ser inclusion-minimal: em uma cobertura minimal cada gerador tem um elemento privado distinto. Logo existe \(j\in R\) tal que
\[
C_j\subseteq\bigcup_{k\in R\setminus\{j\}}C_k.
\]

Consequentemente, tanto \(S\cup R\) quanto \(S\cup(R\setminus\{j\})\) têm união \(U\). Como \(B_i\subseteq Y\), também se pode acrescentar \(i\) a cada uma dessas duas subfamílias sem alterar a união. Obtemos quatro subfamílias distintas:
\[
S\cup R,\quad
S\cup(R\setminus\{j\}),\quad
S\cup R\cup\{i\},\quad
S\cup(R\setminus\{j\})\cup\{i\}.
\]
Todas têm união \(U\). Portanto \(|\Phi^{-1}(U)|\geq4\). \(\square\)

**Consequência para a energia.** Uma fibra superior de tamanho pelo menos quatro contribui pelo menos
\[
(n_U-1)(n_U-3)\geq3
\]
para \(P\). Assim, cada fibra dupla cujo cover mínimo contém um par \(C_4\) força a existência de uma fibra grande na união total. Isso é uma implicação estrutural provada, mas ainda não fornece, por si só, uma contagem injetiva entre todas as fibras duplas e a contribuição \(P\): várias fibras duplas podem apontar para a mesma fibra da união total.

## 3. Censo ordenado 4×4: onde está o C4?

Foram enumeradas as \(15^4=50.625\) famílias ordenadas de quatro geradores não vazios no universo de quatro elementos. Entre elas, 30.613 são conectadas, cobridoras e têm \(C_4\). Nessas famílias, contamos 26.640 incidências de fibras duplas.

Classificamos cada par \(C_4\) em relação à fibra dupla \((S,i)\):

| Localização do par C4 | Incidências |
|---|---:|
| Um elemento em \(S\), outro externo a \(S\cup\{i\}\) | 27.648 |
| Ambos externos a \(S\cup\{i\}\) | 17.136 |
| Um elemento é \(i\), o outro pertence a \(S\) | 9.072 |
| Um elemento é \(i\), o outro é externo | 4.608 |
| Ambos dentro de \(S\) | **0** |

As incidências contam pares \(C_4\) repetidos quando associados a fibras duplas diferentes; não são famílias distintas.

A ausência de \(C_4\) inteiramente dentro de \(S\) em 4×4 também decorre do lema: isso exigiria \(|Y|\geq|S|+2\), enquanto os índices externos restantes precisariam contribuir com elementos fora de \(Y\). Com apenas quatro elementos no universo, as condições são incompatíveis.

## 4. Testemunha explícita 6×6

A família de máscaras
\[
(B_1,\ldots,B_6)=(7,11,16,1,49,49)
\]
representa:
\[
\begin{aligned}
B_1&=\{1,2,3\},&B_2&=\{1,2,4\},&B_3&=\{5\},\\
B_4&=\{1\},&B_5&=\{1,5,6\},&B_6&=\{1,5,6\}.
\end{aligned}
\]

Ela é conectada e cobradora, e \(B_1\cap B_2=\{1,2\}\) é um par \(C_4\). Para
\[
Y=\{1,2,3,4,5\},
\]
a fibra é exatamente
\[
\Phi^{-1}(Y)=\{\{1,2,3\},\{1,2,3,4\}\}.
\]
O cover mínimo \(S=\{1,2,3\}\) contém o par \(C_4\), e \(B_4\subseteq Y\) é o gerador redundante.

A fibra da união total \(U=\{1,\ldots,6\}\) tem 12 representantes, confirmando a proposição com margem. Nesta família:
\[
\mu=15,\quad D=6,\quad P=396,\quad P-D=390.
\]
A família é uma testemunha estrutural, não um caso extremal.

## 5. Arquivos de verificação

- \`scripts/verify_stage583cz3ah7_300_c4_double_fibre_structure.py\`
- \`scripts/tests/test_stage583cz3ah7_300_c4_double_fibre_structure.py\`
- \`.github/workflows/verify-stage583cz3ah7-300.yml\`

O verificador refaz o censo ordenado 4×4, classifica as incidências \(C_4\) por localização e valida a testemunha 6×6. A demonstração da proposição é independente da enumeração.

## 6. Estado científico e próximo passo

**Provado:** se uma fibra dupla tem um par \(C_4\) inteiramente dentro do cover mínimo, a fibra da união total tem pelo menos quatro elementos.

**Computacionalmente exato:** classificação de localização dos pares \(C_4\) em todas as 26.640 incidências de fibras duplas do censo 4×4; nenhuma incidência interna ao cover mínimo.

**Em aberto:** estabelecer uma contagem global que evite cobrar repetidamente a mesma fibra superior; tratar os outros três tipos de localização de \(C_4\); provar \(P\geq D\) em dimensão arbitrária e, separadamente, a conjectura principal \(\mu\leq2^{m-1}\).

## 7. CI e homologação

A execução [\`50018730975\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50018730975) concluiu com sucesso. O censo 4×4, a testemunha conectada 6×6 e os testes unitários foram aprovados. A execução anterior falhou porque a primeira testemunha 6×6 não era conectada; ela foi substituída pela família de máscaras \((7,11,16,1,49,49)\), e a versão corrigida passou integralmente.
