# Etapa 583-CZ.3-AH.7.444-C15 — imagem completa de \(K_1(B)\) e ordem da fronteira externa

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7444_c15_full_k1b_image.py\`

> **Desambiguação editorial:** AH.7.444 já aparece em registros anteriores. Este documento usa o qualificador C15 e trata exclusivamente da imagem de \(K_1(B)\) na colagem externa de \(C_{15}\).

## 1. Objetivo

A AH.7.428 formulou uma inclusão superior para a imagem da aplicação externa, mas a auditoria AH.7.431 registrou que a redução de todos os geradores precisava ser detalhada. A AH.7.443-C15 também corrigiu a base integral das unidades reais: os geradores primitivos são \(\xi_2,\xi_4,u_5\), não seus quadrados \(\eta_2,\eta_4,u_5\).

Nesta etapa usamos a base corrigida, a unidade \(\lambda=1-\zeta_{15}\) e a compatibilidade no pullback interno para provar a inclusão superior. Em seguida, combinamos com unidades explícitas para obter a imagem exata e a ordem da fronteira.

## 2. Estrutura das unidades em \(\mathcal O_{15}\)

Seja \(K=\mathbb Q(\zeta_{15})\), \(K^+=K^{\langle\text{conjugação}\rangle}\) e \(\mathcal O_{15}=\mathbb Z[\zeta_{15}]\). Pela AH.7.443-C15,
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle,
\]
com
\[
\xi_2=\zeta_{30}^{-1}(1+\zeta_{15}),\qquad
\xi_4=\zeta_{30}^{-3}(1+\zeta_{15}+\zeta_{15}^2+\zeta_{15}^3).
\]
Além disso,
\[
\lambda=1-\zeta_{15},\qquad
\frac{\lambda}{\bar\lambda}=-\zeta_{15}.
\]
Como \(-\zeta_{15}\) é uma raiz primitiva de ordem 30 e não é quadrado em \(\mu_{30}\), \(\lambda\notin\mu_{30}E(K^+)\). O índice de unidades de Hasse para uma extensão CM é no máximo 2; portanto
\[
[\mathcal O_{15}^{\times}:\mu_{30}E(K^+)]=2,
\]
e \(\mu_{30}\), \(\xi_2,\xi_4,u_5,\lambda\) geram \(\mathcal O_{15}^{\times}\).

A unidade \(\lambda\) é integral e invertível, pois
\[
N_{K/\mathbb Q}(1-\zeta_{15})=\Phi_{15}(1)=1.
\]

## 3. Compatibilidade no anel \(D=\mathbb F_{25}\)

Seja \(s\) a imagem de \(\zeta_{15}\) em
\[
D=\mathbb F_5[s]/(s^2+s+1).
\]
Ponha \(g=1-s\). O cálculo exato dá
\[
\operatorname{ord}(g)=24,\qquad
\mu_6=\langle g^4\rangle,\qquad
3=g^6.
\]
As reduções das unidades reais normalizadas são
\[
\bar\xi_2=1,\qquad \bar\xi_4=-1=g^{12},\qquad \bar u_5=3=g^6,
\]
e \(\bar\lambda=g\). As raízes \(\mu_{30}\) reduzem em \(\mu_6\).

Escreva uma unidade de \(\mathcal O_{15}\) como produto
\[
\omega\,\xi_2^a\xi_4^b u_5^c\lambda^e,
\qquad \omega\in\mu_{30},\quad a,b,c,e\in\mathbb Z.
\]
Para que possa ser pareada com uma unidade de \(\mathcal O_3^\times=\mu_6\), sua redução em \(D\) precisa pertencer a \(\mu_6=\langle g^4\rangle\). Como \(\omega\) e \(\xi_4^b\) já contribuem com potências de \(g^4\), a condição necessária e suficiente é
\[
e+12b+6c\equiv0\pmod4,
\]
ou
\[
\boxed{e+2c\equiv0\pmod4.}
\]
Em particular, \(e\) é par. Para cada unidade compatível, existe exatamente uma unidade de \(\mu_6\) cuja redução coincide com a da componente de condutor 15, pois \(\mu_6\to D^\times\) é injetiva.

Pela sequência de Mayer–Vietoris do pullback interno e \(K_2(\mathbb F_{25})=0\), \(K_1(B)\) injeta no produto dos \(K_1\) dos dois anéis de inteiros e sua imagem é exatamente o núcleo dessa diferença de reduções (AH.7.426). Assim, a condição acima controla todos os elementos de \(K_1(B)\), não apenas unidades escolhidas isoladamente.

## 4. Inclusão superior na componente externa \(\mathbb F_{81}\)

Na componente externa, escreva \(x\) para a imagem de \(\zeta_{15}\) e \(y=1+x\). Temos
\[
\operatorname{ord}(y)=40,\qquad
x=y^{32}.
\]
As reduções exatas são
\[
\bar\xi_2=y^5,\qquad
\bar\xi_4=1,\qquad
\bar u_5=y^{15},\qquad
\bar\lambda=1-x.
\]
Além disso,
\[
\operatorname{ord}(1-x)=80,\qquad
(1-x)^2=y^{37}.
\]
Como a compatibilidade interna força \(e\) par,
\[
(1-x)^e=((1-x)^2)^{e/2}=y^{37e/2}\in\langle y\rangle.
\]
Todos os outros geradores de \(\mathcal O_{15}^{\times}\) também reduzem a \(\langle y\rangle\). A primeira coordenada externa, proveniente de \(\mathcal O_3^\times\), está em \(\mathbb F_3^\times\). Portanto
\[
\operatorname{im}\bigl(K_1(B)\to K_1(C_0)\bigr)
\subseteq \mathbb F_3^\times\times\langle y\rangle.
\]

Para o bloco \(A=\mathbb Z\times_{\mathbb F_5}\mathbb Z[\zeta_5]\), as unidades de \(\mathbb Z[\zeta_5]\) são geradas por \(\mu_{10}\) e pela unidade fundamental \(\varphi=1+\zeta_5+\zeta_5^{-1}\). A compatibilidade em \(\mathbb F_5\) força a potência de \(\varphi\) a ser par, e \(\bar\varphi=y^5\) em \(\mathbb F_{81}\). As raízes \(\mu_{10}\) também reduzem a \(\langle y\rangle\). Assim,
\[
\operatorname{im}\bigl(K_1(A)\to K_1(C_0)\bigr)
\subseteq\mathbb F_3^\times\times\langle y\rangle.
\]
Concluímos a inclusão superior
\[
\boxed{\operatorname{im}\Delta
\subseteq\mathbb F_3^\times\times\langle y\rangle.}
\]

## 5. Inclusão inferior e igualdade

A unidade \(1+t\in B\) é invertível, pois
\[
\operatorname{Res}(1+t,\Phi_3\Phi_{15})=1.
\]
Suas reduções externas são
\[
1+t\longmapsto(2,y),\qquad -1\longmapsto(2,-1).
\]
O produto desses elementos é
\[
(2,y)(2,-1)=(1,-y)=(1,y^{21}).
\]
Como \(\gcd(21,40)=1\), \((1,y^{21})\) gera \(\{1\}\times\langle y\rangle\). Com \((2,-1)\), também se obtém \((2,1)\). Logo
\[
\mathbb F_3^\times\times\langle y\rangle
\subseteq\operatorname{im}\Delta.
\]
Com a inclusão superior:
\[
\boxed{
\operatorname{im}\Delta
=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\operatorname{im}\Delta|=2\cdot40=80.
}
\]

## 6. Ordem exata da fronteira externa

Temos
\[
K_1(C_0)\cong\mathbb F_3^\times\times\mathbb F_{81}^\times,
\qquad |K_1(C_0)|=2\cdot80=160.
\]
Pela exatidão de Mayer–Vietoris,
\[
\ker\partial=\operatorname{im}\Delta.
\]
Portanto
\[
\boxed{
|\operatorname{im}\partial|=\frac{160}{80}=2,
\qquad \operatorname{im}\partial\cong C_2.
}
\]
O elemento \(u=(1,1-x)\) representa a classe não trivial do quociente, pois \(1-x\) tem ordem 80 e não pertence a \(\langle y\rangle\), de ordem 40. Assim, a classe de colagem \([P_u]-[R]\) da AH.7.429 é efetivamente não nula e tem ordem 2 em \(K_0(R)\).

## 7. Classificação e limites

**Demonstrado nesta etapa:**
1. a unidade normalizada \(\lambda\) completa, junto com \(\mu_{30}\) e a base real corrigida, o grupo de unidades de \(\mathcal O_{15}\);
2. a compatibilidade em \(D\) equivale a \(e+2c\equiv0\pmod4\), em particular \(e\) par;
3. a imagem de \(K_1(B)\) e de \(K_1(A)\) está contida em \(\mathbb F_3^\times\times\langle y\rangle\);
4. as unidades \(1+t\) e \(-1\) geram esse subgrupo inteiro;
5. \(\operatorname{im}\Delta\) tem ordem 80 e a fronteira externa tem ordem exatamente 2;
6. o módulo de colagem \(P_{(1,1-x)}\) representa o elemento não nulo de ordem 2 em \(K_0(R)\).

**Ainda em aberto:** colagens internas de \(K_0\) e \(K_1\), a construção de uma base integral de \(\operatorname{Wh}(C_{15})\), as coordenadas da torção residual \([F_3^{(4)}]^{-1}\) nessa base e a comparação completa dos multiplicadores admissíveis. A fronteira externa não é a classe residual de Whitehead.

## 8. Verificação

O verificador \`verificadores/ah7444_c15_full_k1b_image.py\` usa aritmética exata em \(\mathbb F_{25}\) e \(\mathbb F_{81}\) para confirmar:
- \(\operatorname{ord}(1-s)=24\), \(\langle(1-s)^4\rangle=\mu_6\) e \((1-s)^6=3\);
- \(\bar\xi_2=1\), \(\bar\xi_4=-1\) em \(D\);
- \(\operatorname{ord}(y)=40\), \(\operatorname{ord}(1-x)=80\), \((1-x)^2=y^{37}\);
- \(\bar\xi_2=y^5\), \(\bar\xi_4=1\), \(\bar u_5=y^{15}\), \(\bar\varphi=y^5\).

A CI remota específica deve ser conferida antes de declarar a homologação computacional remota.

## 9. Referências

- H. Bass, *Algebraic K-Theory*, sequência de Mayer–Vietoris para quadrados de Milnor.
- R. Washington, *Introduction to Cyclotomic Fields*, unidades ciclotômicas e índice de unidades.
- H. Hasse, teoria do índice de unidades de uma extensão CM (índice de Hasse no máximo 2).
- Etapas AH.7.407–408, AH.7.426, AH.7.429, AH.7.443-C15.

Não se faz alegação de originalidade ou prioridade.
