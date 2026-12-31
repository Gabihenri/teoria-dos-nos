# Etapa 583-CZ.3-AH.7.508-C15 — posto e núcleo de \(Sq^1\) via Bockstein

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7508_c15_sq1_bockstein.py\`

## 1. Identificação da operação

Para o coeficiente exato
\[
0\longrightarrow\mathbb Z\xrightarrow{\times2}\mathbb Z
\longrightarrow\mathbb F_2\longrightarrow0,
\]
o Bockstein cohomológico reduzido módulo dois é a operação \(Sq^1\):
\[
Sq^1=\rho_2\circ\beta.
\]

Pela AH.473, os Bocksteins
\[
\beta:H^1(M_i;\mathbb F_2)\to H^2(M_i;\mathbb Z),\quad
\beta:H^2(M_i;\mathbb F_2)\to H^3(M_i;\mathbb Z)
\]
têm imagem igual à 2-torção dos grupos de chegada. Como esses subgrupos são \((\mathbb Z/2)^r\), e a redução \(H^n(M_i;\mathbb Z)\to H^n(M_i;\mathbb F_2)\) é injetiva sobre a 2-torção (seu núcleo é \(2H^n\)), ambas as aplicações \(Sq^1\) têm posto \(r\).

## 2. Postos e núcleos

| Modelo | \(\dim H^1(F_2)\) | posto \(Sq^1:H^1\to H^2\) | \(\dim\ker\) |
|---|---:|---:|---:|
| M1 | 4 | 2 | 2 |
| M2 | 3 | 1 | 2 |
| M3 | 3 | 1 | 2 |

| Modelo | \(\dim H^2(F_2)\) | posto \(Sq^1:H^2\to H^3\) | \(\dim\ker\) |
|---|---:|---:|---:|
| M1 | 6 | 2 | 4 |
| M2 | 4 | 1 | 3 |
| M3 | 4 | 1 | 3 |

A primeira aplicação tem núcleo exatamente a imagem da redução \(H^1(M_i;\mathbb Z)\to H^1(M_i;\mathbb F_2)\), de dimensão dois, pela exatidão da sequência de Bockstein. Assim, os dois geradores integrais de grau um reduzem a classes anuladas por \(Sq^1\); as classes adicionais que não levantam integralmente fornecem o posto \(r\).

## 3. O que não se conclui

Este cálculo determina apenas \(Sq^1\) em graus um e dois, por posto e dimensão do núcleo. Não determina valores explícitos em uma base de cohomologia módulo dois, nem \(Sq^2\), nem o anel cup completo sobre \(\mathbb F_2\). A condição spin \(w_2=0\) implica a anulação da avaliação de \(Sq^2\) em classes de grau dois sobre a classe fundamental, mas não fornece por si só todos os produtos.

**Demonstrado:** postos e dimensões dos núcleos de \(Sq^1\) em graus 1 e 2.

**Em aberto:** matrizes explícitas de Steenrod em bases escolhidas e o anel cup completo módulo dois.

Verificador: \`verificadores/ah7508_c15_sq1_bockstein.py\`.
