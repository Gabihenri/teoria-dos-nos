# Etapa 583-CZ.3-AH.7.492-C15 — classificação da extensão final em grau dois

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7492_c15_h2_extension_classification.py\`

## 1. Problema algébrico

Se a filtragem homológica estabilizar numa sequência curta
\[
0\longrightarrow A\longrightarrow H_2(M_i;\mathbb Z)
\longrightarrow \mathbb Z/2\longrightarrow0,
\qquad
A\cong\mathbb Z^2\oplus(\mathbb Z/2)^r,
\]
as classes de extensão pertencem a
\[
\operatorname{Ext}^1(\mathbb Z/2,A)\cong A/2A
\cong(\mathbb Z/2)^{2+r}.
\]
Uma classe é representada por \(\alpha=(p,q,\epsilon_1,\ldots,\epsilon_r)\), com coordenadas em \(\{0,1\}\), e o grupo médio admite apresentação com a relação \(2z=\alpha\), além de \(2t_j=0\).

## 2. Classificação por Smith

A enumeração exata das classes de extensão dá:
- se \((p,q)=(0,0)\), a torção do grupo médio muda: uma coordenada torsional ímpar pode produzir um fator \(\mathbb Z/4\), e a classe nula acrescenta um fator \(\mathbb Z/2\);
- se \((p,q)\neq(0,0)\), a torção do grupo médio permanece exatamente \((\mathbb Z/2)^r\); a classe do quociente finito é absorvida na rede livre.

A forma normal de Smith foi calculada para todas as \(2^{2+r}\) classes, nos casos \(r=1,2\).

## 3. Restrição imposta por Poincaré/UCT

A torção de \(H_2\) é conhecida abstratamente por dualidade e UCT: \(r=2\) em M1 e \(r=1\) em M2/M3. Portanto, **se** \(E^\infty_{1,1}\cong\mathbb Z/2\) em algum modelo e **se** \(E^\infty_{0,2}\) tem a torção indicada, a classe da extensão final precisa ter projeção não nula na parte livre \(\mathbb Z^2/2\mathbb Z^2\). A dualidade não identifica qual vetor \((p,q)\) ocorre, mas elimina as classes com projeção livre nula.

## 4. Limites do resultado

Esta etapa classifica extensões abstratas possíveis; não constrói a extensão geométrica efetiva, nem calcula \(d_2,d_3\). A conclusão é uma restrição integral verificável para a próxima construção por cadeias.
