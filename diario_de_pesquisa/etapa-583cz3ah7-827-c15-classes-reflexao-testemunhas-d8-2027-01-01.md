# AH.7.827-C15 — classe Γ(2) das reflexões AH.802 e AH.825

**Data:** 2027-01-01  
**Estado:** homologada na versão corrigida; CI 53154991059, job 164602486408, etapa Verify D8 reflection class comparison. A CI anterior 53153952103 usava U_s U_r⁻¹ incorretamente e foi substituída.

## Correção fundamental

Na apresentação D8, srs=r⁻¹ e s²=1 implicam
\[
(s r)^2=1.
\]
Logo, o bloco livre correto é X=U_s U_r, não
U_s U_r⁻¹. A primeira versão desta etapa usou o produto
errado e sua conclusão de mesma classe Γ(2) fica retirada.

## Cálculo corrigido

Para a testemunha AH.825:
\[
U_r=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},\quad
U_s=\begin{pmatrix}-1&0\\1&1\end{pmatrix},
\]
\[
X_{\rm good}=U_sU_r
=\begin{pmatrix}1&2\\0&-1\end{pmatrix}.
\]
Uma base própria primitiva é
\[
p_+=(1,0),\quad p_-=(1,-1),\quad
P_{\rm good}=\begin{pmatrix}1&1\\0&-1\end{pmatrix}.
\]

Para a fibra AH.802:
\[
X_{\rm bad}=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},\quad
P_{\rm bad}=\begin{pmatrix}1&1\\-1&-2\end{pmatrix}.
\]
As reduções são distintas:
\[
P_{\rm good}\equiv\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
P_{\rm bad}\equiv\begin{pmatrix}1&1\\1&0\end{pmatrix}\pmod2.
\]
Pela AH.826, as reflexões pertencem a classes distintas
sob conjugação por Γ(2).

O conjugador integral
\[
G=P_{\rm good}P_{\rm bad}^{-1}
=\begin{pmatrix}1&0\\1&1\end{pmatrix}
\]
satisfaz G X_bad G⁻¹=X_good, mas G≢I (mod 2);
portanto G∉Γ(2).

## Consequência

A seção AH.825 não pode ser transportada para X_bad
usando somente o núcleo residual C₀=Γ(2). A falha AH.802
não é explicada apenas pela escolha fixa U_r=T; as duas
reflexões estão em classes residuais distintas.

## Limites

Isso não exclui automorfismos fora de C₀ nem uma seção
independente para X_bad com outra escolha de U_r.
Não classifica as outras classes nem determina Wh(C15).
