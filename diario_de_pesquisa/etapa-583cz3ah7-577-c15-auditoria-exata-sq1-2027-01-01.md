# AH.7.577-C15 — auditoria independente das dimensões de \(Sq^1\)

**Data:** 01/01/2027

## Objetivo

Reformular os números de AH.575 como consequência explícita das sequências exatas, separando o resultado teórico de qualquer cálculo de coordenadas.

## Dedução

A sequência de coeficientes \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\) fornece
\[
0\to H^2(M;\mathbb Z)/2\to H^2(M;\mathbb F_2)
\xrightarrow{\beta_2}H^3(M;\mathbb Z)[2]\to0.
\]
Com \(H^2(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\) e \(H^3(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\), a dimensão do termo à esquerda é \(2+r\), a dimensão da imagem de \(\beta_2\) é \(r\), e a dimensão de \(H^2(M;\mathbb F_2)\) é \(2+2r\).

Além disso, \(\rho_2\beta_2=Sq^1\). A redução é injetiva no subgrupo de ordem dois de \(H^3(M;\mathbb Z)\), pois o grupo não contém elementos de ordem quatro. Portanto \(Sq^1\) tem o mesmo posto de \(\beta_2\).

| Modelo | \(r\) | \(\dim H^2(\mathbb F_2)\) | posto \(Sq^1\) | dimensão do núcleo |
|---|---:|---:|---:|---:|
| M1 | 2 | 6 | 2 | 4 |
| M2 | 1 | 4 | 1 | 3 |
| M3 | 1 | 4 | 1 | 3 |

## Classificação epistemológica

O resultado dimensional é uma dedução matemática exata, condicionada aos grupos aditivos integrais homologados em AH.470 e à identidade padrão \(\rho_2\beta_2=Sq^1\). O verificador testa a aritmética da dedução. Ele não calcula a matriz de \(Sq^1\), não determina geradores explícitos do núcleo e não substitui um modelo de cadeias com mapas de comparação.

## Próximo problema

AH.578 deve investigar uma resolução finita para a extensão \(1\to\mathbb Z^4\to\Gamma\to C_2\to1\), com comparação explícita ao complexo bar até grau quatro. A resolução deve preservar a extensão não cindida e a classe de fator \(a\); não basta usar isoladamente a resolução periódica de \(C_2\) com coeficientes triviais.

Verificador: \`verificadores/ah7577_c15_exact_sequence_sq1_audit.py\`.
