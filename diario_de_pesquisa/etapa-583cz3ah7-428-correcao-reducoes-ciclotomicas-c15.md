# Etapa 583-CZ.3-AH.7.428 — correção das reduções ciclotômicas e limite para C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Auditoria necessária da etapa AH.7.427

A recomputação independente da aritmética em
\[
\mathbb F_{81}=\mathbb F_3[x]/(x^4+x^3+x^2+x+1)
\]
detectou erro nas coordenadas polinomiais e na ordem do subgrupo relatados na etapa AH.7.427. Esta etapa corrige explicitamente os valores; a etapa anterior não deve ser usada para sustentar a ordem 4.

Mantemos
\[
\eta_a=\frac{2-x^a-x^{-a}}{2-x-x^{-1}},\qquad y=1+x.
\]
A redução de \(\zeta_{15}\) em \(\mathbb F_{81}\) é \(x\), com \(x^5=1\), \(x\ne1\). A aritmética é feita reduzindo sempre pelo polinômio \(x^4+x^3+x^2+x+1\).

## 2. Valores corrigidos em F81

Os cálculos exatos dão:
\[
\begin{aligned}
\eta_2&=2+2x^2+2x^3=y^{35},\\
\eta_4&=x^2+x^3=y^{25},\\
\eta_7&=2+2x^2+2x^3=y^{35}.
\end{aligned}
\]
Além disso, \(y\) tem ordem 40. Como
\[
\langle y^{35},y^{25}\rangle
=\langle y^{\gcd(35,25,40)}\rangle
=\langle y^5\rangle,
\]
a imagem gerada pelas três unidades é de ordem
\[
40/\gcd(40,5)=8,
\]
não 4.

Em \(\mathbb F_{25}\), as reduções continuam sendo 1: para a raiz cúbica primitiva \(s\), temos \(s^a+s^{-a}=-1\) quando \(3\nmid a\), e portanto numerador e denominador coincidem.

## 3. Consequência corrigida

A família \(\eta_2,\eta_4,\eta_7\) satisfaz a compatibilidade interna em \(\mathbb F_{25}\) e sua imagem na componente \(\mathbb F_{81}^{\times}\) tem ordem 8. Isso **amplia** o subgrupo explicitamente conhecido na etapa AH.7.424, de ordem 40, para pelo menos o subgrupo gerado por \(y\) e essas unidades; porém \(\eta_2=y^{35}\) e \(\eta_4=y^{25}\) já pertencem a \(\langle y\rangle\), pois ambos são potências de \(y\). Logo não ampliam \(\langle y\rangle\) de ordem 40. A contribuição da família, considerada isoladamente, tem ordem 8 e está contida no grupo de ordem 40.

A conclusão correta permanece: o subgrupo de ordem 80 conhecido na imagem de \(K_1(A)\oplus K_1(B)\to K_1(C_0)\) não é ampliado por esta família. A fronteira segue com ordem divisora de 2; não foi decidido se é trivial.

## 4. O que esta etapa não prova

Os três elementos não foram demonstrados como sistema fundamental de unidades de \(\mathbb Q(\zeta_{15})\). A relação das suas reduções não determina o índice do grupo ciclotômico no grupo completo de unidades, nem a imagem total de \(K_1(B)\). Não se conclui a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

**Estado:** correção aritmética exata; sem execução de script do repositório e sem CI remota.


## Nota de auditoria posterior — 31/12/2026

A correção desta etapa também continha erro. Recalculando diretamente a definição
\[
\eta_a=\frac{2-x^a-x^{-a}}{2-x-x^{-1}}
\]
em \(\mathbb F_3[x]/(\Phi_5(x))\), obtém-se
\[
\eta_2=\eta_7=1+2x^2+2x^3=y^{10},\qquad \eta_4=1.
\]
Em particular, \(\eta_4=1\) porque \(4\equiv-1\pmod5\). A imagem da família é \(\langle y^{10}\rangle\), de ordem 4. Os valores \(y^{35},y^{25},y^{35}\) e a ordem 8 acima ficam formalmente corrigidos; o registro original é preservado como histórico. Ver [auditoria de continuidade AH.7.431](auditoria-continuidade-ah431-colagem-c15-2026-12-31.md).
