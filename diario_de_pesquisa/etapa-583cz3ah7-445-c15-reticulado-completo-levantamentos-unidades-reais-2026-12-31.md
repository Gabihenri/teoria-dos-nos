# Etapa 583-CZ.3-AH.7.445-C15 — reticulado completo de levantamentos na base real corrigida

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7445_c15_full_real_unit_lift_lattice.py\`

> **Desambiguação editorial:** AH.7.445 já aparece em registros anteriores. Este documento usa o qualificador C15 e trata dos levantamentos em \(R=\mathbb Z[C_{15}]\) das combinações da base real corrigida \((\xi_2,\xi_4,u_5)\).

## 1. Objetivo e escopo

A AH.7.443-C15 corrigiu a base integral do grupo de unidades reais:
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle.
\]
A AH.7.441-C15 classificou os ajustes por raízes apenas para a família antiga \((\eta_2,\eta_4,u_5)=(\xi_2^2,\xi_4^2,u_5)\). Faltava determinar o reticulado para toda a base real corrigida.

Consideramos os alvos normalizados
\[
(1,1,1,\xi_2^a\xi_4^b u_5^c)
\]
nos componentes de condutores \(1,3,5,15\), permitindo uma raiz da unidade independente em cada componente. Esta etapa classifica exatamente essa família. Não inclui a direção não real \(\lambda=1-\zeta_{15}\), nem pretende determinar sozinha toda a imagem de \(K_1(R)\).

## 2. Redução finita dos expoentes

Já existem levantamentos unitários integrais para
\[
\xi_2^8=\eta_2^4,\qquad
\xi_4^2=\eta_4,\qquad
u_5^8.
\]
Seus inversos também são integrais. Assim, a existência de levantamento após ajustes por raízes depende apenas de
\[
a\pmod8,\qquad b\pmod2,\qquad c\pmod8.
\]
Há \(8\cdot2\cdot8=128\) classes de expoentes. Em cada classe, os quatro componentes admitem
\[
2\cdot6\cdot10\cdot30=3600
\]
escolhas independentes de raízes. A enumeração cobre, portanto,
\[
\boxed{128\cdot3600=460800}
\]
alvos.

A matriz integral de avaliação continua tendo determinante \(30375=3^5 5^3\). O verificador usa a inversa racional multiplicada por esse determinante, reduzindo a integralidade a congruências inteiras exatas; não há aproximação numérica.

## 3. Classificação dos resíduos admissíveis

Os únicos resíduos \((a,b,c)\in\mathbb Z/8\times\mathbb Z/2\times\mathbb Z/8\) com algum levantamento integral são os oito:
\[
\begin{aligned}
&(0,0,0),\ (0,1,4),\\
&(2,0,6),\ (2,1,2),\\
&(4,0,4),\ (4,1,0),\\
&(6,0,2),\ (6,1,6).
\end{aligned}
\]
Para cada um há exatamente 30 ajustes admissíveis. Todos têm a forma
\[
\boxed{
\left(
\epsilon,\,
\epsilon\zeta_3^k,\,
\epsilon\zeta_5^k,\,
\epsilon(-1)^{a/2+b}\zeta_{15}^k
\right),
\quad
\epsilon\in\{\pm1\},\quad k\pmod{15}.
}
\]
As potências das raízes são diagonais: correspondem à mesma potência \(t^k\) nos quatro fatores. O único sinal adicional ocorre no componente de condutor 15 e é determinado pela paridade de \(a/2+b\).

A condição equivalente é
\[
\boxed{
a\equiv0\pmod2,\qquad
c+a-4b\equiv0\pmod8.
}
\]
Logo o reticulado de levantamentos ajustados é
\[
L_{\mathrm{real}}=
\{(a,b,c)\in\mathbb Z^3:
a\equiv0\pmod2,\ c+a-4b\equiv0\pmod8\}.
\]
Uma base é
\[
\boxed{
(2,0,-2),\quad(0,1,4),\quad(0,0,8).
}
\]
O índice é
\[
\boxed{[\mathbb Z^3:L_{\mathrm{real}}]=16.}
\]

## 4. Levantamentos unitários dos três geradores

Os três geradores têm representantes canônicos com o sinal \((-1)^{a/2+b}\) no componente de condutor 15. Na base \(1,t,\ldots,t^{14}\), os polinômios e seus inversos são:

### Gerador \(g_1=(2,0,-2)\): alvo \(-\xi_2^2u_5^{-2}\)

\[
\begin{aligned}
P_1(t)={}&-1-t+t^3+t^4+t^5-t^7-t^8+t^{10}\\
&+t^{11}+t^{12}-t^{14}.
\end{aligned}
\]
Seu inverso tem vetor de coeficientes
\[
(-1,1,-1,1,-1,1,0,0,0,0,1,-1,1,-1,1).
\]

### Gerador \(g_2=(0,1,4)\): alvo \(-\xi_4u_5^4\)

\[
\begin{aligned}
P_2(t)={}&-3-3t-2t^2-t^3+2t^5+3t^6+3t^7\\
&+3t^8+3t^9+2t^{10}-t^{12}-2t^{13}-3t^{14}.
\end{aligned}
\]
Seu inverso tem vetor
\[
(3,-2,2,-2,1,-1,1,0,0,1,-1,1,-2,2,-2).
\]

### Gerador \(g_3=(0,0,8)\): alvo \(u_5^8\)

\[
\begin{aligned}
P_3(t)={}&13+5t-2t^2+4t^3+5t^4-6t^5-10t^6\\
&-2t^7-2t^8-10t^9-6t^{10}+5t^{11}\\
&+4t^{12}-2t^{13}+5t^{14}.
\end{aligned}
\]
Seu inverso tem vetor
\[
(13,-2,5,-10,-2,-6,4,5,5,4,-6,-2,-10,5,-2).
\]

A multiplicação cíclica de cada par \(P_iP_i^{-1}\) é exatamente 1 em \(R\). Portanto os três levantamentos são unidades, não apenas elementos integrais.

Há ainda a identidade integral
\[
\boxed{P_2(t)^2P_3(t)^{-1}=U_4=\eta_4-N,}
\]
que recupera o levantamento de \(\eta_4=\xi_4^2\) já estabelecido na AH.7.436.

## 5. Relação com o reticulado anterior

A família antiga \((\eta_2,\eta_4,u_5)\) corresponde às coordenadas pares \(a,b\) na base \((\xi_2,\xi_4,u_5)\). A interseção de \(L_{\mathrm{real}}\) com essa sub-rede é exatamente o reticulado AH.7.441-C15:
\[
c+2a_{\eta}\equiv0\pmod8,\qquad
a_{\eta},b_{\eta}\in\mathbb Z.
\]
Essa interseção tem índice 2 em \(L_{\mathrm{real}}\). Em particular:
- o índice 8 da AH.7.441-C15 é relativo à família antiga;
- o índice 16 desta etapa é relativo à base integral completa das unidades reais;
- o subreticulado antigo tem índice 32 em \(\mathbb Z^3\) quando expresso na base real corrigida.

A nova direção é \(g_2=(0,1,4)\): permite um expoente ímpar de \(\xi_4\), desde que acompanhado por \(u_5^4\) e pelo ajuste de sinal no componente de condutor 15. A direção pura \(\xi_4\) não passa isoladamente.

## 6. Classificação epistemológica e limites

- **Enumeração exaustiva finita:** 460800 alvos, abrangendo todos os resíduos de expoentes e todas as raízes da unidade independentes.
- **Álgebra exata:** determinante 30375 e teste de integralidade por divisibilidade inteira.
- **Unidades verificadas:** os três geradores e seus inversos são polinômios integrais cuja multiplicação cíclica dá 1.
- **Conclusão:** o reticulado de levantamentos para a base real corrigida, com ajustes de raízes, tem índice 16 e a base exibida.
- **Em aberto:** a direção não real \(\lambda\), o reticulado completo de unidades de \(\mathcal O_{15}\), as colagens globais que determinam a imagem de \(K_1(R)\), e as coordenadas de \([F_3^{(4)}]^{-1}\) numa base integral de \(\operatorname{Wh}(C_{15})\).

Não se faz alegação de originalidade ou prioridade.


## Nota de continuidade — AH.7.446-C15

A ressalva desta etapa sobre as coordenadas de Whitehead foi superada pela AH.7.446-C15, que combinou o reticulado real aqui determinado com o pullback externo e a unidade \(\lambda\), construiu uma base integral \((V_1,V_2,V_3,V_4)\) de \(\operatorname{Wh}(C_{15})\) e obteve \([F_3^{(4)}]=(0,2,0,-3)\). O resultado AH.7.445 continua válido para a subfamília real normalizada e é um dos insumos da classificação global.
