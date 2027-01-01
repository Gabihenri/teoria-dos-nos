# AH.7.573-C15 — posto exato do Bockstein de grau dois pela UCT

**Data:** 01/01/2027

## Objetivo

A AH.572 construiu cociclos integrais \(B_f=\delta\widetilde f/2\), mas deixou em aberto a identificação do núcleo e da imagem em coordenadas. Antes de tentar uma redução explícita de cocadeias, esta etapa isola o que a sequência exata de coeficientes já determina sem ambiguidade.

## Sequência exata

A sequência \(0\to\mathbb Z\xrightarrow{\times2}\mathbb Z\to\mathbb F_2\to0\) induz
\[
H^2(M;\mathbb Z)\longrightarrow H^2(M;\mathbb F_2)
\xrightarrow{\beta_2} H^3(M;\mathbb Z)
\xrightarrow{\times2}H^3(M;\mathbb Z).
\]
Logo,
\[
\ker\beta_2=\operatorname{im}(H^2(M;\mathbb Z)\to H^2(M;\mathbb F_2)),
\qquad
\operatorname{im}\beta_2=H^3(M;\mathbb Z)[2].
\]

Com os grupos aditivos homologados em AH.470, \(H^2(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\) e \(H^3(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\), onde \(r=2\) em M1 e \(r=1\) em M2/M3. Portanto, a imagem da redução integral em \(H^2(M;\mathbb F_2)\) tem dimensão \(2+r\), enquanto \(\dim H^2(M;\mathbb F_2)=2+2r\).

## Consequências

| Modelo | \(\dim H^2(M;\mathbb F_2)\) | \(\dim\ker\beta_2\) | \(\dim\operatorname{im}\beta_2\) |
|---|---:|---:|---:|
| M1 | 6 | 4 | 2 |
| M2 | 4 | 3 | 1 |
| M3 | 4 | 3 | 1 |

Assim, a etapa confirma os postos 2,1,1 previstos para os Bocksteins AH.572 e identifica abstratamente o núcleo como a imagem da redução integral.

## Limite

A sequência exata não escolhe, por si só, uma base dessa imagem na base de AH.567. Também não fornece avaliações dos cociclos AH.572 em ciclos integrais explícitos de grau dois. Esses são os próximos problemas de nível cadeia. A etapa não declara coordenadas explícitas para o núcleo nem uma base dual geométrica do pareamento de ligação.

## Verificador

\`verificadores/ah7573_c15_degree2_bockstein_uct_ranks.py\`.

## Homologação

Pendente da CI AH.573.
