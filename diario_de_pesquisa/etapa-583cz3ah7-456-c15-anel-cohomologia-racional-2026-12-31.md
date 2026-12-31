# Etapa 583-CZ.3-AH.7.456-C15 — anel de cohomologia racional das três variedades planas

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7456_c15_rational_cohomology_ring.py\`

## 1. Objetivo e método

A AH.7.455-C15 determinou os números de Betti e os grupos de homologia/cohomologia integral como grupos abelianos. Aqui calculamos a estrutura multiplicativa racional.

Cada variedade é um quociente \(M_i=\mathbb R^4/E_i\), onde \(E_i\) é um grupo de Bieberbach com rede de translações \(T_i\cong\mathbb Z^4\) e holonomia efetiva \(C_2=\langle h\rangle\), representada pela involução \(H_i\).

Para uma variedade plana compacta, a cohomologia real é identificada com as formas diferenciais invariantes sob a holonomia. Em particular,
\[
H^*_{\mathrm{dR}}(M_i;\mathbb R)
\cong
\left(\Lambda^* (T_i^*\otimes\mathbb R)\right)^{C_2}.
\]
O produto é o produto exterior restrito ao subespaço de invariantes. A parte translacional da extensão não altera esta descrição racional.

## 2. Decomposição em aut espaços

Cada \(H_i\) tem autovalores \(+1,+1,-1,-1\). No espaço de covetores, escolhemos uma base real adaptada:
\[
x,y\in V_+^*,\qquad u,v\in V_-^*,
\]
onde \(h^*x=x,\ h^*y=y,\ h^*u=-u,\ h^*v=-v\).

Uma monomial exterior é invariante precisamente quando contém um número par de fatores de \(V_-^*\). Assim, os invariantes são gerados por
\[
x,\quad y,\quad z=u\wedge v.
\]
Temos \(|x|=|y|=1\), \(|z|=2\), e \(z^2=0\), pois \(V_-^*\) tem dimensão dois.

## 3. Anel racional

O anel de cohomologia racional é, para cada uma das três variedades,
\[
\boxed{
H^*(M_i;\mathbb Q)
\cong
\Lambda_{\mathbb Q}(x,y)\otimes
\frac{\mathbb Q[z]}{(z^2)},
\qquad |x|=|y|=1,\quad |z|=2.
}
\]
Em particular,
\[
xy\ne0,\quad xz\ne0,\quad yz\ne0,\quad xyz\ne0,
\]
e \(x^2=y^2=0\), \(z^2=0\). Uma base graduada é:
\[
\begin{array}{c|l}
k&\text{base de }H^k(M_i;\mathbb Q)\\\hline
0&1\\
1&x,y\\
2&xy,z\\
3&xz,yz\\
4&xyz
\end{array}
\]
As dimensões são \((1,2,2,2,1)\), em concordância com a AH.7.455-C15.

Portanto, as três variedades têm **o mesmo anel de cohomologia racional**, não apenas os mesmos números de Betti. Esse anel não distingue \(M_1,M_2,M_3\).

## 4. O que o cálculo não determina

A passagem para \(\mathbb Q\) elimina toda a informação de torção. Por isso, este resultado não determina:
- os produtos cup entre classes de torção em \(H^*(M_i;\mathbb Z)\);
- extensões integrais e escolhas de levantamentos de classes racionais;
- o anel de cohomologia integral completo;
- operações de cohomologia como quadrados de Steenrod ou operações de Bockstein.

Os grupos abelianos integrais da AH.7.455-C15 continuam válidos, mas a estrutura multiplicativa integral precisa de um cálculo adicional, por exemplo por uma resolução celular/equivariante explícita do quociente toroidal.

## 5. Verificação computacional

O verificador calcula exatamente, sobre \(\mathbb Q\), as matrizes das potências exteriores \(\Lambda^k H_i\), os postos de \(\Lambda^kH_i-I\), e confirma as dimensões invariantes
\[
(1,2,2,2,1)
\]
para os três casos. A identificação multiplicativa segue da decomposição \(V_+\oplus V_-\) e do produto exterior: os invariantes de \(V_-\) são gerados por \(u\wedge v\), cujo quadrado é zero.

**Conclusão:** o anel racional é comum aos três exemplos e não separa as variedades. O anel integral permanece em aberto. Não se faz alegação de originalidade ou prioridade.
