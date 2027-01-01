# AH.7.739-C15 — interseções e quociente central

**Data:** 2027-01-01  
**Estado:** versão corrigida homologada por CI dedicada (run `53124105804`; job `verify` e etapa de verificação concluídos com sucesso).

Seja \(Z=Z(Q_k)=L_k/N\), \(N=2^kD\).
A identificação \(\Lambda/L_k\cong D/N\cong(C_{2^k})^2\)
permite descrever a ação induzida de \(g\). Como
\[
(H-I)H=I-H=-(H-I),
\]
a ação de holonomia em \(\Lambda/L_k\) é inversão, não trivial
em geral. Além disso \(g^2\in Z\). Portanto
\[
\boxed{Q_k/Z\cong
(C_{2^k}\times C_{2^k})\rtimes_{-I} C_2
=\operatorname{Dih}(C_{2^k}^2).}
\]
Para k=1, a inversão é trivial e o quociente é \(C_2^3\);
para k≥2, é não abeliano.

As imagens dos maximais são \(A_k/Z\cong C_{2^k}^2\) e
\(B_v/Z\cong C_2\). Subgrupos de reflexão distintos no quociente
intersectam-se trivialmente; logo, no grupo,
\[
A_k\cap B_v=Z,\qquad B_v\cap B_w=Z
\quad(v+L_k\ne w+L_k).
\]
Assim, a conclusão sobre interseções permanece válida. **Correção
adicional:** para k≥2, os \(B_v\) não são normais, pois a ação
por conjugação translacional desloca seu parâmetro por elementos
de \(D\), que não estão contidos em \(L_k\). Só em k=1 todos
os \(B_v\) são normais.

A versão anterior do verificador afirmava erroneamente que o quociente
era abeliano para todo k e que todos os \(B_v\) eram normais.
Essas afirmações foram retiradas. CI anterior não homologa a versão
corrigida. Escopo: M1–M3; sem identificação de C15 ou conclusão sobre
\(Wh(C_{15})\).
