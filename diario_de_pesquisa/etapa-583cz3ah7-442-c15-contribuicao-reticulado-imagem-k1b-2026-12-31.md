# Etapa 583-CZ.3-AH.7.442-C15 — contribuição do reticulado ajustado à imagem externa de \(K_1(B)\)

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7442_c15_internal_pullback_image.py\`

> **Desambiguação editorial:** o identificador AH.7.442 já foi utilizado em outros registros. Este documento é especificamente AH.7.442-C15.

## 1. Objetivo e limite

A AH.7.441-C15 classificou os expoentes \((a,b,c)\) para os quais existe levantamento integral após ajustes independentes por raízes da unidade. Nesta etapa relacionamos os levantamentos obtidos com o pullback interno
\[
B=\mathbb Z[\zeta_3]\times_D\mathbb Z[\zeta_{15}],
\qquad D\cong\mathbb F_{25},
\]
e com a redução externa
\[
B\longrightarrow C_0=\mathbb F_3\times\mathbb F_{81}.
\]

A meta é determinar a contribuição deste subgrupo específico à imagem externa de \(K_1(B)\). Não se pretende calcular toda a imagem de \(K_1(B)\), nem a imagem total de \(\Delta:K_1(A)\oplus K_1(B)\to K_1(C_0)\).

## 2. O reticulado fornece unidades compatíveis no pullback interno

Para
\[
c+2a\equiv0\pmod8,
\]
considere
\[
V=(-1)^a\eta_2^a\eta_4^b u_5^c
\in\mathbb Z[\zeta_{15}]^\times.
\]
As reduções em \(D=\mathbb F_{25}\), com \(s^2+s+1=0\), são
\[
\bar\eta_2=\bar\eta_4=1,\qquad \bar u_5=3.
\]
O elemento \(3\in\mathbb F_5^\times\) tem ordem 4 e \(3^2=-1\). Como \(c+2a\equiv0\pmod8\), temos \(c\) par e \(a+c/2\equiv0\pmod4\). Assim,
\[
\bar V=(-1)^a3^c=(-1)^{a+c/2}=1.
\]
Logo as unidades \(1\in\mathbb Z[\zeta_3]^\times\) e \(V\in\mathbb Z[\zeta_{15}]^\times\) têm a mesma redução em \(D\). Pelo pullback de Milnor, determinam uma unidade de \(B\).

O argumento também vale para o inverso. Portanto, todo gerador do reticulado ajustado é representado por uma unidade efetiva de \(B\), não apenas por um par de classes formais.

## 3. A redução externa da parte normalizada é trivial

Na componente \(\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x))\), ponha \(y=1+x\). As reduções corrigidas são
\[
\bar\eta_2=y^{10},\qquad
\bar\eta_4=1,\qquad
\bar u_5=y^{15},\qquad
-1=y^{20},
\]
com \(\operatorname{ord}(y)=40\).

Consequentemente,
\[
\bar V
=y^{20a}\,y^{10a}\,y^{15c}
=y^{30a+15c}
=y^{15(2a+c)}
=1,
\]
pois \(2a+c\) é múltiplo de 8 e \(15\cdot8=120\) é múltiplo de 40. Na coordenada \(\mathbb F_3\), a componente \(\mathbb Z[\zeta_3]\) é 1. Portanto
\[
\boxed{(1,V)\longmapsto(1,1)\in C_0^\times.}
\]
Toda a parte normalizada do reticulado está no núcleo da redução externa.

## 4. Efeito dos ajustes por raízes da unidade

A AH.7.441-C15 mostrou que os ajustes admissíveis são
\[
\left(\epsilon,\epsilon\zeta_3^k,
\epsilon\zeta_5^k,\epsilon(-1)^a\zeta_{15}^k\right),
\qquad
\epsilon\in\{\pm1\},\quad k\pmod{15}.
\]
No pullback interno, isso corresponde ao par
\[
\left(\epsilon\zeta_3^k,\,
\epsilon\zeta_{15}^k V\right).
\]
As reduções em \(D\) coincidem, pois \(\zeta_3\) e \(\zeta_{15}\) reduzem ambas a \(s\), e \(V\) reduz a 1.

Na redução externa, a imagem é
\[
(\epsilon,\epsilon x^k),
\qquad k\pmod{15}.
\]
Como \(x\) tem ordem 5, o subgrupo obtido é
\[
H_\mu=\langle(-1,-1),(1,x)\rangle
\subseteq\mathbb F_3^\times\times\mathbb F_{81}^\times,
\]
e tem ordem \(2\cdot5=10\).

## 5. Comparação com a imagem proveniente de \(A\)

No outro bloco do pullback externo,
\[
A=\mathbb Z[t]/(t^5-1),
\]
as unidades \(-1\) e \(t\) reduzem exatamente a
\[
-1\longmapsto(-1,-1),\qquad
t\longmapsto(1,x).
\]
Logo \(H_\mu\) já está contido na imagem de \(K_1(A)\to K_1(C_0)\).

Concluímos que o subgrupo de \(K_1(B)\) construído a partir do reticulado ajustado e de todos os seus ajustes admissíveis por raízes da unidade tem imagem externa exatamente \(H_\mu\), já contida na imagem proveniente de \(A\). Portanto, **esse subgrupo não amplia a imagem de \(\Delta\)** e, isoladamente, não reduz o quociente que controla a fronteira externa.

A conclusão é deliberadamente limitada: outros elementos de \(K_1(B)\), fora do subgrupo descrito, ainda podem ampliar a imagem de \(\Delta\).

## 6. Verificação exata

O verificador \`verificadores/ah7442_c15_internal_pullback_image.py\` usa somente a biblioteca padrão e aritmética em corpos finitos:
- em \(\mathbb F_{25}\), verifica \(\bar\eta_2=\bar\eta_4=1\), \(\bar u_5=3\) e a compatibilidade para todos os 32 resíduos admissíveis;
- em \(\mathbb F_{81}\), verifica \(\eta_2=y^{10}\), \(\eta_4=1\), \(u_5=y^{15}\) e \(\operatorname{ord}(y)=40\);
- verifica que a imagem do subgrupo de raízes é \(H_\mu\), de ordem 10.

**Classificação:** demonstração algébrica de compatibilidade no pullback; cálculo exato da imagem externa do subgrupo considerado; não é cálculo da imagem completa de \(K_1(B)\).

## 7. Próxima lacuna

A imagem completa de \(K_1(B)\) exige controlar todas as unidades de \(\mathbb Z[\zeta_{15}]\) sujeitas à compatibilidade em \(D\), e não apenas a base de unidades reais e as raízes da unidade. A etapa seguinte deve combinar a descrição estrutural da AH.7.426 com a base integral de unidades reais da AH.7.436, identificar o núcleo da redução em \(\mathbb F_{25}^\times\) e calcular sua imagem em \(\mathbb F_{81}^\times\).

A classe de \(F_3^{(4)}\) permanece não trivial e de ordem infinita em \(\operatorname{Wh}(C_{15})\), conforme AH.7.432. Esta etapa não determina suas coordenadas integrais.


## Nota de escopo — AH.7.443–445-C15

O subgrupo analisado aqui é gerado pela família antiga \((\eta_2,\eta_4,u_5)\) e suas raízes compatíveis. A AH.7.443-C15 mostrou que essa família tem índice 4 no grupo de unidades reais; a AH.7.445-C15 determinou o reticulado maior de levantamentos na base \((\xi_2,\xi_4,u_5)\). A conclusão desta etapa — que o subgrupo antigo reduz a \(H_\mu\) e não amplia sozinho \(\operatorname{im}\Delta\) — permanece correta, mas não descreve toda a contribuição das unidades reais. A unidade \(\xi_2\) e a direção \(\xi_4u_5^4\) devem ser incluídas ao estudar a imagem completa.
