# AH.7.809-C15 — invariantes de conjugação no centro livre

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Extrair, de cada levantamento D8 dos casos M2/M3, k=1,
a matriz U_r ou U_s induzida no quociente livre do centro.
Sob conjugação por c_U∈C0=Γ(2), essas matrizes transformam-se
por U↦U_0 U U_0⁻¹. Assim, traço e determinante são invariantes.

## Método

Reconstruir as 1024 seções D8 por modelo da busca delimitada
da AH.796, extrair as duas matrizes 2×2 e testar traço e
determinante sob as 20 matrizes U_0∈Γ(2) com entradas em
[-2,2]. Registrar também as assinaturas emparelhadas
(tr U_r, det U_r, tr U_s, det U_s).

## Limites

Traço e determinante são invariantes necessários, não
classificam órbitas em geral. A amostra de Γ(2) é finita,
a busca de levantamentos é delimitada e a análise cobre
somente M2/M3, k=1. Não decide cisão integral nem Wh(C15).
