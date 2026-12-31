# Etapa 583-CZ.3-AH.7.479-C15 — restrição ao subgrupo afim cíclico (versão corrigida)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7479_c15_affine_subgroup_restriction.py\`

## 1. Subgrupo distinguido

Como \(g^2=T(a_i)\), temos
\[
\langle g,T(a_i)\rangle=\langle g\rangle\cong\mathbb Z.
\]
Não se trata de um grupo livre abeliano de posto dois. Portanto, \(H^2(\langle g\rangle;\mathbb Z)=0\), e a restrição de qualquer produto de grau dois é cohomologicamente nula.

## 2. Valores corrigidos das classes de grau um

Com \(p=x(a_i)/2\), \(q=y(a_i)/2\), os valores são:
- M1: \((p,q)=(1,0)\);
- M2: \((p,q)=(0,1)\);
- M3: \((p,q)=(0,-1)\).

A entrada M3 é negativa porque \(y=(3,-2,2,-1)\) e \(a_3=e_2\), logo \(y(a_3)=-2\). A versão anterior registrava incorretamente \(q=1\); o verificador agora testa o valor exato.

## 3. Conclusão e limite

A restrição ao subgrupo cíclico é nula nos três modelos. Isso não determina a classe global em \(H^2(M_i;\mathbb Z)\), pois a informação torsional exige considerar conjuntamente direções de translação independentes. A AH.480 faz esse avanço por um subgrupo abeliano de posto dois.

**Demonstrado:** identificação do subgrupo cíclico e valores \((p,q)\) corrigidos.

**Em aberto:** componente torsional global de \(x_1\smile x_2\).
