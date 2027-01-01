# AH.7.735-C15 — centros dos quocientes nilpotentes

**Data:** 2027-01-01  
**Estado:** cálculo exato registrado; CI dedicada a confirmar.

Considere \(Q_k=\Gamma/(2^kD)\), \(D=(H-I)\Lambda\), \(k\ge1\).
Um elemento de translação \(t_v\) é central em \(Q_k\) precisamente
quando \((H-I)v\in2^kD\). Como as colunas ativas de \(H-I\) formam
uma base de \(D\), isso equivale a exigir que as duas coordenadas
correspondentes de \(v\) sejam divisíveis por \(2^k\). Denote essa
pré-imagem por \(L_k\).

O centro de \(Q_k\) é \(L_k/(2^kD)\). Na base natural de \(L_k\),
a inclusão \(2^kD\hookrightarrow L_k\) tem fatores de Smith \((2,2)\)
nos três modelos. Portanto,
\[
\boxed{Z(Q_k)\cong\mathbb Z^2\oplus C_2\oplus C_2
\quad(M1,M2,M3),\ k\ge1.}
\]
Nenhum elemento da classe não trivial do gerador de holonomia pode ser
central: isso exigiria \((H-I)\Lambda=D\subseteq2^kD\), falso para
\(k\ge1\). Assim, todo elemento central é representado por uma
translação.

O verificador calcula os fatores de Smith para \(1\le k\le8\);
a fórmula uniforme decorre da matriz de inclusão, cujas entradas nas
coordenadas adaptadas não dependem de \(k\).

## Limites

Resultado apenas para os grupos-modelo M1–M3. Não identifica a colagem
original C15 e não resolve \(Wh(C_{15})\).
