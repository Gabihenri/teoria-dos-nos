# Etapa 583-CZ.3-AH.7.491-C15 — abelianização independente da apresentação afim

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7491_c15_affine_abelianization.py\`

## 1. Apresentação abelianizada

A extensão cristalográfica é gerada pelas translações \(T(e_j)\) e pelo levantamento afim \(g\), com relações
\[
gT(v)g^{-1}=T(H_iv),\qquad g^2=T(a_i).
\]
Na abelianização, as quatro famílias de comutadores impõem \((H_i-I)v=0\), enquanto a relação do quadrado impõe \(2g-a_i=0\). Assim, \(H_1\) é o cokernel da matriz \(5\times5\) cujas quatro primeiras colunas são \(\binom{H_i-I}{0}\) e a última é \(\binom{-a_i}{2}\).

## 2. Smith integral

A forma normal de Smith da matriz de relações é:
\[
S_1=(1,2,2),\qquad S_2=S_3=(1,1,2).
\]
Como há cinco geradores e posto três de relações:
\[
H_1(M_1;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2,
\]
\[
H_1(M_2;\mathbb Z)\cong H_1(M_3;\mathbb Z)
\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
O resultado reproduz, por uma construção direta da apresentação, os grupos usados em AH.455/AH.490.

## 3. Consequência para a auditoria de Poincaré

Como os modelos são orientáveis e fechados, \(H_2\cong H^2\), e UCT identifica \(\operatorname{Tor}H^2\) com \(\operatorname{Tor}H_1\). A torção necessária em \(H_2\) é, portanto, \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3.

**Demonstrado:** a abelianização calculada diretamente da apresentação cristalográfica, incluindo \(2g=T(a_i)\).

**Em aberto:** derivar os mapas \(d_2,d_3\) por cadeias e resolver a extensão espectral, sem tomar os grupos \(H_1\) prévios como premissa.
