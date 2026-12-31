# Etapa 583-CZ.3-AH.7.506-C15 — levantamento Spin e paridade da forma de interseção

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7506_c15_spin_lifts.py\`

## 1. Holonomia afim

Em cada modelo, o grupo é gerado por translações \(T(v)\), \(v\in\mathbb Z^4\), e por \(g\), com
\[
gT(v)g^{-1}=T(H_iv),\qquad g^2=T(a_i).
\]
A representação linear de holonomia envia \(T(v)\mapsto I\) e \(g\mapsto H_i\in SO(4)\). Cada \(H_i\) é involução com autovalores \((-1,-1,+1,+1)\). Uma elevação de \(H_i\) a \(\operatorname{Spin}(4)\) tem quadrado \(-1\).

## 2. Critério explícito

Procura-se um caráter \(\lambda:\mathbb Z^4\to\mathbb F_2\) que satisfaça
\[
\lambda(H_iv)=\lambda(v),\qquad \lambda(a_i)=1.
\]
Definindo a elevação das translações por
\[
T(v)\longmapsto (-1)^{\lambda(v)}\in\operatorname{Spin}(4)
\]
e escolhendo uma elevação \(\widetilde H_i\) de \(H_i\), as relações são respeitadas: a invariância de \(\lambda\) verifica a conjugação, e
\[
\widetilde H_i^2=-1=(-1)^{\lambda(a_i)}
\]
verifica \(g^2=T(a_i)\). Portanto a representação de holonomia admite levantamento a Spin(4), e \(w_2(TM_i)=0\).

A enumeração exata das 16 formas lineares dá:
- M1: 8 caracteres admissíveis;
- M2: 4 caracteres admissíveis;
- M3: 4 caracteres admissíveis.

As duas escolhas \(\pm\widetilde H_i\) para cada caráter fornecem 16, 8 e 8 levantamentos, respectivamente, em concordância com o número de estruturas spin \(2^{b_1+\dim T_i[2]}\).

## 3. Paridade da forma de interseção

Pela fórmula de Wu em dimensão quatro, para toda classe \(u\in H^2(M_i;\mathbb Z)\),
\[
u^2\equiv u\smile w_2(M_i)\pmod2.
\]
Como \(w_2=0\), todos os quadrados são pares. Logo a forma de interseção livre é par. Na base da AH.505,
\[
Q_i=\begin{pmatrix}0&1\\1&m_i\end{pmatrix},
\]
segue que \(m_i\) é par. Como forma par unimodular indefinida de posto dois, \(Q_i\) é equivalente à hiperbólica \(H=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).

## 4. Estado

**Demonstrado:** levantamento Spin explícito para os três grupos afins; \(w_2(M_i)=0\); todas as formas de interseção são pares e equivalentes à forma hiperbólica.

**Nota de contagem:** os números de estruturas spin são 16 para M1 e 8 para M2/M3.

Verificador: \`verificadores/ah7506_c15_spin_lifts.py\`.
