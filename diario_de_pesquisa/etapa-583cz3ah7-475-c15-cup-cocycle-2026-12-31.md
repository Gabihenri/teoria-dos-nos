# Etapa 583-CZ.3-AH.7.475-C15 — cociclo explícito do produto de grau um

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7475_c15_explicit_cup_cocycle.py\`

## 1. Modelo do grupo

Para cada quociente afim \(M_i=T^4/\langle f_i\rangle\), o grupo cristalográfico tem a apresentação de extensão
\[
\Gamma_i=\langle T(v),g\mid T(v)T(w)=T(v+w),\
gT(v)g^{-1}=T(H_iv),\ g^2=T(a_i)\rangle.
\]
Uma classe integral de grau um é um homomorfismo \(\varphi:\Gamma_i\to\mathbb Z\). Se sua restrição às translações é o covetor \(x\), então
\[
\varphi(g)=x(a_i)/2,
\]
pela relação \(g^2=T(a_i)\). A paridade necessária foi verificada nas bases de AH.458.

## 2. Cociclo representante

Para \(\varphi,\psi\in H^1(\Gamma_i;\mathbb Z)\), o produto cup é representado pelo 2-cociclo normalizado
\[
c_{\varphi,\psi}(u,v)=\varphi(u)\psi(v).
\]
A identidade de cociclo decorre da propriedade de homomorfismo. Os valores nos geradores \((T_1,T_2,T_3,T_4,g)\) são:
\[
\begin{array}{c|c|c}
&\varphi&\psi\\\hline
M_1&(2,0,2,0,1)&(0,3,0,1,0)\\
M_2&(3,0,2,0,0)&(0,2,0,2,1)\\
M_3&(3,0,2,1,1)&(3,-2,2,-1,1)
\end{array}
\]
Em particular, não se pode presumir que os valores em \(g\) sejam nulos.

## 3. Limite

O verificador calcula exatamente a matriz \(c(s_j,s_k)\) nos cinco geradores. Isso fornece um representante explícito do produto, mas não suas coordenadas em \(H^2(\Gamma_i;\mathbb Z)\). Para identificar a componente torsional, falta resolver a equivalência por cobordos num complexo de cochains finito equivalente ou numa resolução integral explícita.

**Demonstrado:** valores dos homomorfismos nos geradores, compatibilidade com \(g^2=T(a_i)\) e matriz do cociclo representante.

**Em aberto:** redução do cociclo a uma base integral de \(H^2\) e componente em \(T_i\). A etapa não declara resolvido o produto torsional.
