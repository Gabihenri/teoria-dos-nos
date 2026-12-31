# Etapa 583-CZ.3-AH.7.477-C15 — restrição ao toro e invisibilidade da torção

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7477_c15_translation_restriction.py\`

## 1. Restrição ao subgrupo de translações

A inclusão do subgrupo \(N=\mathbb Z^4\) induz a cobertura finita \(T^4\to M_i\). O cociclo global de AH.476 restringe-se a
\[
c|_N(v,w)=x(v)y(w).
\]
Como \(N\) é abeliano, a classe em \(H^2(N;\mathbb Z)\cong\Lambda^2(\mathbb Z^4)^*\) é representada pela antissimetrização:
\[
c(v,w)-c(w,v)=x(v)y(w)-x(w)y(v)=(x\wedge y)(v,w).
\]
Logo a restrição ao toro recupera exatamente a forma alternada \(x\wedge y\), que é a informação livre já calculada na AH.471.

## 2. Por que a restrição não resolve a torção

O grupo \(H^2(T^4;\mathbb Z)\cong\mathbb Z^6\) é livre de torção. Portanto, qualquer classe torsional de \(H^2(M_i;\mathbb Z)\) se anula ao restringir-se ao toro:
\[
\operatorname{Tor}H^2(M_i;\mathbb Z)
\subseteq
\ker\bigl(H^2(M_i;\mathbb Z)\to H^2(T^4;\mathbb Z)\bigr).
\]
A restrição identifica a projeção livre, mas não distingue os possíveis levantamentos que diferem por um elemento de \(T_i\). Assim, a componente torsional não pode ser recuperada por mais cálculos apenas no subgrupo de translações.

## 3. Consequência metodológica

Para determinar a torção, a próxima computação precisa reter a informação do quociente afim, não apenas a restrição ao recobrimento toroidal. Duas vias adequadas são:
1. construir uma decomposição celular finita de \(T^4\) invariável pela involução afim e descer o complexo ao quociente livre;
2. construir uma resolução integral de \(\Gamma_i\) que preserve o termo de extensão \(g^2=T(a_i)\), e reduzir o cociclo global de AH.476 módulo cobordos.

**Demonstrado:** a restrição do cociclo global é \(x\wedge y\), recuperando a parcela livre; toda a torção de \(H^2(M_i;\mathbb Z)\) é invisível sob restrição a \(T^4\).

**Em aberto:** a componente torsional de \(x_1\smile x_2\). A etapa identifica por que a abordagem restrita ao toro não pode resolvê-la e especifica a informação adicional necessária.
