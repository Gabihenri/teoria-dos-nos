# AH.7.828-C15 — obstrução ao transporte residual da seção D8

**Data:** 2027-01-01  
**Estado:** homologada a auditoria corrigida; CI 53154999953, job 164602514798, etapa Verify residual-kernel transport obstruction. As CIs 53154462262 e anteriores aprovaram uma versão que usava U_s U_r⁻¹; seus resultados de transporte foram retirados.

## Produto correto

Da relação D8 srs=r⁻¹, s²=1, resulta (sr)²=1.
Logo o bloco livre da reflexão é X=U_s U_r.

Para a testemunha AH.825:
\[
X_{\rm good}=U_sU_r=\begin{pmatrix}1&2\\0&-1\end{pmatrix}.
\]
Para AH.802:
\[
X_{\rm bad}=\begin{pmatrix}3&2\\-4&-3\end{pmatrix}.
\]
A AH.826 associa classes Γ(2) distintas a essas duas
reflexões. O conjugador integral
\[
G=\begin{pmatrix}1&0\\1&1\end{pmatrix}
\]
satisfaz G X_bad G⁻¹=X_good, mas G≢I (mod 2);
assim G não pertence ao núcleo residual C₀=Γ(2).

## Conclusão corrigida

A seção AH.825 não pode ser transportada à reflexão
AH.802 por conjugação dentro de C₀. A versão anterior
da AH.828 afirmava transporte e fornecia matrizes
U′ incorretas; essa afirmação foi retirada. O verificador
corrigido testa apenas a distinção das classes e a
obstrução ao transporte pelo núcleo residual.

## Limites

A não conjugação por C₀ não exclui automorfismos fora
de C₀ nem uma seção independente com a reflexão X_bad.
A existência de seções para outras classes também não
foi classificada. Não identifica os modelos auxiliares
com C15 nem determina Wh(C15).
