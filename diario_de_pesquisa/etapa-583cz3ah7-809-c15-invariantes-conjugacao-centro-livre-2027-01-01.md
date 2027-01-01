# AH.7.809-C15 — invariantes de conjugação no centro livre

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53143775514, job verify, etapa Verify free-center conjugacy invariants.

## Resultado

Para cada levantamento D8, extraímos as matrizes 2×2
induzidas no quociente livre do centro. Sob conjugação por
c_U∈C0=Γ(2), a matriz transforma-se por
\[
U_g\longmapsto U_0U_gU_0^{-1}.
\]
Logo, traço, determinante e polinômio característico são
invariantes de conjugação.

Nos casos M2 e M3, k=1, foram examinadas as 1024 seções
enumeradas em AH.796 e as 20 matrizes U_0∈Γ(2) com
entradas em [-2,2]. Em ambos os modelos aparecem exatamente
duas assinaturas emparelhadas
\[
(\operatorname{tr}U_r,\det U_r,\operatorname{tr}U_s,\det U_s),
\]
com multiplicidades 512 e 512.

CI 53143775514: sucesso. A verificação confirmou a
invariância de traço e determinante para cada uma das
matrizes e todos os conjugadores testados.

## Interpretação

As assinaturas fornecem uma separação necessária de dois
blocos de levantamentos na coleção finita examinada.
Não se conclui que sejam exatamente duas órbitas sob todo
Γ(2): assinaturas iguais podem ocorrer em órbitas distintas.

## Limites

A amostra de Γ(2) contém somente 20 matrizes, a busca de
seções é delimitada e o resultado cobre M2/M3, k=1.
Traço/determinante não são invariantes completos de
conjugação em GL(2,Z). A cisão integral permanece sem
decisão; Wh(C15) permanece em aberto.
