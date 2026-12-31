# Etapa 583-CZ.3-AH.7.480-C15 — restrição do produto cup a subgrupo abeliano de posto dois

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7480_c15_rank2_subgroup_cup.py\`

## 1. Escolha de uma segunda direção fixa

Em cada modelo, escolhemos \(b_i\) independente de \(a_i\), com \(H_i b_i=b_i\):
- M1: \(a=e_3,\ b=e_4\);
- M2: \(a=e_2,\ b=e_3\);
- M3: \(a=e_2,\ b=e_3\).

Como \(g^2=T(a_i)\) e \(gT(b_i)g^{-1}=T(b_i)\), o subgrupo \(\langle g,T(b_i)\rangle\) é abeliano livre de posto dois: \(g\) e \(T(b_i)\) são independentes, pois \(g\) tem componente não trivial no quociente holonomia e \(b_i\) é independente de \(a_i\).

## 2. Restrição explícita

Nas bases ordenadas \((g,T(b_i))\), as duas homomorfias de grau um têm matrizes:
\[
\begin{pmatrix}p&x(b_i)\\q&y(b_i)\end{pmatrix},
\qquad p=x(a_i)/2,\quad q=y(a_i)/2.
\]
A avaliação do produto cup na classe fundamental do toro \(B\mathbb Z^2\) é o determinante:
\[
\det=p\,y(b_i)-q\,x(b_i).
\]

Os cálculos exatos fornecem:

| Modelo | \((p,q)\) | \((x(b),y(b))\) | Avaliação |
|---|---:|---:|---:|
| M1 | (1,0) | (0,1) | 1 |
| M2 | (0,1) | (2,0) | -2 |
| M3 | (0,-1) | (2,2) | 2 |

Em M1, a restrição é geradora de \(H^2(\mathbb Z^2;\mathbb Z)\cong\mathbb Z\). Em M2 e M3, é o dobro de um gerador, com sinal oposto entre os modelos.

## 3. Consequência e limites

A restrição não é zero: portanto, a relação afim combinada com uma direção fixa independente detecta parte efetiva do produto cup. O resultado corrige a abordagem limitada ao subgrupo cíclico de AH.479.

A avaliação em subgrupos não determina automaticamente a coordenada torsional global em \(H^2(M_i;\mathbb Z)\). Ela fornece restrições integrais adicionais que deverão ser combinadas com uma resolução ou decomposição celular global.

**Demonstrado:** os três determinantes e a estrutura \(\mathbb Z^2\) dos subgrupos escolhidos.

**Em aberto:** a identificação completa da componente torsional global do produto cup.
