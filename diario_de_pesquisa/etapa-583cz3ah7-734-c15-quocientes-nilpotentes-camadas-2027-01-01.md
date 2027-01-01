# AH.7.734-C15 — camadas dos quocientes nilpotentes

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run 53132800493; job verify, etapa Verify quotient lattice layers). A execução anterior 53123518903 falhou; o verificador foi reforçado e a nova execução passou.

Defina \(Q_k=\Gamma/(2^kD)\), com \(D=[\Gamma,\Gamma]\cong\mathbb Z^2\)
e \(k\ge1\). Da AH.733, a série central inferior é
\[
\gamma_n(Q_k)=2^{n-2}D/2^kD\quad(2\le n\le k+1),
\qquad \gamma_{k+2}(Q_k)=1.
\]
Logo \(Q_k\) é nilpotente de classe exatamente \(k+1\), e
\[
\gamma_n(Q_k)/\gamma_{n+1}(Q_k)\cong C_2\oplus C_2
\quad(2\le n\le k+1).
\]
A camada total derivada é
\[
D/2^kD\cong C_{2^k}\oplus C_{2^k},
\qquad |D/2^kD|=2^{2k}.
\]

A inclusão \(2^kD\hookrightarrow\Lambda\) tem fatores de Smith:
\[
M1:(2^{k+1},2^{k+1}),\qquad
M2,M3:(2^k,2^{k+1}).
\]
Assim, a parte de torsão de \(\Lambda/2^kD\) distingue M1 de M2/M3
para todo \(k\ge1\). Como \(\Lambda\) tem posto 4 e \(2^kD\)
posto 2, o quociente também tem posto livre 2. A abelianização de
\(Q_k\) permanece \(\Gamma/D\), pois \(2^kD\subseteq D\);
portanto é a mesma calculada em AH.731.

## Limites

A classe nilpotente e as camadas foram deduzidas da série central inferior
de AH.733. O verificador testa os fatores de Smith para \(1\le k\le8\);
a fórmula geral decorre de multiplicar a matriz de inclusão por \(2^k\).
Os resultados referem-se somente aos grupos-modelo M1–M3, não identificam
a colagem original C15 e não determinam \(Wh(C_{15})\).
