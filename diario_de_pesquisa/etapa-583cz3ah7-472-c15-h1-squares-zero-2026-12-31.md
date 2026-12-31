# Etapa 583-CZ.3-AH.7.472-C15 — anulação dos quadrados de classes de grau um

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7472_c15_h1_squares_zero.py\`

## 1. Resultado

Para cada um dos três modelos,
\[
\boxed{x\smile x=0\quad\text{para todo }x\in H^1(M_i;\mathbb Z).}
\]
A conclusão usa simultaneamente a redução módulo dois, a operação de Steenrod \(Sq^1\), a comutatividade graduada e a estrutura de torção de \(H^2\) estabelecida na AH.7.470.

## 2. Demonstração

Seja \(x\in H^1(M_i;\mathbb Z)\) e denote por \(\bar x\) sua redução módulo dois. Como \(x\) é integral, sua redução módulo dois admite levantamento a coeficientes \(\mathbb Z/4\), dado pela redução de \(x\) módulo quatro. Portanto o Bockstein associado à sequência
\[
0\longrightarrow\mathbb Z/2\longrightarrow\mathbb Z/4
\longrightarrow\mathbb Z/2\longrightarrow0
\]
se anula em \(\bar x\). Esse Bockstein é \(Sq^1\), e para uma classe de grau um vale \(Sq^1(\bar x)=\bar x\smile\bar x\). Logo
\[
\rho_2(x\smile x)=\bar x\smile\bar x=0.
\]
Pela sequência dos coeficientes \(0\to\mathbb Z\xrightarrow{\times2}\mathbb Z\to\mathbb Z/2\to0\), o núcleo da redução \(H^2(M_i;\mathbb Z)\to H^2(M_i;\mathbb Z/2)\) é \(2H^2(M_i;\mathbb Z)\). Assim \(x^2\in2H^2\).

Por comutatividade graduada,
\[
x\smile x=(-1)^{1\cdot1}x\smile x=-x\smile x,
\]
portanto \(2x^2=0\). Pela AH.7.470,
\[
H^2(M_i;\mathbb Z)\cong\mathbb Z^2\oplus T_i,
\quad T_1=(\mathbb Z/2)^2,\quad T_2=T_3=\mathbb Z/2.
\]
Esses grupos não possuem 4-torção. Consequentemente
\[
2H^2(M_i;\mathbb Z)\cap H^2(M_i;\mathbb Z)[2]=0.
\]
Como \(x^2\) pertence simultaneamente a esses dois subgrupos, segue \(x^2=0\).

O argumento vale para qualquer \(x\in H^1\), não apenas para os dois geradores escolhidos. Portanto todos os quadrados de grau um e todas as combinações lineares desses geradores têm quadrado nulo.

## 3. Limite

A etapa não determina a componente torsional do produto \(x_1\smile x_2\). O produto cruzado continua conhecido apenas por sua projeção em \(E_\infty^{0,2}\), calculada na AH.7.471. Também permanecem em aberto os produtos de classes de graus dois e três.

**Demonstrado:** todos os quadrados \(H^1\times H^1\to H^2\) na diagonal são nulos nos três modelos.

**Em aberto:** componente torsional de \(x_1\smile x_2\) e demais produtos cup integrais.
