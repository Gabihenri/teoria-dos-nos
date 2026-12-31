# Etapa 583-CZ.3-AH.7.482-C15 — núcleo e conúcleo do funcional de restrição

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7482_c15_restriction_kernel_cokernel.py\`

## 1. Funcional integral

Na base integral \(B_i=(a_i,b_i)\) de \(\Lambda_i^+\), a AH.481 obteve:
\[
\ell_1=(0,1),\qquad \ell_2=(0,-2),\qquad \ell_3=(0,2).
\]
Logo, para \(m,n\in\mathbb Z\),
\[
\ell_i(ma_i+nb_i)=d_i n,
\quad d_1=1,\ d_2=-2,\ d_3=2.
\]

## 2. Núcleo, imagem e conúcleo

O núcleo é exatamente:
\[
\ker\ell_i=\mathbb Z a_i
\]
nos três modelos. As imagens são \(\mathbb Z,2\mathbb Z,2\mathbb Z\). Considerando \(\ell_i:\Lambda_i^+\to\mathbb Z\), os conúcleos são:
\[
\operatorname{coker}\ell_1=0,\qquad
\operatorname{coker}\ell_2\cong\mathbb Z/2,\qquad
\operatorname{coker}\ell_3\cong\mathbb Z/2.
\]

A direção \(a_i\) é justamente a translação quadrada do gerador afim \(g\), pois \(g^2=T(a_i)\). O funcional ignora essa direção e mede apenas a segunda direção fixa \(b_i\).

## 3. Interpretação e cautela

O conúcleo \(\mathbb Z/2\) em M2 e M3 é uma obstrução aritmética à sobrejetividade do funcional de restrição na rede fixa. Não se deve identificá-lo automaticamente com a torção de \(H^2(M_i;\mathbb Z)\): são grupos construídos de mapas diferentes. A etapa localiza o fator 2, mas ainda não o identifica com a componente torsional do produto cup global.

**Demonstrado:** núcleo, imagem e conúcleo do funcional nas três redes fixas.

**Em aberto:** ligação canônica entre esse conúcleo e a classe global em \(H^2\).
