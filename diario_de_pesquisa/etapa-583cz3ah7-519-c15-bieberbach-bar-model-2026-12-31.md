# Etapa 583-CZ.3-AH.7.519-C15 — identificação global: os quocientes afins são espaços \(K(\Gamma,1)\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7519_c15_bieberbach_bar_model.py\`

## 1. Correção conceitual da lacuna anterior

A AH.457 já estabeleceu que cada \(M_i\) é um quociente livre afim \(T^4/\langle f_i\rangle\), com
\[
f_i([x])=[H_ix+a_i/2],\quad H_i^2=I,\quad H_ia_i=a_i.
\]
Levantando a ação ao recobrimento universal \(\mathbb R^4\), obtemos o grupo
\[
\Gamma_i=\langle T(v),g\mid T(v)T(w)=T(v+w),\
gT(v)g^{-1}=T(H_iv),\ g^2=T(a_i)\rangle,
\]
onde \(g(x)=H_ix+a_i/2\).

Como a ação afim sobre \(T^4\) é livre, o grupo de transformações levantadas age livremente em \(\mathbb R^4\); é discreto e cocompacto porque contém a rede \(\mathbb Z^4\) com índice finito. Logo \(\Gamma_i\) é um grupo cristalográfico sem torção (grupo de Bieberbach) e
\[
M_i\cong\mathbb R^4/\Gamma_i.
\]
O espaço \(\mathbb R^4\) é contrátil e a ação é livre e propriamente descontínua. Portanto \(M_i\) é um espaço \(K(\Gamma_i,1)\).

## 2. Consequência para o complexo bar

O complexo bar normalizado de \(\Gamma_i\) é uma resolução livre que calcula \(H^*(\Gamma_i;A)\). Pela equivalência \(M_i\simeq B\Gamma_i\), temos
\[
\boxed{H^*(M_i;A)\cong H^*(\Gamma_i;A)}
\]
para \(A=\mathbb Z,\mathbb F_2\), e o produto cup dos cociclos bar é o produto cup global do espaço.

Assim, as cadeias e cociclos bar das AH.475–518 não são apenas dados do 2-esqueleto de uma apresentação quando interpretados no bar completo: são representantes no modelo global \(B\Gamma_i\). A ressalva que permanece é outra: é necessário demonstrar que a família finita de ciclos testada gera \(H_2(\Gamma_i;\mathbb F_2)\), ou complementar a família até obter uma base.

## 3. Verificação algébrica

O verificador confirma exatamente, para os três modelos, \(H_i^2=I\), \(\det H_i=\pm1\) e \(H_ia_i=a_i\), que garantem a identidade da extensão afim \(g^2=T(a_i)\). A liberdade da ação no toro é o resultado geométrico previamente estabelecido na AH.457 e é explicitamente usado como hipótese nesta etapa, não inferido apenas das identidades matriciais.

**Demonstrado:** o modelo bar é global para \(M_i\), sob a ação afim livre já estabelecida. A necessidade de uma base geradora de ciclos de grau dois permanece.

Verificador: \`verificadores/ah7519_c15_bieberbach_bar_model.py\`.
