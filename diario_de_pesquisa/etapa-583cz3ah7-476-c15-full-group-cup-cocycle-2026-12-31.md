# Etapa 583-CZ.3-AH.7.476-C15 — cociclo cup na lei de grupo completa

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7476_c15_full_group_cup_cocycle.py\`

## 1. Lei normalizada do grupo

Escrevemos os elementos do grupo cristalográfico na forma normal \(T(v)g^\epsilon\), com \(v\in\mathbb Z^4\) e \(\epsilon\in\{0,1\}\). A apresentação afim implica
\[
(v,\epsilon)(w,\delta)=
\bigl(v+H^\epsilon w+\epsilon\delta a,\;
\epsilon+\delta\pmod2\bigr),
\]
pois \(g^2=T(a)\) e \(Ha=a\).

Se \(x\) é um covetor integral \(H^T\)-invariante e \(p=x(a)/2\in\mathbb Z\), então
\[
\varphi_x(v,\epsilon)=x(v)+\epsilon p
\]
é um homomorfismo \(\Gamma\to\mathbb Z\). De fato, a invariância dá \(x(H^\epsilon w)=x(w)\), e o termo \(\epsilon\delta a\) contribui \(2\epsilon\delta p\), exatamente a soma dos termos \(\epsilon p+\delta p\) quando \(\epsilon=\delta=1\).

## 2. Cociclo de cup

Para os dois homomorfismos \(\varphi_x,\varphi_y\), o cociclo inhomogêneo é
\[
c((v,\epsilon),(w,\delta))
=\varphi_x(v,\epsilon)\,\varphi_y(w,\delta).
\]
A identidade de cociclo é
\[
c(h,k)-c(gh,k)+c(g,hk)-c(g,h)=0.
\]
Ela segue diretamente da aditividade de \(\varphi_x,\varphi_y\):
\[
\varphi_x(gh)=\varphi_x(g)+\varphi_x(h),\quad
\varphi_y(hk)=\varphi_y(h)+\varphi_y(k).
\]
Assim, não é apenas uma matriz de valores em geradores: a fórmula define um 2-cociclo em todos os pares de elementos do grupo.

## 3. Verificação exata

O verificador checa as condições \(Ha=a\), \(H^Tx=x\), \(H^Ty=y\), a integralidade de \(x(a)/2,y(a)/2\), a lei de multiplicação e a identidade do cociclo em uma família determinística de formas normais. A prova geral da identidade é algébrica, como acima; a enumeração é uma auditoria computacional adicional.

**Demonstrado:** os representantes explícitos de AH.475 estendem-se a 2-cociclos bem definidos em todo \(\Gamma_i\), e não apenas a tabelas de valores nos geradores.

**Em aberto:** determinar a classe desses cociclos modulo cobordos em uma resolução integral/celular e, em particular, sua componente no subgrupo \(T_i\subset H^2(M_i;\mathbb Z)\).
