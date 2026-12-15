# Etapa 273 — Imagem da restrição cohomológica à cúspide strand — 15/12/2026

## 1. Pergunta e conclusão

Seja \(M=S^3\setminus\operatorname{int}N(B)\) o exterior compacto dos Borromeanos, com três componentes ordenadas e orientadas. Seja \(T_s\) o toro de fronteira correspondente à componente chamada *knot strand* na construção de Ibarra–Mathews–Purcell.

A pergunta é quais classes de \(H^1(T_s;\mathbb Z)\) se estendem a classes de \(H^1(M;\mathbb Z)\).

**Conclusão:** exatamente os múltiplos inteiros da classe meridiana periférica se estendem. A classe longitudinal dual da Etapa 272 não se estende. Portanto, os dois cociclos da Etapa 272 formam uma base de \(H^1(T_s;\mathbb Z)\), mas somente um dos dois está na imagem da restrição desde o complemento.

Este é um resultado topológico sobre o exterior dos Borromeanos; não depende de saber se a strand é o componente 1, 2 ou 3 no diagrama de Meilhan.

## 2. Homologia do exterior

Pela abelianização do grupo de um enlace, equivalentemente pela dualidade de Alexander,
\[
H_1(M;\mathbb Z)\cong\mathbb Z^3,
\]
com base dada pelas classes dos três meridianos positivos
\[
[m_1],[m_2],[m_3].
\]
Pelo teorema dos coeficientes universais, como \(H_0(M;\mathbb Z)\) é livre,
\[
H^1(M;\mathbb Z)\cong\operatorname{Hom}(H_1(M;\mathbb Z),\mathbb Z)
\cong\mathbb Z^3.
\]
Seja \(\alpha_i\) a classe dual aos meridianos:
\[
\langle\alpha_i,[m_j]\rangle=\delta_{ij}.
\]

## 3. Homologia periférica e números de ligação

Para cada componente \(L_j\), o toro periférico \(T_j\) possui a base meridiano–longitude preferida \((\mu_j,\lambda_j)\). Na homologia do exterior,
\[
[\lambda_j]=\sum_{i\ne j}\operatorname{lk}(L_i,L_j)[m_i].
\]
O termo \(i=j\) é zero porque a longitude é a preferida, isto é, tem linking number próprio zero.

No exemplo dos Borromeanos de Meilhan, todos os linking numbers par a par são zero. Logo:
\[
[\lambda_j]=0\quad\text{em }H_1(M;\mathbb Z),
\qquad j=1,2,3.
\]
Por outro lado, \([\mu_j]=[m_j]\).

## 4. Matriz da restrição para a cúspide strand

Seja \(s\in\{1,2,3\}\) o índice desconhecido que corresponderá à *knot strand*. Não o escolhemos nesta etapa.

A restrição
\[
i_s^*:H^1(M;\mathbb Z)\longrightarrow H^1(T_s;\mathbb Z)
\]
é determinada pelas avaliações nos dois geradores periféricos:
\[
\langle i_s^*\alpha_i,[\mu_s]\rangle
=\langle\alpha_i,[m_s]\rangle=\delta_{is},
\]
e
\[
\langle i_s^*\alpha_i,[\lambda_s]\rangle
=\langle\alpha_i,0\rangle=0.
\]

Na base \((\alpha_1,\alpha_2,\alpha_3)\) do domínio e na base dual \(([u_\mu],[u_\lambda])\) do contradomínio, a matriz é
\[
\boxed{
[i_s^*]=
\begin{pmatrix}
0&0&0\\
\vdots&\vdots&\vdots\\
1&\text{na coluna }s&0\\
\vdots&\vdots&\vdots
\end{pmatrix}
}
\]
ou, de modo não ambíguo, suas colunas de imagem são:
\[
i_s^*(\alpha_i)=\delta_{is}[u_\mu].
\]
Assim,
\[
\operatorname{im}i_s^*=\mathbb Z[u_\mu]\subset
H^1(T_s;\mathbb Z)\cong
\mathbb Z[u_\mu]\oplus\mathbb Z[u_\lambda].
\]
A imagem tem posto 1 e é um somando direto primitivo.

