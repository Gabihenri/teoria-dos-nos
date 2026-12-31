# Etapa 583-CZ.3-AH.7.479-C15 — restrição ao subgrupo afim distinguido

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7479_c15_affine_subgroup_restriction.py\`

## 1. Subgrupo distinguido

Considere \(A=T(a_i)\) e o gerador afim \(g\), com \(g^2=A\) e \(H_i a_i=a_i\). O subgrupo \(\langle g,A\rangle=\langle g\rangle\) é cíclico infinito, não um grupo livre abeliano de posto dois: a relação \(A=g^2\) identifica os geradores. Esta observação corrige a descrição inicial que poderia sugerir duas direções independentes.

A restrição do cociclo de AH.476 a \(\langle g\rangle\cong\mathbb Z\) é necessariamente cohomologicamente trivial em grau dois, pois \(H^2(\mathbb Z;\mathbb Z)=0\).

## 2. Valores explícitos

Escrevendo \(p=x(a_i)/2\) e \(q=y(a_i)/2\), temos:
- M1: \((p,q)=(1,0)\);
- M2: \((p,q)=(0,1)\);
- M3: \((p,q)=(0,1)\).

Logo, em cada modelo, uma das duas homomorfias \(\varphi,\psi\) se anula sobre todo o subgrupo cíclico \(\langle g\rangle\). Em particular, o cociclo \(c(g,h)=\varphi(g)\psi(h)\) restringe-se identicamente a zero nesse subgrupo.

## 3. Conclusão

A relação afim \(g^2=T(a_i)\), isoladamente, não detecta o produto cup em grau dois. O cálculo confirma que a componente torsional não pode ser determinada examinando apenas o subgrupo cíclico gerado por \(g\). É necessário um cálculo global que envolva também translações independentes e a identificação celular no quociente.

**Demonstrado:** a restrição do produto cup a \(\langle g\rangle\cong\mathbb Z\) é zero nos três modelos.

**Em aberto:** componente torsional global de \(x_1\smile x_2\).
