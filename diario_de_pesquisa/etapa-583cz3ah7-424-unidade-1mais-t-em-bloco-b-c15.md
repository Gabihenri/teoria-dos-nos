# Etapa 583-CZ.3-AH.7.424 — unidade \(1+t\) no bloco B e limite de ordem 2 para a fronteira C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo

Continuamos da etapa AH.7.423, sem repetir o cálculo das três unidades de Bass de \(A\). O alvo é encontrar uma unidade explícita do outro bloco
\[
B=\mathbb Z[t]/(\Phi_3(t)\Phi_{15}(t))
\]
e calcular sua imagem no anel finito externo
\[
C_0=\mathbb F_3[t]/(t^5-1)\cong\mathbb F_3\times\mathbb F_{81}.
\]

## 2. \(1+t\) é unidade em B

Pela fatoração da etapa AH.7.407,
\[
\Phi_3(t)\Phi_{15}(t)=t^{10}+t^5+1.
\]
A avaliação em \(t=-1\) dá
\[
\Phi_3(-1)\Phi_{15}(-1)=1.
\]
Logo
\[
\operatorname{Res}(1+t,\Phi_3\Phi_{15})=1.
\]
Como os polinômios são comonômicos e o resultante é uma unidade de \(\mathbb Z\), Bézout em \(\mathbb Z[t]\) fornece polinômios \(U,V\in\mathbb Z[t]\) tais que
\[
U(t)(1+t)+V(t)\Phi_3(t)\Phi_{15}(t)=1.
\]
Portanto \(1+t\) é unidade em \(B\). Esta prova não depende de uma suposição sobre a geração do grupo completo de unidades.

## 3. Imagem em C₀

Na componente \(\mathbb F_3\), \(t\mapsto1\), então
\[
1+t\longmapsto2.
\]
Na componente \(\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x))\), \(t\mapsto x\), então
\[
1+t\longmapsto1+x.
\]
Assim, a unidade de B produz o elemento
\[
(2,1+x)\in\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]

A aritmética exata no quociente polinomial \(\mathbb F_3[x]/(x^4+x^3+x^2+x+1)\) dá
\[
\operatorname{ord}(1+x)=40.
\]
Uma verificação compacta é
\[
(1+x)^4=2x^2,\quad
(1+x)^{20}=2,\quad
(1+x)^{40}=1.
\]
Além disso, \((1+x)^{20}\ne1\), \((1+x)^8\ne1\) e \((1+x)^{16}\ne1\); como a ordem divide 40, isso certifica que ela é exatamente 40. (As três desigualdades são verificadas reduzindo os polinômios módulo \(\Phi_5\).)

## 4. Subgrupo levantado pela unidade de B

A unidade \(1+t\) fornece um elemento de ordem 40 em \(K_1(C_0)\), pois a ordem de \((2,1+x)\) é 40. A etapa AH.7.423 já estabeleceu que as unidades de \(A\) levantam
\[
(-1,-1)\in K_1(C_0).
\]
A potência de ordem 20 do elemento \((2,1+x)\) é
\[
(2,1+x)^{20}=(1,-1).
\]
Multiplicando por \((-1,-1)\), obtemos \((-1,1)\). Portanto, o subgrupo gerado por \((2,1+x)\) e \((-1,-1)\) contém dois fatores independentes de ordens 40 e 2:
\[
H''\cong C_{40}\times C_2,\qquad |H''|=80.
\]
Ambos os geradores são imagens de unidades dos blocos A ou B; logo
\[
80\mid|\operatorname{im}\Delta|.
\]

## 5. Novo limite para a fronteira

Como \(|K_1(C_0)|=160\), e a sequência de Mayer–Vietoris dá
\[
|\operatorname{im}\partial|
=\frac{|K_1(C_0)|}{|\operatorname{im}\Delta|},
\]
concluímos
\[
\boxed{|\operatorname{im}\partial|\mid2.}
\]
A ordem da imagem da fronteira é, portanto, 1 ou 2. Não foi ainda demonstrado qual dos dois valores ocorre.

## 6. Classificação e limites

**Demonstrado:** \(1+t\) é unidade em B; sua redução tem ordem 40; junto com \((-1,-1)\), as imagens explícitas de A e B geram subgrupo de ordem 80; a imagem da fronteira tem ordem divisora de 2.

**Ainda aberto:** decidir se \(\operatorname{im}\partial\) é trivial ou de ordem 2; determinar a imagem completa de \(\Delta\); acompanhar as colagens internas; e calcular a classe residual de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

A ordem 40 foi verificada por aritmética finita exata no quociente polinomial. Não foi executado script do repositório nem CI remota nesta etapa.

## 7. Próximo passo

O problema da fronteira externa foi reduzido a uma dicotomia de ordem 1 ou 2. A próxima etapa deve procurar uma unidade ou classe de \(K_1(B)\) cuja redução forneça o elemento que falta, ou provar que a imagem atual já é toda \(K_1(C_0)\). Em paralelo, deve-se evitar confundir a determinação dessa fronteira com a determinação da classe em \(\operatorname{Wh}(C_{15})\), que exige ainda as colagens internas.
