# Etapa 583-CZ.3-AH.7.493-C15 — órbitas das extensões sob automorfismos do subgrupo

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7493_c15_extension_aut_orbits.py\`

## 1. Ação de automorfismos

Para \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\), as classes de extensões de \(\mathbb Z/2\) por \(A\) são os elementos de \(A/2A\). A ação de \(\operatorname{Aut}(A)\) preserva a distinção entre a projeção da classe na parte livre \((\mathbb Z/2)^2\) ser nula ou não.

Se a projeção livre é não nula, \(GL_2(\mathbb F_2)\) pode levá-la a \((1,0)\). Automorfismos que enviam um gerador livre a esse gerador somado a um vetor de torção eliminam a componente torsional da classe. Logo todas essas classes formam uma única órbita e o grupo médio é \(\mathbb Z^2\oplus(\mathbb Z/2)^r\).

Se a projeção livre é zero, a ação de \(GL_r(\mathbb F_2)\) tem duas órbitas: vetor torsional zero e vetor torsional não nulo. A primeira é a extensão cindida, com grupo médio \(\mathbb Z^2\oplus(\mathbb Z/2)^{r+1}\). A segunda produz um fator \(\mathbb Z/4\), resultando em \(\mathbb Z^2\oplus\mathbb Z/4\oplus(\mathbb Z/2)^{r-1}\).

## 2. Contagem das órbitas

O total de classes é \(2^{2+r}\). Os três tamanhos de órbita são:
- projeção livre não nula: \(3\cdot2^r\);
- projeção livre nula e componente torsional não nula: \(2^r-1\);
- classe nula: \(1\).

Para \(r=1\), os tamanhos são \(6,1,1\), totalizando \(8\). Para \(r=2\), são \(12,3,1\), totalizando \(16\). O verificador enumera as classes e confirma os três tipos de grupo médio.

## 3. Conclusão

Existem exatamente três tipos de grupo médio, classificados por:
\[
\mathbb Z^2\oplus(\mathbb Z/2)^r,\quad
\mathbb Z^2\oplus\mathbb Z/4\oplus(\mathbb Z/2)^{r-1},\quad
\mathbb Z^2\oplus(\mathbb Z/2)^{r+1}.
\]
O primeiro tipo é o único compatível com a torção exigida por Poincaré/UCT quando \(A\) já tem a torção correta.

Esta classificação é algébrica; não identifica a órbita geométrica efetivamente realizada por \(M_i\).
