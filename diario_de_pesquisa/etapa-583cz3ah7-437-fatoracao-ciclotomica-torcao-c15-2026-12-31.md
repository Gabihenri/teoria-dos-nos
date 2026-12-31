# Etapa 583-CZ.3-AH.7.437 — fatoração ciclotômica da unidade residual e identificação da direção real

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

Com a base integral \((\eta_2,\eta_4,u_5)\) de \(E(K^+)/\{\pm1\}\) homologada na AH.7.436, retomamos a unidade residual do multiplicador \(a=4\):
\[
F(t)=F_3^{(4)}(t)=(1+t+t^2+t^3)^2-N(t),\quad
N(t)=1+t+\cdots+t^{14}.
\]
A pergunta nesta etapa é mais limitada que calcular as coordenadas em \(\operatorname{Wh}(C_{15})\): identificar exatamente a avaliação de \(F\) no componente de condutor 15 em termos da base de unidades reais.

## 2. Identidade algébrica no componente de condutor 15

Seja \(\zeta=\zeta_{15}\). Como \(\zeta\ne1\),
\[
N(\zeta)=\frac{\zeta^{15}-1}{\zeta-1}=0.
\]
Além disso,
\[
1+\zeta+\zeta^2+\zeta^3=\frac{1-\zeta^4}{1-\zeta}.
\]
Pela definição
\[
\eta_4=
\frac{(1-\zeta^4)(1-\zeta^{-4})}
{(1-\zeta)(1-\zeta^{-1})},
\]
e usando
\[
1-\zeta^{-4}=-\zeta^{-4}(1-\zeta^4),\qquad
1-\zeta^{-1}=-\zeta^{-1}(1-\zeta),
\]
obtemos
\[
\eta_4=\zeta^{-3}
\left(\frac{1-\zeta^4}{1-\zeta}\right)^2.
\]
Portanto a identidade exata é
\[
\boxed{F(\zeta_{15})=\zeta_{15}^{3}\eta_4.}
\]

Esta é a ligação direta entre a unidade residual e um dos elementos da base integral real homologada na AH.7.436, multiplicado por uma raiz da unidade.

## 3. Avaliações nos componentes de condutor 3 e 5

Para \(\zeta_3\), temos \(1+\zeta_3+\zeta_3^2+\zeta_3^3=1\), logo
\[
F(\zeta_3)=1.
\]
Para \(\zeta_5\), a identidade geométrica dá
\[
1+\zeta_5+\zeta_5^2+\zeta_5^3=-\zeta_5^4,
\qquad
\boxed{F(\zeta_5)=\zeta_5^3.}
\]
Assim, as componentes de condutores 3 e 5 são raízes da unidade (na componente 3, a unidade 1). A parte de unidade real não torsional aparece somente no componente de condutor 15, como previsto na AH.7.433.

## 4. Significado e limite da identificação

No componente de condutor 15, a classe de unidade de \(F\), após separar a raiz \(\zeta_{15}^3\), é exatamente \(\eta_4\). Na base integral
\[
(\eta_2,\eta_4,u_5)
\]
de \(E(K^+)/\{\pm1\}\), o fator real tem coordenadas
\[
\boxed{(0,1,0).}
\]
Essas coordenadas são **coordenadas da unidade real no componente ciclotômico de condutor 15**, não ainda coordenadas da classe \([F]\) em \(\operatorname{Wh}(C_{15})\).

Para fazer a passagem a \(\operatorname{Wh}(C_{15})\), ainda é necessário demonstrar que a decomposição por avaliações preserva a integralidade no reticulado global e controlar as colagens entre os componentes \(\Phi_1,\Phi_3,\Phi_5,\Phi_{15}\). A raiz \(\zeta_{15}^3\) também deve ser tratada dentro do quociente por unidades triviais \(\pm t^j\), sem confundir uma identidade em um componente com uma identidade no anel inteiro \(\mathbb Z[C_{15}]\).

## 5. Classificação epistemológica

- **Demonstrado exatamente:** \(F(\zeta_{15})=\zeta_{15}^3\eta_4\).
- **Demonstrado exatamente:** \(F(\zeta_3)=1\) e \(F(\zeta_5)=\zeta_5^3\).
- **Coordenadas determinadas:** o fator real \(\eta_4\) tem vetor \((0,1,0)\) na base \((\eta_2,\eta_4,u_5)\) do grupo de unidades reais.
- **Em aberto:** transportar esse vetor para uma base integral de \(\operatorname{Wh}(C_{15})\), provando o controle das colagens globais.
- **Não alegado:** que o vetor \((0,1,0)\) seja automaticamente o vetor da torção no grupo de Whitehead.

## 6. Encadeamento editorial

Atualiza o capítulo 30 com a identificação da componente de condutor 15 da unidade residual. O resultado conecta a construção celular da AH.7.405 à base integral de unidades da AH.7.436, mas preserva explicitamente a distinção entre coordenadas ciclotômicas e coordenadas globais em \(\operatorname{Wh}(C_{15})\).

## Referências

- Definições e unidades \(\eta_a\): AH.7.430 e AH.7.434.
- Base integral de \(E(K^+)/\{\pm1\}\): AH.7.436.
- Unidade residual e avaliações ciclotômicas: AH.7.405–406 e AH.7.433.


## Nota de correção das coordenadas reais — AH.7.443-C15

A unidade real (\eta_4) não é um elemento primitivo da base integral de unidades reais: (\eta_4=\xi_4^2). Na base corrigida ((\xi_2,\xi_4,u_5)), sua coordenada é ((0,2,0)), não ((0,1,0)). A fatoração integral (F_3^{(4)}=t^3(\eta_4-N)) permanece exata; apenas a interpretação da coordenada no grupo real é corrigida. Isso não fornece, por si só, coordenadas em (\operatorname{Wh}(C_{15})).
