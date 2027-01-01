# AH.7.827-C15 — classe Γ(2) das reflexões AH.802 e AH.825

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53153952103, job 164599231505, etapa Verify D8 reflection class comparison.

## Cálculo

Para a testemunha bem-sucedida AH.825:
\[
U_r=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},\quad
U_s=\begin{pmatrix}-1&0\\1&1\end{pmatrix},
\]
\[
X_{\rm good}=U_sU_r^{-1}
=\begin{pmatrix}-1&-2\\0&1\end{pmatrix}.
\]
Uma base própria primitiva é
\[
p_+=(-1,1),\qquad p_-=(1,0),\qquad
P_{\rm good}=\begin{pmatrix}-1&1\\1&0\end{pmatrix}.
\]

Para a fibra malsucedida AH.802:
\[
X_{\rm bad}=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},
\]
com
\[
p_+=(1,-1),\qquad p_-=(1,-2),\qquad
P_{\rm bad}=\begin{pmatrix}1&1\\-1&-2\end{pmatrix}.
\]

As duas matrizes P têm a mesma redução:
\[
P_{\rm good}\equiv P_{\rm bad}\equiv
\begin{pmatrix}1&1\\1&0\end{pmatrix}\pmod2.
\]
Pela classificação AH.826, as reflexões pertencem à mesma
classe de conjugação por Γ(2).

O conjugador explícito é
\[
G=P_{\rm good}P_{\rm bad}^{-1}
=\begin{pmatrix}-3&-2\\2&1\end{pmatrix}.
\]
Tem det(G)=1, G≡I (mod 2) e
\[
G X_{\rm bad}G^{-1}=X_{\rm good}.
\]

## Interpretação corrigida

A falha da AH.802 para o bloco fixo U_r=T não é uma
obstrução da classe de conjugação inteira de X_bad.
Como X_good é conjugado a X_bad por Γ(2), a seção
AH.825 pode ser transportada para X_bad, mas com um
bloco U_r conjugado diferente de T. Portanto, o problema
está na escolha simultânea e fixa dos blocos livres, não
na classe Γ(2) da reflexão.

## Limites

O resultado não produz uma seção com o bloco específico
U_r=T de AH.802. Também não classifica as seis classes
de reflexões nem todas as fibras de twists. A equivalência
por conjugação usa o automorfismo integral do núcleo
residual Γ(2) já construído, mas não identifica os modelos
auxiliares com a colagem original C15 nem determina Wh(C15).
