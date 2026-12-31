# Etapa 583-CZ.3-AH.7.427 — reduções das unidades reais ciclotômicas no caso C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Controle de continuidade

A etapa AH.7.426 já identificou estruturalmente
\[
K_1(B)\cong\ker\bigl[\mu_6\times\mathcal O_{15}^{\times}
\longrightarrow\mathbb F_{25}^{\times}\bigr],
\qquad
\mathcal O_{15}=\mathbb Z[\zeta_{15}],
\]
mas deixou em aberto a imagem simultânea das unidades de \(\mathcal O_{15}\) nos resíduos \(\mathbb F_{25}\) e \(\mathbb F_{81}\). Esta etapa calcula uma família canônica de unidades reais ciclotômicas; não repete a enumeração das unidades de Bass nem das unidades \((1+t^k)/(1+t)\) já tratadas nas etapas AH.7.423–425.

## 2. Unidades reais ciclotômicas

Para \(a\) coprimo com 15, considere
\[
\eta_a=
\frac{(1-\zeta_{15}^{a})(1-\zeta_{15}^{-a})}
{(1-\zeta_{15})(1-\zeta_{15}^{-1})}
=
\frac{2-\zeta_{15}^{a}-\zeta_{15}^{-a}}
{2-\zeta_{15}-\zeta_{15}^{-1}}.
\]
São unidades reais ciclotômicas. Como \(\eta_{-a}=\eta_a\) e \(\eta_{15-a}=\eta_a\), representantes não redundantes podem ser tomados em \(a=2,4,7\), além de \(a=1\), para o qual \(\eta_1=1\).

As reduções relevantes são:
- em \(D\cong\mathbb F_{25}\), a imagem de \(\zeta_{15}\) é uma raiz primitiva cúbica \(s\), com \(s^2+s+1=0\);
- em \(\mathbb F_{81}\), a imagem é uma raiz primitiva quinta \(x\), com \(x^4+x^3+x^2+x+1=0\).

## 3. Cálculo exato das reduções

Em \(\mathbb F_{25}\), para \(a=2,4,7\), a avaliação dá
\[
\overline{\eta}_a=
\frac{2-s^a-s^{-a}}{2-s-s^{-1}}=1.
\]
Com efeito, para qualquer \(a\) coprimo com 3, \(s^a+s^{-a}=s+s^{-1}=-1\).

Em \(\mathbb F_{81}\), escrevendo os elementos na base \((1,x,x^2,x^3)\) sobre \(\mathbb F_3\), obtém-se:
\[
\begin{array}{c|c}
a&\overline{\eta}_a\text{ em }\mathbb F_{81}\\ \hline
2&1+2x^2+2x^3\\
4&1\\
7&1+2x^2+2x^3
\end{array}
\]
Se \(y=1+x\), então a aritmética no quociente \(\mathbb F_3[x]/(x^4+x^3+x^2+x+1)\) fornece
\[
y^{10}=y^{50}=1+2x^2+2x^3,
\qquad y^{40}=1.
\]
Além disso, \(y\) tem ordem 40. Portanto
\[
\overline{\eta}_2=\overline{\eta}_7=y^{10},
\qquad
\overline{\eta}_4=1.
\]
A imagem do subgrupo gerado por estas três unidades reais ciclotômicas em \(\mathbb F_{81}^{\times}\) é exatamente \(\langle y^{10}\rangle\), de ordem 4, e está contida no subgrupo \(\langle1+x\rangle\) de ordem 40 já obtido nas etapas anteriores.

## 4. Consequência para a colagem de K₁(B)

As três unidades reduzem-se a 1 em \(\mathbb F_{25}\). Logo, combinadas com a unidade 1 de \(\mathcal O_3\), elas satisfazem a condição de compatibilidade do núcleo de AH.7.426. Sua contribuição conhecida à segunda coordenada de \(K_1(C_0)=\mathbb F_3^{\times}\times\mathbb F_{81}^{\times}\) tem ordem 4 e já está contida no subgrupo de ordem 40 produzido por \(1+t\) na etapa AH.7.424.

Assim, esta família não aumenta o subgrupo conhecido de ordem 80 na imagem de
\[
K_1(A)\oplus K_1(B)\longrightarrow K_1(C_0).
\]
Em particular, a fronteira continua com ordem divisora de 2; esta etapa não decide se sua ordem é 1 ou 2.

## 5. Limites e próximo passo

**Demonstrado nesta etapa:** as reduções exatas de \(\eta_2,\eta_4,\eta_7\) nos dois corpos finitos; compatibilidade trivial em \(\mathbb F_{25}\); contribuição de ordem 4 em \(\mathbb F_{81}\), já contida em \(\langle1+x\rangle\).

**Não demonstrado:** que \(\eta_2,\eta_4,\eta_7\) gerem todo o grupo de unidades reais; que as unidades ciclotômicas gerem todo \(\mathcal O_{15}^{\times}\); nem a imagem completa de \(K_1(B)\to K_1(C_0)\). Não se usa uma afirmação de número de classes para preencher essa lacuna.

**Próxima lacuna:** obter uma descrição comprovada do índice do grupo de unidades ciclotômicas em \(\mathcal O_{15}^{\times}\), ou uma base fundamental explícita com certificado independente; em seguida, calcular a imagem simultânea do grupo completo no quadrado de colagem. A dicotomia da fronteira e a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\) permanecem abertas.

A aritmética finita desta etapa foi calculada exatamente nos quocientes polinomiais indicados. Nenhum script do repositório foi alterado ou executado e nenhuma CI remota foi declarada.
