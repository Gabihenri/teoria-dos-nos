# Etapa 583-CZ.3-AH.7.429 — representante explícito da classe de fronteira em K₀(Z[C₁₅])

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

A etapa AH.7.428 determinou
\[
\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle
\subset C_0^\times,
\qquad C_0=\mathbb F_3\times\mathbb F_{81},
\]
com índice 2. Nesta etapa identificamos explicitamente um representante do único coset não trivial e, por colagem de Milnor, o módulo projetivo que representa sua imagem na fronteira de \(K_0(R)\), onde \(R=\mathbb Z[C_{15}]\).

## 2. O coset não trivial

Mantenha
\[
\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x)),
\qquad y=1+x,
\qquad \lambda_0=1-x.
\]
Os cálculos exatos anteriores dão
\[
|\mathbb F_{81}^\times|=80,\quad
\operatorname{ord}(y)=40,\quad
\operatorname{ord}(\lambda_0)=80.
\]
Como \(\mathbb F_{81}^\times\) é cíclico, \(\langle y\rangle\) é seu único subgrupo de ordem 40. Logo
\[
\lambda_0\notin\langle y\rangle,
\qquad
\lambda_0^2\in\langle y\rangle.
\]
Portanto o elemento
\[
u=(1,\lambda_0)\in C_0^\times
\]
representa o coset não trivial e gera
\[
C_0^\times/\operatorname{im}\Delta\cong C_2.
\]

## 3. O módulo de colagem

Escreva o quadrado externo como
\[
R=A\times_{C_0}B
=\{(a,b)\in A\oplus B:\bar a=\bar b\}.
\]
Para qualquer unidade \(u\in C_0^\times\), a construção de colagem de Milnor associa o módulo
\[
P_u=\{(a,b)\in A\oplus B:\bar a=u\bar b\}.
\]
Ele é um módulo projetivo finitamente gerado de posto local 1 sobre \(R\). A classe de fronteira de \([u]\in K_1(C_0)\) é, a menos da convenção de sinal da aplicação de conexão,
\[
\partial[u]=[P_u]-[R]\in K_0(R).
\]
Escolhendo \(u=(1,1-x)\), obtemos um representante concreto
\[
\boxed{
P_{(1,1-x)}
=\{(a,b)\in A\oplus B:
\bar a=(1,1-x)\bar b\}.
}
\]
A escolha do inverso de \(u\) na convenção alternativa não altera a classe geradora do quociente, pois esse quociente tem ordem 2.

## 4. Não trivialidade e ordem

Pela etapa AH.7.428,
\[
\ker\partial=\operatorname{im}\Delta
=\mathbb F_3^\times\times\langle y\rangle.
\]
Como \(u=(1,1-x)\) não pertence a esse subgrupo, \(\partial[u]\ne0\). Além disso, \(u^2\in\operatorname{im}\Delta\), de modo que
\[
2\partial[u]=\partial[u^2]=0.
\]
Concluímos
\[
\boxed{
\ker\bigl(K_0(R)\to K_0(A)\oplus K_0(B)\bigr)
=\langle[P_{(1,1-x)}]-[R]\rangle
\cong C_2.
}
\]
Esta é a identificação explícita do elemento não nulo da fronteira externa.

## 5. O que o resultado não resolve

O módulo \(P_{(1,1-x)}\) é um elemento de \(K_0(R)\) associado ao quadrado externo. Sua identificação não calcula a classe da unidade residual \(F_3^{(4)}\) em \(K_1(R)\) nem em \(\operatorname{Wh}(C_{15})\). Também não substitui as colagens internas que constroem \(K_1(A)\) e \(K_1(B)\). Essas continuam sendo as próximas lacunas.

## 6. Classificação

- **Demonstrado por exatidão e colagem de Milnor:** o núcleo da aplicação de \(K_0\) para os dois blocos é cíclico de ordem 2.
- **Representante explícito:** o módulo de colagem \(P_{(1,1-x)}\).
- **Em aberto:** as colagens internas, o acompanhamento de \(F_3^{(4)}\) e sua classe em \(\operatorname{Wh}(C_{15})\).
- **Computação:** usa as ordens exatas certificadas na AH.7.428; não houve nova CI remota nesta etapa.

## 7. Encadeamento editorial

Este resultado será incorporado ao capítulo 30 do manuscrito em preparação, sobre a colagem integral de \(\mathbb Z[C_{15}]\), a fronteira externa e seus limites. O capítulo é uma síntese editorial, não uma homologação adicional nem uma alegação de novidade.
