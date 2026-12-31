# Etapa 583-CZ.3-AH.7.464-C15 — diferencial \(d_2^{1,3}\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7464_c15_d2_13_contraction.py\`

## 1. Diferencial

Na sequência de Cartan–Leray,
\[
d_2^{1,3}:H^1(C_2,\Lambda^3T_i^*)\to H^3(C_2,\Lambda^2T_i^*).
\]
A aplicação é o produto cup com a classe de extensão \(a_i\), seguido da contração:
\[
[f]\longmapsto[\iota_{a_i}f].
\]
Para um representante anti-invariante \(f\in\ker(I+\Lambda^3H_i^T)\), a contração é anti-invariante em \(\Lambda^2T_i^*\). O verificador confirma que as relações do quociente-fonte são enviadas a cobordos no alvo.

## 2. Grupos e imagem

Os cálculos integrais por forma normal de Smith dão:
\[
\begin{array}{c|c|c|c}
& E_2^{1,3}&E_2^{3,2}&|\operatorname{im}d_2^{1,3}|\\\hline
M_1&(\mathbb Z/2)^2&(\mathbb Z/2)^4&4\\
M_2&\mathbb Z/2&(\mathbb Z/2)^2&2\\
M_3&\mathbb Z/2&(\mathbb Z/2)^2&2
\end{array}
\]
A imagem tem a mesma ordem do grupo-fonte em cada modelo. Portanto \(d_2^{1,3}\) é injetivo nos três casos.

Em coordenadas de Smith do alvo, as imagens dos geradores integrais anti-invariantes são:
\[
M_1:\ (0,0,0,1),\ (1,0,0,0);
\quad
M_2:\ (0,0,0,0),\ (0,0,1,0);
\quad
M_3:\ (0,0,0,1),\ (0,0,0,0).
\]
Os módulos diagonais do alvo são todos de ordem dois, conforme as bases Smith calculadas pelo verificador.

## 3. Consequência em \(E_3\)

Como o diferencial é injetivo,
\[
E_3^{1,3}=0
\]
nas três variedades. O cokernel em \(E_2^{3,2}\), entretanto, permanece:
\[
E_3^{3,2}\cong
\begin{cases}
(\mathbb Z/2)^2,&M_1,\\
\mathbb Z/2,&M_2,\\
\mathbb Z/2,&M_3.
\end{cases}
\]
Isto não determina ainda o grupo de cohomologia total: diferenciais posteriores e extensões aditivas continuam em aberto.

**Demonstrado:** grupos fonte e alvo, boa definição, injetividade e cokernel de \(d_2^{1,3}\).

**Em aberto:** demais diferenciais, estabilização e extensões aditivas.


## Errata AH.7.467-C15 — correção do termo \(E_3^{3,2}\)

A tabela de cokernels acima descreve apenas \(E_2^{3,2}/\operatorname{im}d_2^{1,3}\), não o termo \(E_3^{3,2}\) completo. Faltava calcular a saída \(d_2^{3,2}:E_2^{3,2}\to E_2^{5,1}\). Pela periodicidade de 2 em cohomologia de \(C_2\), esse mapa tem a mesma matriz de contração de \(d_2^{1,2}\), que é sobrejetiva nos três modelos (AH.7.462 e AH.7.467). Portanto o termo correto é \(E_3^{3,2}=0\) em \(M_1,M_2,M_3\). A afirmação anterior de cokernel não deve ser interpretada como valor final de \(E_3^{3,2}\).
