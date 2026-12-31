# Etapa 583-CZ.3-AH.7.474-C15 — cociclo explícito do produto de grau um

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7474_c15_explicit_cup_cocycle.py\`

## 1. Modelo do grupo

Para cada quociente afim \(M_i=T^4/\langle f_i\rangle\), o grupo cristalográfico tem a apresentação de extensão
\[
\Gamma_i=\langle T(v),g\mid T(v)T(w)=T(v+w),\quad
gT(v)g^{-1}=T(H_iv),\quad g^2=T(a_i)\rangle.
\]
Uma classe integral de grau um é um homomorfismo \(\varphi:\Gamma_i\to\mathbb Z\). Se sua restrição às translações é dada pelo covetor \(x\), a relação \(g^2=T(a_i)\) força
\[
\varphi(g)=\frac{x(a_i)}2.
\]
A condição de paridade \(x(a_i)\equiv0\pmod2\) foi verificada nas bases de AH.7.458.

## 2. Representantes cociclos

Sejam \(\varphi,\psi\in H^1(\Gamma_i;\mathbb Z)=\operatorname{Hom}(\Gamma_i,\mathbb Z)\). O produto cup é representado no complexo de cochains de grupo pelo 2-cociclo normalizado
\[
c_{\varphi,\psi}(u,v)=\varphi(u)\psi(v).
\]
A identidade de cociclo segue diretamente da propriedade de homomorfismo:
\[
c(v,w)-c(uv,w)+c(u,vw)-c(u,v)=0.
\]
Assim, não precisamos inferir o produto a partir apenas da página associada graduada: temos agora um representante explícito em cochains.

Os valores dos homomorfismos nos geradores \((T_1,T_2,T_3,T_4,g)\) são:
\[
\begin{array}{c|c|c|c}
&\varphi(g)&\psi(g)&(\varphi(T_j)),(\psi(T_j))\\\hline
M_1&1&0&(2,0,2,0),(0,3,0,1)\\
M_2&0&1&(3,0,2,0),(0,2,0,2)\\
M_3&1&1&(3,0,2,1),(3,-2,2,-1)
\end{array}
\]
Esses valores corrigem uma simplificação que seria incorreta: em geral, o valor do homomorfismo no levantamento \(g\) não é zero; ele é determinado por \(g^2=T(a_i)\).

## 3. Limite exato da etapa

A matriz de valores \(c_{\varphi,\psi}(s_j,s_k)\) nos cinco geradores foi calculada exatamente pelo verificador. Isso fornece o cociclo representante, mas não suas coordenadas em \(H^2(\Gamma_i;\mathbb Z)\). Para extrair a componente torsional, ainda é necessário resolver a equivalência por cobordos no complexo de cochains (ou transportar o cociclo para um complexo celular finito equivalente).

**Demonstrado nesta etapa:** fórmula do cociclo, valores dos homomorfismos em \(g\), restrições \(g^2=T(a_i)\) e matrizes de valores nos geradores.

**Ainda em aberto:** redução do cociclo a uma base integral de \(H^2\) e determinação da componente em \(T_i\). Não se declara resolvido o produto torsional.
