# AH.7.811-C15 — tipos espectrais das ações no centro livre

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Refinar as assinaturas conjuntas da AH.810 classificando
as matrizes U_r e U_s segundo o tipo espectral real
determinado por traço, determinante e discriminante
Δ=tr(U)^2−4 det(U).

## Convenção

Para det=1: Δ<0 elíptica; Δ=0 parabólica (se ±I,
escalar); Δ>0 hiperbólica.
Para det=−1: tr=0 é reflexão com autovalores ±1;
tr≠0 é hiperbólica com reversão de orientação.

## Método

Reconstruir as 1024 seções de M2 e M3, k=1, extrair
as matrizes no quociente livre do centro e contar os
pares de tipos (tipo de U_r, tipo de U_s). A classificação
é exata, com aritmética inteira.

## Limites

Tipo espectral é invariante sob conjugação real, mas é
muito mais grosseiro que conjugação integral simultânea.
Não classifica órbitas de Γ(2), não resolve a cisão integral
e não determina Wh(C15).
