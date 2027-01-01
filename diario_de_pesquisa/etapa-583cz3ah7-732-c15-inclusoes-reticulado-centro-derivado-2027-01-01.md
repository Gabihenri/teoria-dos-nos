# AH.7.732-C15 — inclusões dos subgrupos derivado e centro no reticulado

**Data:** 2027-01-01  
**Estado:** CI dedicada a confirmar.

Seja \(\Lambda=\mathbb Z^4\), \(D_i=[\Gamma_i,\Gamma_i]=(H_i-I)\Lambda\) e
\(Z_i=Z(\Gamma_i)=\ker(H_i-I)\cap\Lambda\). AH.731 já deu bases de
posto 2 para \(D_i\) e \(Z_i\). Nesta etapa calculamos os invariantes
inteiros das inclusões e dos quocientes, usando divisores determinantes
(gcd de menores) — não apenas postos racionais.

## Resultados exatos

A forma normal de Smith das matrizes cujas colunas geram \(D_i\) é:

- M1: fatores \((2,2)\); portanto \(\Lambda/D_1\cong
  \mathbb Z^2\oplus C_2\oplus C_2\).
- M2: fatores \((1,2)\); portanto \(\Lambda/D_2\cong
  \mathbb Z^2\oplus C_2\).
- M3: fatores \((1,2)\); portanto \(\Lambda/D_3\cong
  \mathbb Z^2\oplus C_2\).

Os centros \(Z_i\) são sub-reticulados primitivos de \(\Lambda\);
assim \(\Lambda/Z_i\cong\mathbb Z^2\) em todos os três modelos.
As matrizes concatenadas \([D_i\mid Z_i]\) têm posto 4 e fatores de
Smith \((1,1,2,2)\). Logo
\[
\Lambda/(D_i+Z_i)\cong C_2\oplus C_2,
\qquad [\Lambda:D_i+Z_i]=4.
\]
Como \(\operatorname{rank}D_i=\operatorname{rank}Z_i=2\) e a matriz
concatenada tem posto 4, segue também \(D_i\cap Z_i=0\).

## Interpretação

A inclusão do derivado distingue M1 dos modelos M2/M3 pelo tipo de
torsão de \(\Lambda/D_i\), embora a abelianização de AH.731 já faça
essa distinção. M2 e M3 compartilham o mesmo perfil de inclusão, em
acordo com a conjugação afim de AH.726. A igualdade dos perfis não é,
por si só, uma classificação de pares de reticulados.

## Limites

Tudo aqui diz respeito aos grupos cristalográficos explicitamente
codificados M1–M3. Não identifica a colagem original C15 com nenhum
deles e não determina \(Wh(C_{15})\). O verificador usa aritmética
inteira exata e gcd de menores; a CI valida esses cálculos.
