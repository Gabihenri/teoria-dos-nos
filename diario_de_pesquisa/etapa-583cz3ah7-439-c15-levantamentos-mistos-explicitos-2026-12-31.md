# Etapa 583-CZ.3-AH.7.439-C15 — três levantamentos integrais explícitos de combinações mistas

**Data:** 31/12/2026  
**Branch:** `main`

## 1. Objetivo

A AH.7.438-C15 mostrou que as direções puras \(\eta_2\) e \(u_5\) não admitem levantamentos integrais com as outras componentes iguais a 1, mesmo após ajustes independentes por raízes da unidade. Isso não impede que combinações mistas tenham levantamentos.

Nesta etapa construímos três combinações explícitas, calculando o único polinômio de grau menor que 15 com as avaliações prescritas nos quatro fatores ciclotômicos.

## 2. Alvos e levantamentos

Considere novamente
\[
R=\mathbb Z[t]/(t^{15}-1),\quad
\mathcal E(P)=(P\bmod\Phi_1,P\bmod\Phi_3,P\bmod\Phi_5,P\bmod\Phi_{15}).
\]
Para cada alvo abaixo, os componentes de condutores 1 e 3 são 1.

### 2.1. Direção \(\eta_4\)

O alvo \((1,1,1,\eta_4)\) tem levantamento
\[
P_4(t)=3+2t+t^2-t^4-t^5-t^6-t^7-t^8-t^9-t^{10}-t^{11}+t^{13}+2t^{14}.
\]
Este é exatamente \(U_4=\eta_4-N\) da AH.7.436, logo é unidade de augmentation 1.

### 2.2. Combinação \(\eta_2^4\)

O alvo \((1,1,1,\eta_2^4)\) tem levantamento
\[
\begin{aligned}
P_{20}(t)={}&47+37t+16t^2-4t^3-18t^4-23t^5-19t^6\\
&-12t^7-12t^8-19t^9-23t^{10}-18t^{11}-4t^{12}+16t^{13}+37t^{14}.
\end{aligned}
\]

### 2.3. Combinação mista \(\eta_2^2u_5^4\)

O alvo \((1,1,u_5^4,\eta_2^2)\) tem levantamento
\[
\begin{aligned}
P_{24}(t)={}&5+2t+t^2-2t^4-t^5-2t^6-2t^9-t^{10}-2t^{11}\\
&+t^{13}+2t^{14}.
\end{aligned}
\]

## 3. Prova de que os levantamentos são unidades

Os alvos prescritos são unidades em cada componente ciclotômico. A matriz de avaliação \(M\) é invertível sobre \(\mathbb Q\), portanto cada alvo tem um único levantamento racional de grau menor que 15.

Para cada um dos três alvos, os coeficientes acima são inteiros. O alvo inverso é, respectivamente,
\[
(1,1,1,\eta_4^{-1}),\quad
(1,1,1,\eta_2^{-4}),\quad
(1,1,u_5^{-4},\eta_2^{-2}).
\]
A inversão racional de \(M\) aplicada a cada alvo inverso também produz coeficientes inteiros. Logo cada levantamento tem inverso em \(R\), e os três polinômios são efetivamente unidades de \(R\), não apenas elementos integrais.

As avaliações nos quatro fatores e as avaliações dos inversos são verificadas por aritmética racional exata no verificador desta etapa.

## 4. Consequência estrutural

Obtivemos três unidades globais com imagens ciclotômicas prescritas:
\[
P_4\longleftrightarrow(0,1,0),\quad
P_{20}\longleftrightarrow(4,0,0),\quad
P_{24}\longleftrightarrow(2,0,4),
\]
onde os vetores registram os expoentes de \((\eta_2,\eta_4,u_5)\), e as raízes da unidade foram escolhidas iguais a 1 em todos os componentes.

Assim, a obstrução às direções puras não elimina as combinações mistas: a direção \(\eta_2\) aparece em potências e acoplada a uma potência de \(u_5\). O subgrupo de expoentes gerado por
\[
(0,1,0),\quad(4,0,0),\quad(2,0,4)
\]
tem índice 8 em \(\mathbb Z^3\), pois o determinante da matriz formada por esses vetores é de valor absoluto 16? **Correção de cálculo:** no plano \((a,c)\), os vetores \((4,0)\) e \((2,4)\) têm determinante 16; incluindo a direção independente \(b\), o índice é 16. Portanto, o subgrupo explícito demonstrado tem índice 16 no reticulado de expoentes \(\mathbb Z^3\).

Não afirmamos que este subgrupo seja o conjunto completo de combinações que admitem levantamento. Tampouco afirmamos que as três classes formem uma base de \(\operatorname{Wh}(C_{15})\): é necessário calcular suas relações globais, o quociente por unidades triviais e o índice no grupo de Whitehead.

## 5. Estado epistemológico

**Demonstrado por identidades integrais e inversos integrais:**
- existência de levantamento unitário para \(\eta_4\);
- existência de levantamento unitário para \(\eta_2^4\);
- existência de levantamento unitário para \(\eta_2^2u_5^4\).

**Ainda aberto:**
- caracterização completa do sub-reticulado de expoentes admissíveis;
- independência e índice das classes em \(\operatorname{Wh}(C_{15})\);
- construção de uma base integral de Whitehead;
- coordenadas globais da torção.

## 6. Encadeamento editorial

A etapa segue a AH.7.438-C15 e responde construtivamente à pergunta sobre combinações mistas. Atualiza o capítulo 30 com três levantamentos integrais concretos, preservando a distinção entre unidades do anel e base do grupo de Whitehead.
