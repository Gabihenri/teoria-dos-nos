# AH.7.575-C15 — posto e dimensão do núcleo de \(Sq^1\)

**Data:** 01/01/2027

## Resultado

A identidade \(\rho_2\beta_2=Sq^1\) de AH.574, combinada com a UCT e com
\(H^3(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\), determina o posto de \(Sq^1\).
A redução módulo dois é injetiva em \(H^3(M;\mathbb Z)[2]\), pois não existe torção de ordem quatro. Logo, o posto de \(Sq^1\) é \(r\).

| Modelo | \(\dim H^2(M;\mathbb F_2)\) | posto de \(Sq^1\) | \(\dim\ker Sq^1\) |
|---|---:|---:|---:|
| M1 | 6 | 2 | 4 |
| M2 | 4 | 1 | 3 |
| M3 | 4 | 1 | 3 |

## O que ainda não foi calculado

Esses números não determinam a matriz de \(Sq^1\) na base AH.567. Não identificam quais combinações dos seis/quatro geradores formam o núcleo, nem fornecem representantes explícitos da imagem em uma base de \(H^3(M;\mathbb F_2)\).

Para obter coordenadas, será necessário construir um modelo finito de cadeias/cocadeias e mapas de comparação verificados com o complexo bar normalizado. Não se deve tratar uma matriz escolhida por conveniência como se fosse a matriz induzida pelo complexo original.

## Verificador

\`verificadores/ah7575_c15_sq1_rank_kernel_dimensions.py\`.

A CI testa as consequências dimensionais exatas. Não reivindica cálculo matricial. A etapa permanece pendente até CI aprovada.
