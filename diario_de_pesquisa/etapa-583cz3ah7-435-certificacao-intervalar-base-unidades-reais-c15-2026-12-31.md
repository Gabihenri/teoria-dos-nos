# Etapa 583-CZ.3-AH.7.435 — certificação intervalar da independência das unidades reais de condutor 15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e escopo

A AH.7.434 reduziu os quatro geradores circulares \(u_5,\eta_2,\eta_4,\eta_7\) a três candidatos por uma identidade multiplicativa exata. Esta etapa certifica que a matriz de logaritmos das unidades \((\eta_2,\eta_4,u_5)\) tem determinante não nulo. Combinada com o índice de Sinnott 1 já registrado na AH.7.429 e com a lista completa de geradores circulares documentada na AH.7.430, a certificação permite concluir que essas três unidades formam uma base de \(E(K^+)/\{\pm1\}\).

Não se afirma que isso, por si só, produza uma base integral de \(\operatorname{Wh}(C_{15})\): as condições de colagem do anel integral continuam sendo uma etapa distinta.

## 2. Identidades algébricas exatas

Mantemos
\[
q(X)=X^4-X^3-4X^2+4X+1,
\quad \theta=\zeta_{15}+\zeta_{15}^{-1},
\]
e
\[
\eta_2=\theta+2,\quad
\eta_4=\theta^3+2\theta^2,\quad
\eta_7=6\theta^3+5\theta^2-15\theta-3,\quad
u_5=\theta^3-3\theta+1.
\]
O verificador confirma exatamente, em \(\mathbb Z[X]/(q)\),
\[
\eta_4u_5^4=\eta_2\eta_7,
\]
e que os quatro resultantes normativos são +1. Portanto, os quatro elementos são unidades algébricas. A relação mostra que o grupo gerado por quatro elementos é gerado por \((\eta_2,\eta_4,u_5)\).

## 3. Certificado intervalar

As quatro raízes reais de \(q\) foram isoladas por intervalos racionais de largura inferior a \(10^{-70}\). Avaliando por aritmética intervalar os logaritmos absolutos das três unidades nas três primeiras embeddings, obtemos
\[
\det L\in
[-4.661820777296684383760868991298812929088093320631320372410487097745196271,
\]
\[
\phantom{\det L\in[}
-4.661820777296684383760868991298812929088093320631320372410487097745178015].
\]
Todo o intervalo é estritamente negativo. Logo \(\det L\ne0\), e as três unidades são multiplicativamente independentes.

## 4. Consequência para as unidades do campo real

O campo \(K^+=\mathbb Q(\zeta_{15})^+\) tem grau 4 e posto de unidades 3, por Dirichlet. A etapa AH.7.429 estabeleceu \(h(K^+)=1\) e índice de Sinnott \([E(K^+):C(K^+)]=1\). A etapa AH.7.430 enumerou as contribuições de posto livre dos divisores 5 e 15 como \(u_5,\eta_2,\eta_4,\eta_7\), e a AH.7.434 provou que \(\eta_7\) é combinação dos outros três. Portanto, o subgrupo gerado por \((\eta_2,\eta_4,u_5)\) é o grupo completo de unidades reais, módulo a torção \(\{\pm1\}\). Como os três são independentes e o posto é 3,
\[
\boxed{E(K^+)/\{\pm1\}\cong
\langle\eta_2,\eta_4,u_5\rangle\cong\mathbb Z^3.}
\]
Assim, a família candidata da AH.7.434 fica homologada como **base integral das unidades reais módulo \(\pm1\)**.

## 5. O que ainda não decorre

Esta base de unidades reais não resolve automaticamente a base integral do grupo de Whitehead. A passagem de unidades dos componentes ciclotômicos ao grupo \(K_1(\mathbb Z[C_{15}])\) exige respeitar as congruências dos pullbacks e as raízes da unidade. Portanto:
- as coordenadas de uma unidade no grupo \(E(K^+)/\{\pm1\}\) agora são bem definidas;
- a coordenatização integral da classe em \(\operatorname{Wh}(C_{15})\) ainda exige o mapa de colagem integral;
- a fronteira externa permanece com ordem 1 ou 2 até a inclusão superior de \(\operatorname{im}\Delta\) ser concluída;
- as ressalvas da auditoria AH.7.431 continuam vigentes.

## 6. Verificação executada

O arquivo `verificadores/ah7435_c15_logdet_interval.py` foi executado localmente nesta etapa. Todas as asserções passaram:
- identidade multiplicativa exata;
- quatro normas algébricas iguais a +1;
- quatro raízes reais isoladas;
- intervalo do determinante inteiramente negativo.

Não houve execução de CI remota.

## 7. Encadeamento editorial

Atualiza o capítulo 30: a família \((\eta_2,\eta_4,u_5)\) deixa de ser apenas candidata e passa a ser base integral de \(E(K^+)/\{\pm1\}\). O capítulo deve continuar distinguindo esse resultado da base integral de \(\operatorname{Wh}(C_{15})\), ainda não construída.


## Nota de correção — AH.7.443-C15

A certificação intervalar desta etapa prova corretamente a independência multiplicativa de ((\eta_2,\eta_4,u_5)), mas não prova que essa família gere o grupo completo. A conclusão de base integral foi supersedida pela AH.7.443-C15: as unidades circulares reais normalizadas são ((\xi_2,\xi_4,u_5)), com (\xi_2^2=\eta_2) e (\xi_4^2=\eta_4). O determinante logarítmico da família corrigida é um quarto do determinante anterior e continua estritamente negativo. A família antiga tem índice 4 no grupo completo.
