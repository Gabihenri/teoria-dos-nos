# Etapa 583-CZ.3-AH.7.431 — compatibilidade explícita de μ₃₀ e fechamento da imagem residual em C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão retomada

A etapa AH.7.430 separou corretamente a imagem das unidades circulares reais compatíveis, mas deixou a contribuição de \(\mu_{30}\subset\mathcal O_{15}^{\times}\) como lacuna. A redução isolada de \(\zeta_{15}\) já havia sido calculada na AH.7.427:
\[
\bar\zeta_{15}=s\quad\text{em }D=\mathbb F_{25},
\qquad
\bar\zeta_{15}=x=y^{32}\quad\text{em }\mathbb F_{81}.
\]
Nesta etapa explicitamos o pareamento com \(\mathcal O_3^\times=\mu_6\) e combinamos as imagens, sem repetir os cálculos de unidades circulares já registrados.

## 2. Compatibilidade de toda a parte de raízes da unidade

Escreva
\[
\mu_{30}=\langle-1,\zeta_{15}\rangle,
\qquad
\mu_6=\langle-1,s\rangle.
\]
Para cada par de expoentes \(e\in\{0,1\}\), \(k\in\mathbb Z\), a unidade
\[
(-1)^e\zeta_{15}^{k}\in\mathcal O_{15}^{\times}
\]
reduz em \(D\) a \((-1)^e s^k\). Escolhendo na componente \(\mathcal O_3\) a unidade \((-1)^e s^k\in\mu_6\), as reduções coincidem. Logo **todo** elemento de \(\mu_{30}\) admite pareamento na colagem interna; não surge restrição adicional sobre \(k\) ou \(e\).

Na componente externa \(C_0=\mathbb F_3\times\mathbb F_{81}\), o par compatível reduz a
\[
((-1)^e,\,(-1)^e x^k)
=(( -1)^e,\,(-1)^e y^{32k}).
\]
Assim, a imagem do subgrupo de raízes da unidade compatível é
\[
H_{\mu}=\langle(1,y^{32}),( -1,-1)\rangle.
\]
Como \(y\) tem ordem 40, \(y^{32}\) tem ordem 5 e \(-1=y^{20}\) tem ordem 2. Portanto \(|H_\mu|=10\), e \(H_\mu\subset\mathbb F_3^\times\times\langle y\rangle\).

## 3. Combinação com as unidades circulares reais

A etapa AH.7.430 obteve para o subgrupo circular real compatível os geradores
\[
(-1,y^{30}),\qquad (1,y^5).
\]
Adicionando a imagem das raízes da unidade, as segundas coordenadas são geradas por
\[
y^{30},\quad y^5,\quad y^{32},\quad y^{20}.
\]
Como
\[
\gcd(40,30,5,32,20)=1,
\]
essas potências geram todo \(\langle y\rangle\), de ordem 40. A primeira coordenada pode ser separada: de \((1,y^5)\) e \((1,y^{32})\) obtemos \((1,y)\), pois \(\gcd(40,5,32)=1\); então, combinando \((-1,-1)\) com \((1,y^{20})\), obtemos \((-1,1)\).

Consequentemente, a imagem combinada das unidades circulares reais e das raízes da unidade contém
\[
\boxed{\mathbb F_3^\times\times\langle y\rangle}
\]
e tem ordem 80. Pela contenção superior demonstrada na AH.7.428 para a imagem de \(K_1(A)\oplus K_1(B)\), a imagem externa permanece exatamente esse subgrupo.

## 4. Relação com as etapas anteriores

- **AH.7.427:** calculou \(y^{32}=x\) e a redução de \(\mu_{30}\); esta etapa usa esse resultado e explicita a compatibilidade simultânea com \(\mu_6\).
- **AH.7.428:** estabeleceu a contenção superior para a imagem total e a igualdade \(\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle\), de ordem 80. A AH.7.431 não altera esse resultado; fornece uma decomposição explícita dos geradores compatíveis que faltava na narrativa da AH.7.430.
- **AH.7.430:** sua afirmação de que a parte circular real compatível gera apenas um subgrupo de ordem 16 continua correta para essa parte. A contribuição de \(\mu_{30}\) amplia a imagem combinada até ordem 80. Não se deve confundir a imagem da parte real com a imagem total.

## 5. Consequência e limites

A imagem da fronteira externa continua sendo
\[
K_1(C_0)/\operatorname{im}\Delta\cong C_2,
\]
e o módulo \(P_{(1,1-x)}\) da AH.7.429 continua representando seu elemento não nulo.

Esta etapa **não** calcula a classe da unidade residual \(F_3^{(4)}\) em \(K_1(R)\) ou em \(\operatorname{Wh}(C_{15})\). Tampouco resolve por si só todas as colagens internas: estabelece apenas o pareamento completo do fator \(\mu_{30}\) e a geração explícita da imagem residual externa em conjunto com a parte circular real.

## 6. Classificação

- **Demonstrado algebricamente:** compatibilidade de todo \(\mu_{30}\) com \(\mu_6\) em \(\mathbb F_{25}\).
- **Demonstrado por cálculo de expoentes exatos:** \(\langle y^5,y^{32}\rangle=\langle y\rangle\), pois \(\gcd(40,5,32)=1\).
- **Conclusão:** as raízes da unidade, combinadas com a parte circular real compatível, geram \(\mathbb F_3^\times\times\langle y\rangle\), de ordem 80.
- **Ressalva:** a contenção superior para a imagem total é a já demonstrada na AH.7.428; não é inferida apenas dos geradores inferiores desta etapa.
- **Computação/CI:** a parte nova é uma verificação finita de expoentes inteiros e compatibilidade explícita; não foi criada nem executada CI remota nesta etapa.

## 7. Encadeamento editorial

O resultado complementa o capítulo 30, seção sobre a imagem externa. A exposição deve distinguir a imagem do subgrupo circular real (ordem 16) da imagem combinada com \(\mu_{30}\) (ordem 80). Não há alegação de originalidade ou prioridade.


## Nota de auditoria de consistência — 31/12/2026

O pareamento de \(\mu_{30}\) com \(\mu_6\) em \(\mathbb F_{25}\) está correto. A conclusão da seção 3, porém, depende dos expoentes errados de AH.7.428/AH.7.430. Com \(\eta_2=\eta_7=y^{10}\), \(\eta_4=1\), e os expoentes \(30,10,32,20\), o subgrupo gerado pelas unidades reais compatíveis e por \(\mu_{30}\) tem ordem 40:
\[
\mathbb F_3^\times\times\langle y^2\rangle.
\]
Não tem ordem 80. A unidade \(1+t\), não incluída nessa soma, junto com \(-1\), fornece separadamente a inclusão inferior de ordem 80 para a imagem total \(\operatorname{im}\Delta\). Portanto esta etapa é aceita apenas como lema de compatibilidade de \(\mu_{30}\); sua conclusão de imagem combinada está corrigida e AH.7.431 não está homologada em sua forma original. Ver auditoria AH.7.431.
