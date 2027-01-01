# AH.7.828-C15 — transporte da seção D8 para a reflexão AH.802

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53154462262, job 164600825303, etapa Verify transported D8 section.

## Construção

A AH.827 provou que a reflexão bem-sucedida AH.825 e
a reflexão da fibra malsucedida AH.802 são conjugadas
por G∈Γ(2), com
\[
G=\begin{pmatrix}-3&-2\\2&1\end{pmatrix},\quad
G^{-1}=\begin{pmatrix}1&2\\-2&-3\end{pmatrix}.
\]
Para transportar a seção bem-sucedida à reflexão X_bad,
conjugamos os levantamentos pelo automorfismo residual
cujo bloco livre é G⁻¹, não G. A automorfia integral é
construída com A=I₃, B=I₂ e F=0; sua inversa foi construída
explicitamente e verificada nos geradores.

Os blocos livres transportados são
\[
U'_r=G^{-1}U_rG
=\begin{pmatrix}-3&-2\\5&3\end{pmatrix},\quad
U'_s=G^{-1}U_sG
=\begin{pmatrix}1&0\\-3&-1\end{pmatrix}.
\]
Ambos reduzem à mesma classe T módulo 2 e
\[
U'_s(U'_r)^{-1}
=\begin{pmatrix}3&2\\-4&-3\end{pmatrix}
=X_{\rm bad}.
\]

## Verificação

Para M2 e M3, k=1, as aplicações integrais conjugadas
satisfazem exatamente
\[
(R')^4=(S')^2=S'R'S'R'=1.
\]
A CI 53154462262 aprovou o verificador; job 164600825303,
etapa Verify transported D8 section.

## Consequência

A reflexão X_bad da AH.802 admite uma seção D8 completa
quando U_r é escolhido como U'_r acima. Portanto, a fibra
de AH.802 falha especificamente para U_r=T; a falha não
é uma obstrução associada à classe de conjugação da reflexão.

## Limites

Não foi construída uma seção com o bloco fixo U_r=T da
AH.802. Não se classificam todas as escolhas de U_r nem
todas as seções integrais D8. O resultado permanece nos
modelos auxiliares M2/M3, k=1, e não identifica esses
modelos com a colagem topológica original C15 nem determina
Wh(C15).