## 5. Teste de extensão dos cociclos da Etapa 272

A matriz de períodos da Etapa 272 mostrou que
\[
([u_\mu],[u_\lambda])
\]
é a base integral dual a \(([\mu_s],[\lambda_s])\).

A descrição da imagem acima implica:

- **Classe meridiana:** \([u_\mu]\) estende. Mais precisamente, \([u_\mu]=i_s^*(\alpha_s)\), onde \(\alpha_s\) é a classe global dual ao meridiano positivo da componente strand.
- **Classe longitudinal dual:** \([u_\lambda]\) não estende, pois não pertence a \(\mathbb Z[u_\mu]\). Sua avaliação não nula na longitude é incompatível com o fato de toda classe global de \(H^1(M;\mathbb Z)\) avaliar zero em \([\lambda_s]=0\).

Importante: isso é uma afirmação sobre classes de cohomologia. Para estender literalmente a lista de 36 valores de uma 1-cochain específica, pode ser necessário alterar o representante por um cobordo na fronteira e então estendê-lo ao complexo celular do núcleo. A construção do mapa de cochains ainda exige a triangulação compacta tridimensional e sua inclusão da fronteira.

## 6. Consequência estrutural

O resultado elimina uma possibilidade: não podemos esperar estender os dois geradores de \(H^1(T_s;\mathbb Z)\) a classes globais do complemento. A restrição tem posto 1, não 2.

Isto é coerente com a geometria do enlace: o meridiano periférico detecta a componente correspondente; a longitude preferida é nula na homologia do exterior porque os linking numbers par a par são zero. A informação de enlace triplo dos Borromeanos aparece em invariantes de ordem superior, não na homologia abeliana.

O próximo cálculo deve, portanto, estender apenas a classe meridiana periférica e manter a classe longitudinal como dado de fronteira que não vem de \(H^1(M)\). Ela poderá entrar em operações relativas, cochains de grau superior, escolhas de superfícies ou construções de Massey; não deve ser tratada como restrição de uma classe global de grau 1.

## 7. O que foi e não foi identificado

**Demonstrado:**
1. \(H_1(M;\mathbb Z)\cong\mathbb Z^3\), gerado pelos meridianos.
2. As longitudes preferidas dos Borromeanos são nulas em \(H_1(M;\mathbb Z)\), pois os linking numbers par a par são zero.
3. A imagem da restrição a qualquer toro componente é de posto 1.
4. Para a cúspide strand, a imagem é precisamente \(\mathbb Z[u_\mu]\).
5. \([u_\lambda]\) não se estende.

**Ainda não demonstrado/construído:**
1. qual dos índices \(1,2,3\) é o da strand;
2. representante explícito em arestas do complexo 3D para a extensão de \(u_\mu\);
3. mapa de cochains entre o modelo celular compacto e a resolução de Fox;
4. construção de cochains relativas que usem a longitude de fronteira e levem aos produtos cup/Massey.

## 8. Correção interpretativa à Etapa 272

A Etapa 272 permanece correta ao afirmar que \(u_\mu,u_\lambda\) formam uma base de \(H^1(T_s;\mathbb Z)\). Deve-se acrescentar que **essa base não é formada por duas classes extensíveis ao complemento**. Apenas a primeira classe pertence à imagem de \(H^1(M)\to H^1(T_s)\).

Não se altera a tabela de valores das duas cochains nem a matriz de períodos identidade; corrige-se somente qualquer leitura de que ambas poderiam ser extensões globais.

## 9. Referências

- J.-B. Meilhan, “Linking number and Milnor invariants”, Seção 3.2, Exemplo 3.6: fórmula da longitude preferida na homologia em termos dos linking numbers; Borromeanos com todos os linking numbers par a par nulos. https://arxiv.org/abs/1812.03319
- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, Seção 2.1, Figura 2.1 e Tabela 2.2: exterior dos Borromeanos, dois *crossing circles* e uma *knot strand*, triangulação ideal de oito tetraedros. https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf
- Etapas 268, 270, 271 e 272 deste diário.

**Classificação:** consequência clássica da homologia do exterior e dos linking numbers; aplicação explícita à base periférica construída nas etapas anteriores. Não há alegação de novidade.
