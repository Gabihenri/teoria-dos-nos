# AH.7.829-C15 — distribuição das classes de reflexão nas seções D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

A AH.826 classificou as seis classes de reflexões não centrais
em Γ(2). Esta etapa determina em quais classes aparecem as
1024 seções D8 encontradas pela busca integral limitada
|Uᵢⱼ|≤2 da AH.796/AH.799.

## Método

Para cada seção (R,S), recuperamos seus blocos livres U_r,U_s
e calculamos X=U_s U_r⁻¹. A classificação AH.826 associa
a X a matriz P mod 2, obtida dos vetores próprios primitivos
dos autovalores +1 e −1. O verificador conta as 1024 seções
por classe, separadamente em M2 e M3, k=1.

## Limites

A distribuição descreve apenas a busca |Uᵢⱼ|≤2. Não é
a distribuição global de todas as seções integrais. Não
identifica os modelos auxiliares com a colagem original
C15 nem determina Wh(C15).
