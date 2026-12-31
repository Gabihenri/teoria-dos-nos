# Etapa 583-CZ.3-AH.7.436 — normalização integral da unidade η₄ e fatoração exata da torção residual

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

A AH.7.435 certificou \((\eta_2,\eta_4,u_5)\) como base de \(E(K^+)/\{\pm1\}\). Esta etapa faz a passagem exata de uma unidade do componente ciclotômico de condutor 15 para uma unidade normalizada do anel integral de grupo
\[
R=\mathbb Z[C_{15}]=\mathbb Z[t]/(t^{15}-1).
\]
O objetivo é identificar o representante concreto da classe residual já construída, sem inferir que a base de unidades reais se levanta automaticamente a uma base de \(\operatorname{Wh}(C_{15})\).

## 2. A unidade circular η₄ como elemento de Laurent

Pela definição,
\[
\eta_4=\frac{(1-t^4)(1-t^{-4})}{(1-t)(1-t^{-1})}
=(1+t+t^2+t^3)(1+t^{-1}+t^{-2}+t^{-3}).
\]
Expandindo:
\[
\eta_4=t^{-3}+2t^{-2}+3t^{-1}+4+3t+2t^2+t^3.
\]
Sua augmentation é
\[
\varepsilon(\eta_4)=16.
\]
Como \(N=1+t+\cdots+t^{14}\) satisfaz \(t^jN=N\) e \(\varepsilon(N)=15\), o elemento
\[
U_4=\eta_4-N\in R
\]
tem augmentation
\[
\boxed{\varepsilon(U_4)=1.}
\]

## 3. Fatoração exata da unidade residual

Da AH.7.405,
\[
F=(1+t+t^2+t^3)^2-N.
\]
Mas
\[
(1+t+t^2+t^3)^2=t^3\eta_4
\]
em \(\mathbb Z[t,t^{-1}]\). Além disso \(t^3N=N\). Logo, em \(R\),
\[
F=t^3\eta_4-N=t^3(\eta_4-N).
\]
Portanto
\[
\boxed{F=t^3U_4.}
\]
Como \(F\) é unidade e \(t^3\) é unidade, \(U_4\) também é uma unidade de \(R\), com augmentation 1. A identidade é no próprio anel integral, não apenas após avaliação ciclotômica.

Passando ao grupo de Whitehead, a unidade de grupo \(t^3\) é trivial. Assim,
\[
\boxed{[F]=[U_4]\quad\text{em }\operatorname{Wh}(C_{15}),}
\]
e a torção na convenção anterior satisfaz
\[
\boxed{\tau=[F]^{-1}=[U_4]^{-1}.}
\]

## 4. O que isso acrescenta à base das unidades reais

A classe residual tem agora um representante normalizado explícito, construído a partir da unidade circular \(\eta_4\):
\[
U_4=\eta_4-N,\qquad \varepsilon(U_4)=1.
\]
Isso remove a ambiguidade de raiz da unidade para o representante residual e fornece uma unidade concreta no núcleo da augmentation.

A conclusão é mais forte que a mera igualdade das avaliações em \(\mathbb Q(\zeta_{15})\): ela é uma identidade integral em \(R\). Contudo, não prova que \([U_4]\) seja um elemento de uma base previamente escolhida de \(\operatorname{Wh}(C_{15})\), nem que os levantamentos normalizados de \(\eta_2\) e \(u_5\) existam com a mesma simplicidade. A augmentation de \(\eta_2\) é 4 e a de \(u_5\) é 3; não se pode subtrair um múltiplo inteiro de \(N\) para obter augmentation 1 em ambos os casos. As condições de colagem e a unidade global precisam ser tratadas separadamente.

## 5. Estado epistemológico

**Demonstrado exatamente:**
1. \(\eta_4=(1+t+t^2+t^3)(1+t^{-1}+t^{-2}+t^{-3})\) em Laurent;
2. \(U_4=\eta_4-N\in R\) e \(\varepsilon(U_4)=1\);
3. \(F=t^3U_4\) em \(R\);
4. \([F]=[U_4]\) e \(\tau=[U_4]^{-1}\) em \(\operatorname{Wh}(C_{15})\).

**Ainda aberto:**
- construir levantamentos integrais compatíveis das outras direções da base de unidades reais;
- determinar a estrutura do subgrupo de \(\operatorname{Wh}(C_{15})\) gerado por esses levantamentos;
- obter uma base integral de Whitehead e as coordenadas completas da torção;
- concluir a inclusão superior da aplicação externa \(\Delta\) e a ordem exata da fronteira.

A prova de ordem infinita da AH.7.432 continua válida e agora pode ser aplicada diretamente a \(U_4\), pois \(F\) e \(U_4\) diferem por uma unidade trivial.

## 6. Encadeamento editorial

Acrescenta ao capítulo 30 a primeira fatoração integral explícita que relaciona a unidade residual ao gerador circular \(\eta_4\). O texto deve dizer “representante normalizado da classe residual”, não “coordenada −1 na base de Whitehead”: a base integral de \(\operatorname{Wh}(C_{15})\) ainda não foi construída.
