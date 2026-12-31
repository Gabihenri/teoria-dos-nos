# Etapa 583-CZ.3-AH.7.516-C15 — ciclos bar explícitos para a parcela Tor da UCT

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7516_c15_bar_tor_cycles.py\`

## 1. Complexo bar normalizado

Usamos o complexo bar inhomogêneo normalizado de \(\Gamma_i\), com
\[
\partial[g|h]=[h]-[gh]+[g].
\]
Para cada elemento \(x=(v,\epsilon)=T(v)g^\epsilon\), construímos uma 2-cadeia \(E(x)\) cuja fronteira é
\[
\partial E(x)=[x]-\sum_jv_j[T(e_j)]-\epsilon[g].
\]
A construção é explícita: usa o caminho de multiplicação dos fatores \(T(\pm e_j)\) e, para cada passo negativo, a correção \([T(e_j)|T(-e_j)]\).

## 2. Cadeias dos reladores

Para o relator quadrático \(g^2T(-a_i)=1\), a cadeia de caminho corrigida tem fronteira \(-a_i+2g\), exatamente a última coluna da matriz abelianizada \(B_i\).

Para o relator de conjugação \(gT(e_j)g^{-1}T(-H_ie_j)=1\), a cadeia de caminho corrigida tem fronteira \((I-H_i)e_j+(-a_i+2g)\). Subtraindo-a da cadeia do relator quadrático, obtemos uma 2-cadeia \(S_{ij}\) com
\[
\partial S_{ij}=(H_i-I)e_j.
\]
Assim, as quatro cadeias de conjugação e a cadeia quadrática realizam, no complexo bar, as cinco colunas de \(B_i\).

## 3. Ciclos módulo dois da contribuição Tor

Para cada certificado AH.515 \(B_ic=2z\), formamos
\[
C_i(c)=\sum_{j=1}^4c_jS_{ij}+c_5S_{i,5}.
\]
A verificação exata no complexo bar dá
\[
\partial C_i(c)=2\sum_{j=1}^4z_j[T(e_j)]+2z_5[g].
\]
Logo \(C_i(c)\bmod2\) é um 2-ciclo. Como os \(z\) são os geradores independentes de 2-torção identificados pela forma de Smith, suas classes correspondem aos geradores da parcela \(\operatorname{Tor}(H_1,\mathbb F_2)\) na UCT, sob o mapa de comparação induzido pela apresentação para \(B\Gamma_i\).

## 4. Avaliação cup

O verificador também avalia, módulo dois, os cociclos \(c_{\chi,\psi}(g,h)=\chi(g)\psi(h)\) da AH.514 nesses ciclos. Os vetores de avaliações são registrados na saída CI, na ordem lexicográfica dos pares de caracteres da base escolhida. A avaliação é sobre cadeias bar explícitas; não se infere uma tabela global sem combinar esses valores com os ciclos da imagem integral.

**Demonstrado:** cadeias bar integrais explícitas com fronteira \(2z\), ciclos módulo dois da parcela Tor e avaliações dos cociclos cup nesses representantes.

Verificador: \`verificadores/ah7516_c15_bar_tor_cycles.py\`.
