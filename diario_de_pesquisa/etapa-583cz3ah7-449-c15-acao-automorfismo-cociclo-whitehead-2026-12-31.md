# Etapa 583-CZ.3-AH.7.449-C15 — ação dos multiplicadores em \(\operatorname{Wh}(C_{15})\) e cociclo da torção

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7449_c15_whitehead_automorphism_cocycle.py\`

> **Desambiguação editorial:** já existe uma AH.7.449 de 17/12/2026 em outro tema. Este registro usa o qualificador C15 e trata da ação dos automorfismos de \(C_{15}\) na base integral de Whitehead construída na AH.7.446-C15.

## 1. Pergunta

A AH.7.447-C15 encontrou torção não nula para os multiplicadores \(4\) e \(11\), embora ambos tenham ordem 2 no grupo de unidades módulo 15. Isso não contradiz o fato de que a composição de duas autoequivalências de multiplicador 4 é homotópica à identidade: a torção da composição envolve a ação induzida pelo automorfismo do grupo fundamental.

Esta etapa calcula essa ação na base integral \(([V_1],[V_2],[V_3],[V_4])\) e verifica a identidade de cociclo da torção.

## 2. Automorfismo induzido por \(t\mapsto t^4\)

Seja
\[
\sigma_4:R=\mathbb Z[C_{15}]\longrightarrow R,
\qquad t\longmapsto t^4.
\]
A ação correspondente em \(\operatorname{Wh}(C_{15})\) é obtida aplicando \(\sigma_4\) aos representantes unitários da base AH.7.446-C15.

Na base ciclotômica real,
\[
\xi_2=-t^7-t^8,\qquad
\xi_4=-t^6(1+t+t^2+t^3),\qquad
u_5=1+t^3+t^{12}.
\]
A redução exata em \(\mathbb Z[t]/(\Phi_{15})\) fornece
\[
\boxed{
\begin{aligned}
\sigma_4(\xi_2)&=-\xi_2^{-1}u_5^2,\\
\sigma_4(\xi_4)&=\xi_4^{-1},\\
\sigma_4(u_5)&=u_5.
\end{aligned}}
\]
No bloco \(A\), a unidade fundamental \(\varphi=1+\zeta_5+\zeta_5^{-1}\) é fixa, pois \(t\mapsto t^4=t^{-1}\) no componente de condutor 5. A unidade \(\alpha=(-1,\varphi^2)\) também é fixa.

Recordando os geradores compatíveis do bloco \(B\),
\[
\beta_1=(1,\xi_2),\qquad
\beta_2=(-1,\xi_4),\qquad
\beta_3=(-1,u_5^2),
\]
as identidades anteriores implicam, módulo a torção \(\{\pm C_{15}\}\),
\[
\alpha\mapsto\alpha,\qquad
\beta_1\mapsto\beta_1^{-1}\beta_3,\qquad
\beta_2\mapsto\beta_2^{-1},\qquad
\beta_3\mapsto\beta_3.
\]

## 3. Matriz na base integral de Whitehead

As unidades \(V_1,\ldots,V_4\) da AH.7.446-C15 correspondem, módulo torção, aos vetores de expoentes
\[
(3,2,0,0),\quad(6,0,1,0),\quad
(3,0,0,1),\quad(4,0,0,0)
\]
na base \((\alpha,\beta_1,\beta_2,\beta_3)\).

Aplicando \(\sigma_4\) diretamente aos polinômios em \(R\), obtêm-se as identidades integrais
\[
\boxed{
\begin{aligned}
\sigma_4(V_1)&=V_1^{-1}V_3^2,\\
\sigma_4(V_2)&=V_2^{-1}V_4^3,\\
\sigma_4(V_3)&=V_3,\\
\sigma_4(V_4)&=V_4.
\end{aligned}}
\]
Portanto a matriz da ação, com colunas dadas pelas imagens dos vetores da base, é
\[
\boxed{
M_4=
\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix}.
}
\]
A multiplicação matricial verifica
\[
M_4^2=I_4.
\]
Os autovalores são \((-1,-1,1,1)\). A involução \(t\mapsto t^{-1}\) fixa cada \(V_i\), pois os quatro representantes são simétricos no anel cíclico. Logo
\[
M_1=M_{14}=I_4,\qquad M_{11}=M_4.
\]

## 4. A torção da AH.7.447 é um vetor antissimétrico

A torção dos multiplicadores \(4\) e \(11\), na convenção da AH.7.447-C15, é
\[
v=\tau_4=\tau_{11}=(0,-2,0,3).
\]
A ação calculada satisfaz
\[
\boxed{M_4v=(0,2,0,-3)=-v.}
\]
Isso explica como uma autoequivalência cuja classe de homotopia tem ordem 2 pode ter torção não nula de ordem infinita: ao compor a equivalência consigo mesma, a segunda cópia da torção é transportada por \(M_4\) e cancela a primeira.

## 5. Verificação da identidade de cociclo

Para autoequivalências \(f,g\), a fórmula de composição da torção é
\[
\tau(g\circ f)=\tau(g)+g_*\tau(f),
\]
com a ação de \(g_*\) na identificação escolhida de \(\operatorname{Wh}(C_{15})\).

No grupo de multiplicadores
\[
G=\{1,4,11,14\}\subset(\mathbb Z/15)^\times,
\]
definimos
\[
\tau_1=\tau_{14}=0,\qquad
\tau_4=\tau_{11}=v,
\]
e
\[
M_1=M_{14}=I,\qquad M_4=M_{11}=M_4.
\]
O verificador testa as 16 combinações \((g,h)\in G\times G\) e confirma exatamente
\[
\boxed{\tau_{gh}=\tau_g+M_g\tau_h.}
\]
Em particular,
\[
\tau_{4^2}=0=\tau_4+M_4\tau_4=v-v.
\]
A identidade é coerente com \(4^2\equiv1\pmod{15}\), com a classificação homotópica AH.7.418 e com as coordenadas integrais AH.7.446-C15.

## 6. Classificação epistemológica

**Demonstrado por identidades polinomiais exatas:**
1. as imagens de \(\xi_2,\xi_4,u_5\) sob \(t\mapsto t^4\);
2. as imagens de \(V_1,\ldots,V_4\) sob o automorfismo;
3. a matriz \(M_4\), sua involutividade e a ação sobre a torção;
4. a identidade de cociclo para todas as 16 combinações dos multiplicadores.

**Limites:** a etapa calcula a ação do subgrupo de automorfismos \(\{1,4,11,14\}\) relevante às autoaplicações de grau \(+1\). Não classifica a ação de todo \((\mathbb Z/15)^\times\) sobre \(\operatorname{Wh}(C_{15})\), nem generaliza o cociclo para outros grupos cíclicos.

O verificador \`verificadores/ah7449_c15_whitehead_automorphism_cocycle.py\` usa apenas a biblioteca padrão e aritmética inteira exata.

Não se faz alegação de originalidade ou prioridade.
