# AH.7.748-C15 — prova do expoente de N_v/Z(N_v)

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53124873543`; job `verify` e verificador concluídos com sucesso).

A auditoria AH.747 observou corretamente que ordem oito e abelianidade
não bastam, isoladamente, para identificar \(C_2^3\). A lacuna,
porém, pode ser fechada sem uma enumeração de coordenadas para cada
levantamento.

Ponha \(Z=Z(N_v)=L_k/N\) e \(x=t_vg\). Pela descrição do
normalizador e do maximal abeliano,
\[
N_v/Z=(W_k/L_k)\sqcup xZ,
\qquad B_v/Z=\{Z,xZ\}.
\]
Como \([W_k:L_k]=4\) e \(K(W_k)=2^{k-1}D\),
\(K(L_k)=2^kD\), para todo \(w\in W_k\) temos
\[
K(2w)=2K(w)\in2^kD,
\]
logo \(2w\in L_k\). Portanto \(W_k/L_k\) tem expoente dois;
sendo de ordem quatro, é \(C_2^2\).

Além disso, \(B_v/Z\) tem exatamente dois elementos. Como
\(x\in B_v\), segue \((xZ)^2=Z\). O quociente \(N_v/Z\)
é abeliano, pois \([N_v,N_v]\subseteq Z\). Ele é gerado por
\(W_k/L_k\) e \(xZ\), todos elementos de ordem no máximo dois,
e tem ordem \(4\cdot2=8\). Conclui-se rigorosamente:
\[
\boxed{N_v/Z(N_v)\cong C_2^3.}
\]
Assim também
\[
\operatorname{Inn}(N_v)\cong C_2^3.
\]

A AH.747 fica resolvida: não é necessário determinar uma fórmula
coordenada para cada quadrado de levantamento, pois a decomposição
em cosets fornece diretamente a ordem dois de \(xZ\), e
\(2W_k\subseteq L_k\) fornece a ordem dois dos geradores de
\(W_k/L_k\). A forma de comutadores da AH.746 permanece válida
desde que as bases sejam escolhidas de acordo com a identificação
de \(W_k/L_k\) e a classe \(xZ\); a aplicação é alternada,
sobrejetiva e tem radical zero conforme a AH.742.

## Limites

A prova usa os resultados estruturais AH.736, AH.738 corrigida,
AH.741 e AH.742. Vale para M1–M3 e k≥1. Não identifica a colagem
original C15 nem resolve \(Wh(C_{15})\).
