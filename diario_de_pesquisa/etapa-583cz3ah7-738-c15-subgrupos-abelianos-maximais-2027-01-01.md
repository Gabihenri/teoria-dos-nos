# AH.7.738-C15 — subgrupos abelianos maximais de \(Q_k\)

**Data:** 2027-01-01  
**Estado:** versão corrigida homologada por CI dedicada (run `53124100950`; job `verify` e etapa de verificação concluídos com sucesso).

Seja \(Q_k=\Gamma/(2^kD)\), \(N=2^kD\),
\[
L_k=\{w\in\Lambda:(H-I)w\in N\},\qquad Z=L_k/N.
\]
Pela AH.736, para \(x=t_vg\), \(C_{Q_k}(x)=
(L_k/N)\sqcup((v+L_k)g/N)=B_v\). Esse subgrupo é abeliano
e auto-centralizador. O subgrupo de translações \(A_k=\Lambda/N\)
também é abeliano e auto-centralizador: nenhum elemento com holonomia
centraliza todas as translações, pois isso exigiria \(D\subseteq N\).

Como \(\Lambda/L_k\cong D/N\cong(C_{2^k})^2\), existem
\(2^{2k}\) classes \(v+L_k\). Logo os maximais abelianos são
exatamente \(A_k\) e os \(B_v\), totalizando
\[
\boxed{1+2^{2k}}.
\]

**Correção importante:** \((H-I)D=-2D\). Portanto \(D\subseteq L_k\)
somente quando \(k=1\), e não para todo \(k\). Assim, \(A_k\)
é normal para todo \(k\), mas \(B_v\) é normal somente para \(k=1\).
Para \(k\ge2\), conjugação por translações pode mover \(B_v\)
para outro membro da família. A maximalidade e a contagem não são
afetadas.

A primeira CI falhou justamente por testar incorretamente
\(-2D\subseteq2^kD\) para todo k. O verificador foi corrigido para
registrar a condição exata. Escopo: modelos codificados M1–M3; sem
identificação da colagem C15 nem conclusão sobre \(Wh(C_{15})\).
