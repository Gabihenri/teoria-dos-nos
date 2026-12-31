# Etapa 583-CZ.3-AH.7.507-C15 — ação de \(H^1(M;\mathbb F_2)\) sobre as estruturas spin

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7507_c15_spin_torsor.py\`

## 1. Dois conjuntos de caracteres distintos

Para a apresentação
\[
gT(v)g^{-1}=T(H_iv),\qquad g^2=T(a_i),
\]
um caráter \(\chi:\Gamma_i\to\mathbb F_2\) que representa uma diferença entre estruturas spin é determinado por \((\mu,\epsilon)\), com
\[
\mu(H_iv)=\mu(v),\qquad \mu(a_i)=0,\qquad \epsilon\in\mathbb F_2.
\]
A condição \(\mu(a_i)=0\) decorre de \(\chi(g^2)=2\chi(g)=0\). Assim,
\[
H^1(M_i;\mathbb F_2)\cong
\{\mu\in(\mathbb F_2^4)^*:\mu H_i=\mu,\ \mu(a_i)=0\}\times\mathbb F_2.
\]

Já os levantamentos spin construídos em AH.506 são parametrizados por caracteres \(\lambda\) com \(\lambda H_i=\lambda\) e \(\lambda(a_i)=1\), além de uma das duas escolhas do levantamento de \(g\). Portanto, os conjuntos \(\lambda(a)=0\) e \(\lambda(a)=1\) não devem ser confundidos: o primeiro parametriza diferenças de spin; o segundo, os levantamentos de referência.

## 2. Enumeração exata

A enumeração dos 16 caracteres lineares em cada modelo encontra:
- M1: 8 caracteres \(\lambda(a)=1\) e 8 caracteres \(\mu(a)=0\);
- M2: 4 e 4;
- M3: 4 e 4.

Incluindo a escolha de sinal do levantamento de \(g\), as contagens de estruturas spin são 16, 8 e 8. Os grupos \(H^1(M_i;\mathbb F_2)\) têm dimensões 4, 3 e 3, respectivamente.

## 3. Ação torsorial

A diferença entre dois caracteres admissíveis \(\lambda,\lambda'\) de levantamentos spin satisfaz
\[
\mu=\lambda'-\lambda,\qquad \mu H_i=\mu,\qquad\mu(a_i)=0.
\]
Reciprocamente, somar qualquer \(\mu\) desse núcleo a \(\lambda\) preserva \(\lambda(a_i)=1\). A segunda coordenada \(\epsilon\in\mathbb F_2\) troca o sinal da elevação de \(g\). Logo a ação de \(H^1(M_i;\mathbb F_2)\) sobre as estruturas spin é livre e transitiva: o conjunto de estruturas spin é um torsor, não um grupo canonicamente apontado.

## 4. Conclusão e limite

**Demonstrado:** dimensões de \(H^1(M_i;\mathbb F_2)\), contagens de estruturas spin e ação livre/transitiva.

**Não calculado:** invariantes quadráticos adicionais associados a cada estrutura spin. A forma de interseção par não escolhe, por si só, um elemento-base do torsor nem determina tais invariantes.

Verificador: \`verificadores/ah7507_c15_spin_torsor.py\`.
