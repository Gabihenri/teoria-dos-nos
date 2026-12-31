# Etapa 583-CZ.3-AH.7.467-C15 — auditoria do diferencial de saída \(d_2^{3,2}\)

**Data:** 31/12/2026  
**Sequência:** Cartan–Leray \(E_r^{p,q}=H^p(C_2,\Lambda^qT_i^*)\)  
**Verificador:** \`verificadores/ah7467_c15_d2_32_periodicity.py\`

## 1. Correção necessária

A AH.7.464 calculou o cokernel da aplicação entrante
\[
d_2^{1,3}:E_2^{1,3}\to E_2^{3,2},
\]
mas chamou esse cokernel de \(E_3^{3,2}\) sem calcular o diferencial de saída
\[
d_2^{3,2}:E_2^{3,2}\to E_2^{5,1}.
\]
Isso é insuficiente: por definição,
\[
E_3^{3,2}=\ker(d_2^{3,2})/\operatorname{im}(d_2^{1,3}).
\]
A presente etapa fecha essa lacuna e corrige a interpretação anterior.

## 2. Periodicidade e fórmula

A resolução periódica de \(C_2\) induz isomorfismos naturais de periodicidade em graus positivos:
\[
H^3(C_2,\Lambda^2T_i^*)\cong H^1(C_2,\Lambda^2T_i^*),
\quad
H^5(C_2,T_i^*)\cong H^3(C_2,T_i^*).
\]
O operador de periodicidade é compatível com o produto cup pelo elemento de extensão e com a contração equivariante. Sob essas identificações, \(d_2^{3,2}\) é representado pela mesma matriz integral de contração de \(d_2^{1,2}\):
\[
[f]\longmapsto[\iota_{a_i}f].
\]
A AH.7.462 verificou diretamente a boa definição e a sobrejetividade dessa matriz nos três modelos por formas normais de Smith.

## 3. Resultado

Consequentemente,
\[
d_2^{3,2}:E_2^{3,2}\longrightarrow E_2^{5,1}
\]
é sobrejetivo em \(M_1,M_2,M_3\). Logo
\[
\boxed{E_3^{3,2}=0}
\]
nos três modelos. O cokernel calculado na AH.7.464 era apenas o quociente pela imagem entrante, não o termo \(E_3\) completo.

## 4. Consequência para \(d_3^{0,4}\)

Agora o alvo do diferencial
\[
d_3^{0,4}:E_3^{0,4}\to E_3^{3,2}
\]
é nulo. Portanto
\[
\boxed{d_3^{0,4}=0}
\]
nos três modelos, por nulidade estrutural do alvo. Não é necessário nem correto inferir uma fórmula secundária de contração para esse \(d_3\).

## 5. Correção editorial

As afirmações anteriores de que \(E_3^{3,2}\) seria \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\) devem ser lidas como cokernels da aplicação entrante \(d_2^{1,3}\), antes de impor a condição de núcleo da aplicação de saída. O termo correto da página \(E_3\) é zero nos três modelos.

**Demonstrado:** sobrejetividade de \(d_2^{3,2}\) por periodicidade e verificação integral de \(d_2^{1,2}\); \(E_3^{3,2}=0\); \(d_3^{0,4}=0\).

**Em aberto:** outros termos e diferenciais da sequência, estabilização completa e extensões aditivas. Não se afirma que a cohomologia integral final esteja determinada.
