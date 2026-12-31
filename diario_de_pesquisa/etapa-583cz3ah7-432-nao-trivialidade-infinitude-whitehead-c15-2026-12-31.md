# Etapa 583-CZ.3-AH.7.432 — não trivialidade e infinitude da classe residual em Wh(C15)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

As etapas AH.7.405–406 fornecem a unidade integral residual
\[
F=F_3^{(4)}\in R=\mathbb Z[C_{15}],
\]
com inverso explícito. A questão desta etapa é mais restrita que a determinação de coordenadas numa base de \(\operatorname{Wh}(C_{15})\): decidir se a classe de \(F\) é trivial ou de ordem finita no quociente por unidades triviais.

Como \(C_{15}\) é abeliano, o anel \(R\) é comutativo. Isso permite usar o determinante de matrizes para obter um teste necessário para igualdade em \(K_1(R)\).

## 2. O elemento residual não é uma unidade trivial

Na convenção da etapa AH.7.405,
\[
F=(1+t+t^2+t^3)^2-N,
\qquad N=1+t+\cdots+t^{14}.
\]
Reduzindo os expoentes módulo 15:
\[
\begin{aligned}
F={}&t+2t^2+3t^3+2t^4+t^5\\
&-t^7-t^8-t^9-t^{10}-t^{11}-t^{12}-t^{13}-t^{14}.
\end{aligned}
\]
Sua augmentation é 1 e a etapa AH.7.405 fornece um inverso em \(R\). Portanto \(F\) é uma unidade normalizada.

As unidades triviais de \(\mathbb Z[C_{15}]\) são \(\pm t^j\), com \(0\le j<15\). Cada uma tem exatamente um coeficiente não nulo, igual a \(+1\) ou \(-1\). O vetor de coeficientes acima tem vários coeficientes não nulos; logo
\[
\boxed{F\notin\{\pm t^j:0\le j<15\}.}
\]

## 3. A classe não é trivial em Wh(C15)

Para qualquer anel comutativo, o determinante induz um homomorfismo
\[
\det:K_1(R)\longrightarrow R^\times,
\]
que envia a classe de uma matriz \(1\times1\), \([F]\), ao próprio elemento \(F\). Se \([F]\) fosse trivial em
\[
\operatorname{Wh}(C_{15})
=K_1(R)/\langle[\pm t^j]\rangle,
\]
existiria \(j\) tal que \([F]=[\pm t^j]\) em \(K_1(R)\). Aplicando o determinante, obteríamos \(F=\pm t^j\), contradizendo a seção 2. Portanto
\[
\boxed{[F]\ne0\quad\text{em }\operatorname{Wh}(C_{15}).}
\]
A torção residual do mapa celular candidato, que nas convenções anteriores é representada por \([F]^{-1}\), também é não trivial.

## 4. A classe tem ordem infinita

Usamos o teorema clássico de Higman: se \(G\) é um grupo abeliano finito, toda unidade de ordem finita em \(\mathbb ZG\) é trivial, isto é, da forma \(\pm g\). A hipótese aplica-se a \(G=C_{15}\).

Suponha que a classe de \([F]\) tivesse ordem finita no grupo de Whitehead. Então existiriam inteiros \(n>0\) e \(j\) tais que
\[
[F]^n=[\pm t^j]\quad\text{em }K_1(R).
\]
Pelo determinante,
\[
F^n=\pm t^j.
\]
Elevando ambos os lados à potência 30, obtemos \(F^{30n}=1\), pois \(t^{15}=1\) e \((\pm1)^{30}=1\). Isso faria de \(F\) uma unidade de ordem finita em \(\mathbb Z[C_{15}]\). Pelo teorema de Higman, \(F=\pm t^k\), em contradição com a seção 2.

Logo
\[
\boxed{[F]\text{ tem ordem infinita em }\operatorname{Wh}(C_{15}).}
\]
O mesmo vale para \([F]^{-1}\), a torção residual na convenção adotada.

## 5. Alcance e ressalvas

**Demonstrado:**
1. \(F\) é unidade normalizada, com inverso integral documentado na AH.7.405;
2. \(F\) não é uma unidade trivial \(\pm t^j\);
3. sua classe é não trivial e tem ordem infinita em \(\operatorname{Wh}(C_{15})\).

**Ainda não determinado:**
- as coordenadas de \([F]^{-1}\) numa base integral explícita de \(\operatorname{Wh}(C_{15})\);
- uma descrição integral completa da base e das colagens internas que permita expressar essas coordenadas;
- a comparação final entre todos os multiplicadores admissíveis, embora a igualdade para multiplicadores opostos tenha tratamento separado nas etapas AH.7.416–418 sob as hipóteses ali registradas.

A conclusão de infinitude não depende de completar as colagens de Mayer–Vietoris internas: usa a representação unitária concreta, o determinante no anel comutativo e o teorema de Higman. Não se afirma uma fórmula geral para outros grupos ou outros mapas.

## 6. Referências

- G. Higman, “The Units of Group-Rings”, *Proceedings of the London Mathematical Society* (2) 46 (1940), 231–248. O Teorema 3 estabelece que uma unidade de ordem finita no anel de grupo integral de um grupo abeliano finito é trivial. Texto: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/higman.pdf.
- I. Hughes e K. R. Pearson, “The Group of Units of the Integral Group Ring ZS₃”, *Canadian Mathematical Bulletin* 15 (1972), 529–534 — enuncia explicitamente o resultado de Higman para grupos abelianos finitos: https://doi.org/10.4153/CMB-1972-093-1.
- Etapa AH.7.405 — construção de \(F_3^{(4)}\), augmentation e inverso integral explícito.

## 7. Encadeamento editorial

Este resultado deve ser incorporado ao capítulo 30 como primeiro fechamento da questão de trivialidade da torção residual. A narrativa deve distinguir: (i) não trivialidade e ordem infinita, agora demonstradas; (ii) coordenadas integrais, ainda em aberto. Não há alegação de originalidade ou prioridade.
