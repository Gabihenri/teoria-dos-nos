# AH.7.828-C15 — transporte da seção D8 para a reflexão AH.802

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

A AH.827 mostrou que X_good, da testemunha AH.825,
e X_bad, da fibra AH.802, são conjugados por
G∈Γ(2). Esta etapa transporta as aplicações integrais
R,S completas pela automorfia residual correspondente.

## Construção

Para M2/M3, k=1, a AH.754 identifica C₀=Γ(2)
(com bloco torsional B=I e shear F=0). Use
\[
G=\begin{pmatrix}-3&-2\\2&1\end{pmatrix},\quad
G^{-1}=\begin{pmatrix}1&2\\-2&-3\end{pmatrix}.
\]
A automorfia integral C do normalizador é construída
com A=I₃, B=I₂, F=0 e bloco livre G. Conjugamos
os levantamentos AH.825 por C.

Os blocos livres resultantes são
\[
U'_r=G U_rG^{-1}
=\begin{pmatrix}-7&-10\\5&7\end{pmatrix},
\quad
U'_s=G U_sG^{-1}
=\begin{pmatrix}5&8\\-3&-5\end{pmatrix}.
\]
Eles satisfazem
\[
U'_s(U'_r)^{-1}=X_{\rm bad}
=\begin{pmatrix}3&2\\-4&-3\end{pmatrix}.
\]
As reduções de U'_r,U'_s são a classe T original.

## Verificação

O verificador constrói C e sua inversa como aplicações
integrais no grupo auxiliar, conjuga os levantamentos
completos e testa exatamente
\[
(R')^4=(S')^2=S'R'S'R'=1.
\]

## Consequência e limite

A fibra de AH.802 não falha por causa de X_bad isoladamente:
ela falha para a escolha fixa U_r=T. Existe uma seção
com a mesma reflexão X_bad quando U_r é substituído por
U'_r acima. Isso fecha a distinção entre obstrução de
reflexão e obstrução da escolha de levantamento.

Não classifica todas as escolhas de U_r, não classifica
todas as seções D8 e não identifica os modelos auxiliares
com a colagem topológica original C15. Wh(C15) permanece
em aberto.
