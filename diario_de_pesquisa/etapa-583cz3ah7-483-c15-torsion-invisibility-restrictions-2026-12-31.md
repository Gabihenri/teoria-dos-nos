# Etapa 583-CZ.3-AH.7.483-C15 — limite de detecção torsional das restrições

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7483_c15_torsion_invisibility_restrictions.py\`

## 1. O alvo das restrições

Cada subgrupo \(\langle g,T(b)\rangle\cong\mathbb Z^2\) induz uma restrição
\[
H^2(M_i;\mathbb Z)\longrightarrow H^2(B\mathbb Z^2;\mathbb Z)
\cong\mathbb Z.
\]
O alvo é torsion-free.

## 2. Lema de invisibilidade

Se \(T\) é um grupo de torção e \(f:T\to\mathbb Z\) é homomorfismo, então \(f=0\). De fato, para \(t\in T\), existe \(n>0\) com \(nt=0\); logo \(n f(t)=f(nt)=0\). Como \(\mathbb Z\) não tem torção, \(f(t)=0\).

Aplicado às restrições acima, toda a torção de \(H^2(M_i;\mathbb Z)\) está no núcleo de cada mapa para \(H^2(B\mathbb Z^2;\mathbb Z)\). Isso vale para todos os vetores fixos \(b\), não apenas para a base escolhida.

## 3. Consequência para AH.481–482

As imagens \(\mathbb Z,2\mathbb Z,2\mathbb Z\) e os conúcleos \(0,\mathbb Z/2,\mathbb Z/2\) são dados aritméticos da família de restrições na parte livre. Eles **não** podem ser identificados com a componente torsional do produto cup em \(H^2(M_i;\mathbb Z)\), pois os mapas de restrição considerados anulam toda classe torsional.

Este é um resultado negativo, mas decisivo: continuar refinando apenas restrições a subgrupos \(\mathbb Z^2\) não resolverá a ambiguidade torsional.

## 4. Direção necessária

Para detectar a componente torsional é necessário um alvo com torção ou um cálculo global de cociclos/cobordos no quociente afim. A via adequada é uma resolução celular integral do espaço \(M_i=T^4/\langle f_i\rangle\), com produto de cochains, ou uma resolução integral explícita do grupo cristalográfico que retenha \(g^2=T(a_i)\).

**Demonstrado:** toda homomorfia de um grupo de torção para \(\mathbb Z\) é nula; portanto, as restrições usadas nas AH.480–482 não detectam torção em \(H^2\).

**Em aberto:** componente torsional global do produto cup.
