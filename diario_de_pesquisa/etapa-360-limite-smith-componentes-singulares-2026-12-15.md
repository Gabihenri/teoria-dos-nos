# Etapa 360 — Limite de Smith para o número de componentes singulares — 15/12/2026

## Resultado principal

Seja \(X\) um núcleo compacto do complemento Borromeano, obtido removendo bairros horosféricos disjuntos das três cúspides. A simetria \(C_3\) age suavemente em \(X\), permuta as três componentes de fronteira e possui conjunto fixo interior, compacto e unidimensional (Etapas 331–334).

Denote por \(r\) o número de componentes do locus fixo. Cada componente é uma circunferência geodésica. A desigualdade de Smith, com coeficientes em \(\mathbb F_3\), fornece:
\[
\sum_i \dim_{\mathbb F_3}H_i(X^{C_3};\mathbb F_3)
\leq
\sum_i \dim_{\mathbb F_3}H_i(X;\mathbb F_3).
\]

Como \(X^{C_3}\) é união disjunta de \(r\) círculos, o lado esquerdo vale \(2r\).

## 1. Betti do núcleo compacto

O núcleo compacto é homotopicamente equivalente ao exterior do enlace de três componentes. Pela dualidade de Alexander para um enlace \(L\subset S^3\) com três círculos:
\[
\widetilde H_i(S^3-L;\mathbb Z)
\cong \widetilde H^{2-i}(L;\mathbb Z).
\]
Como \(L\) tem três componentes circulares, obtemos:
\[
H_0(X;\mathbb Z)\cong\mathbb Z,\quad
H_1(X;\mathbb Z)\cong\mathbb Z^3,\quad
H_2(X;\mathbb Z)\cong\mathbb Z^2,\quad
H_3(X;\mathbb Z)=0.
\]
Não há torção; portanto os números de Betti sobre \(\mathbb F_3\) são:
\[
(b_0,b_1,b_2,b_3)=(1,3,2,0).
\]
Em particular,
\[
\sum_i b_i(X;\mathbb F_3)=1+3+2=6.
\]

## 2. Aplicação da desigualdade de Smith

Cada círculo fixo tem \(b_0=b_1=1\), logo contribui com 2 para a soma dos Betti. Para \(r\) componentes:
\[
2r
=\sum_i b_i(X^{C_3};\mathbb F_3)
\leq 6.
\]
Assim:
\[
r\leq 3.
\]

A Etapa 334 provou que o locus fixo é não vazio; a Etapa 338 identificou explicitamente uma translação primitiva \(h\) ao longo de um dos eixos:
\[
h=g_{665}g_{68}^{-1}g_{668}^{-1}g_{665},
\qquad \sigma(h)=h\text{ em }G.
\]
Portanto \(r\geq1\).

Concluímos:
\[
\boxed{1\leq r\leq3.}
\]

O número \(r\) é também o número de componentes do enlace geodésico singular no orbifold quociente: a ação de \(C_3\) é trivial em seu conjunto fixo, de modo que o quociente não identifica pontos ou componentes adicionais dentro desse conjunto.

## 3. Hipóteses e validade

- A ação é de um grupo de ordem prima \(3\), em um núcleo compacto finito-dimensional.
- A triangulação equivariante existe pelo teorema de Illman (Etapa 333).
- O locus fixo é uma união compacta de círculos no interior, sem pontos fixos na fronteira cuspídea (Etapa 334).
- A desigualdade de Smith é aplicada com coeficientes no corpo de característica \(3\).

Referência padrão para teoria de Smith: G. E. Bredon, Introduction to Compact Transformation Groups, Academic Press, 1972, capítulo III (teoria de Smith para ações de grupos finitos de ordem prima).

## 4. Certificação computacional

O script scripts/borromean_stage360_smith_bound_singular_components.py lê os certificados das Etapas 333, 334, 336 e 338, verifica as hipóteses registradas, reconstrói os Betti pela dualidade de Alexander e calcula a desigualdade \(2r\leq6\).

Certificado gerado pela CI:
certificados/borromean_stage360_smith_bound_singular_components.json.

## 5. O que permanece aberto

O intervalo ainda admite três possibilidades:
\[
r\in\{1,2,3\}.
\]
A desigualdade de Smith não distingue esses casos. Não afirmamos que existam três componentes nem que a componente marcada por \(h\) seja a única.

Próximo caminho: combinar a informação de Smith com a ação induzida em homologia, a homologia do par \((X,\partial X)\) e invariantes equivariantes mais refinados; em paralelo, buscar uma triangulação equivariante efetiva ou um cálculo de Nielsen/Reidemeister que detecte as classes de eixos individualmente.

**Classificação:** limite superior rigoroso, \(1\leq r\leq3\); contagem exata não resolvida.

## Refinamento posterior — Etapa 361

O limite (1\leq r\leq3) desta etapa foi refinado para a igualdade (r=1). A Etapa 361 estende a simetria por preenchimentos meridianos a uma ação de ordem três em (S^3) e aplica a teoria de Smith para mostrar que o conjunto fixo não vazio é uma esfera de homologia de dimensão um, logo conectado. Consulte `diario_de_pesquisa/etapa-361-contagem-exata-smith-preenchimento-meridiano-2026-12-15.md`.
