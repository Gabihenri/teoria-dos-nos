# AH.7.742-C15 — ação do normalizador e estrutura dos comutadores

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53124357446`; job `verify` e etapa de verificação concluídos com sucesso).

Fixe \(B_v\) e \(N_v=N_{Q_k}(B_v)\). Pela AH.741,
\[
N_v=(W_k/N)\sqcup((v+W_k)g/N),\qquad
W_k=K^{-1}(L_k),\quad K=H-I.
\]
Como \(K^2=-2K\), temos
\[
K(W_k)=2^{k-1}D,\qquad K(L_k)=2^kD.
\]
Logo a aplicação induzida
\[
W_k/L_k\longrightarrow 2^{k-1}D/2^kD,
\quad w+L_k\mapsto Kw+2^kD
\]
é um isomorfismo \(C_2^2\).

A conjugação por \(t_w\), para \(w\in W_k\), fixa as translações
de \(L_k/N\) e desloca \(x=t_vgN\) por \(Kw\). Assim,
\[
[N_v,N_v]=2^{k-1}D/2^kD\cong C_2^2.
\]
Esse derivado é central em \(N_v\), pois está contido em \(L_k/N\).
Portanto \(N_v\) é não abeliano e nilpotente de classe exatamente 2,
para todo \(k\ge1\).

Além disso,
\[
Z(N_v)=L_k/N=Z(Q_k),\qquad
N_v/Z(N_v)\cong C_2^3,
\]
e
\[
N_v/B_v\cong W_k/L_k\cong C_2^2.
\]
A ação de \(N_v/B_v\) em \(B_v\) é não trivial e sua imagem
é precisamente o subgrupo \(C_2^2\) acima. Isso refina a igualdade
de índices da AH.741: o quociente do normalizador não é apenas de
ordem quatro; ele mede exatamente o subgrupo derivado central.

## Limites

A estrutura vale para os modelos M1–M3 e todo k≥1. Não identifica
a colagem original C15 nem resolve \(Wh(C_{15})\).
