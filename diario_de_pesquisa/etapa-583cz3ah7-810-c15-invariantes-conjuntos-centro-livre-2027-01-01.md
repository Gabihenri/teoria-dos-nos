# AH.7.810-C15 — invariantes conjuntos no centro livre

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53144047382, job verify, etapa Verify joint free-center invariants.

## Resultado

Para M2 e M3, k=1, cada uma das 1024 seções D8
enumeradas produz uma assinatura conjunta com nove entradas:
\[
(\operatorname{tr}U_r,\det U_r,\operatorname{tr}U_s,\det U_s,
\operatorname{tr}(U_rU_s),\operatorname{tr}(U_sU_r),
\operatorname{tr}[U_r,U_s],\det[U_r,U_s],
\operatorname{tr}(U_rU_s-U_sU_r)).
\]
Nos dois modelos aparecem exatamente três assinaturas,
com multiplicidades 256, 256 e 512:
\[
(0,-1,0,-1,-2,-2,2,1,0),
\]
\[
(0,-1,0,-1,2,2,2,1,0),
\]
\[
(0,1,0,-1,0,0,-2,1,0).
\]
A CI verificou a invariância de todas as nove entradas sob
os 20 conjugadores Γ(2) amostrados.

CI 53144047382: sucesso para M2 e M3.

## Interpretação

Os invariantes conjuntos refinam as duas assinaturas
individuais da AH.809 em três blocos na coleção finita.
A mesma distribuição ocorre em M2 e M3.

## Limites

Trata-se de uma assinatura finita de palavras, não de um
invariante completo de conjugação simultânea em GL(2,Z).
Três assinaturas não implicam três órbitas. A amostra de
Γ(2) e a busca de seções são limitadas. Não há decisão
sobre a cisão integral nem sobre Wh(C15).
