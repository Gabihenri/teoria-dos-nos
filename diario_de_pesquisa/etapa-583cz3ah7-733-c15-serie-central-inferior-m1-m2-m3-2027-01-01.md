# AH.7.733-C15 — série central inferior dos modelos M1–M3

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run 53123440552; job verify, etapa Verify lower central series identities).

Seja \(\Gamma_i=\langle\Lambda,g_i\rangle\), \(\Lambda=\mathbb Z^4\),
com holonomia \(H_i\), e \(D_i=[\Gamma_i,\Gamma_i]=(H_i-I)\Lambda\).
Como \(H_i^2=I\), vale a identidade
\[
H_i(H_i-I)=H_i^2-H_i=I-H_i=-(H_i-I).
\]
Logo, a ação de holonomia sobre \(D_i\) é a inversão:
\(H_i|_{D_i}=-I\).

A série central inferior \(\gamma_1(\Gamma_i)=\Gamma_i\),
\(\gamma_{n+1}=[\Gamma_i,\gamma_n]\) satisfaz
\[
\gamma_2=D_i,\qquad
\gamma_3=[\Gamma_i,D_i]=2D_i,\qquad
\boxed{\gamma_n=2^{n-2}D_i\quad(n\ge2).}
\]
Cada \(D_i\cong\mathbb Z^2\), portanto
\[
\gamma_n/\gamma_{n+1}\cong D_i/2D_i\cong C_2\oplus C_2
\quad(n\ge2).
\]
A série nunca termina: \(2^kD_i\ne0\) para todo \(k\), de modo que
os grupos não são nilpotentes. Entretanto,
\(\bigcap_{n\ge2}2^{n-2}D_i=0\), pois \(D_i\) é um reticulado livre
de posto finito. Assim, cada grupo é residualmente nilpotente (a
interseção da série central inferior é trivial). A série derivada, por
outro lado, termina em \(\Gamma_i''=1\): os grupos são metabelianos.

Os perfis da série central inferior são iguais nos três modelos. A
igualdade não os torna isomorfos: AH.731 já distingue M1 de M2/M3 pela
abelianização, e AH.726 identifica M2 e M3 por conjugação afim.

## Limites

Conclusões restritas aos grupos de Bieberbach codificados M1–M3. Não
identificam a colagem original C15 com esses modelos e não resolvem
\(Wh(C_{15})\). A CI verifica a identidade matricial exata; as
conclusões sobre a série seguem da identidade e do posto 2 de \(D_i\).
