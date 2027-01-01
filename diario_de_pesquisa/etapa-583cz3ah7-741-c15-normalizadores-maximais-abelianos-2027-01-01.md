# AH.7.741-C15 — normalizadores dos subgrupos maximais \(B_v\)

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53124269685`; job `verify` e etapa de verificação concluídos com sucesso).

Para \(B_v=C_{Q_k}(t_vg)\), a conjugação por \(t_w\) desloca
o parâmetro \(v\) por \(-Kw\), enquanto a conjugação por \(t_wg\)
o desloca por \(Kv-Kw\), com \(K=H-I\). Logo o estabilizador
do parâmetro \(v+L_k\) é dado por
\[
W_k=\{w\in\Lambda:Kw\in L_k\}.
\]
Como \(K^2=-2K\) e \(K\Lambda=D\), a condição equivale a
\[
Kw\in2^{k-1}D.
\]
Portanto
\[
[\Lambda:W_k]=2^{2k-2},\qquad
[W_k:L_k]=4.
\]
O normalizador é
\[
\boxed{N_{Q_k}(B_v)=
(W_k/N)\sqcup((v+W_k)g/N).}
\]
Consequentemente,
\[
\boxed{N_{Q_k}(B_v)/B_v\cong C_2\times C_2,}
\]
pois o quociente tem ordem 4 e os dois geradores independentes
podem ser tomados a partir das duas coordenadas de
\(2^{k-1}D/2^kD\). O índice do normalizador em \(Q_k\), entendido
como índice de subgrupos, é
\[
[Q_k:N_{Q_k}(B_v)]=2^{2k-2},
\]
coincidindo com a órbita de conjugação obtida na AH.740.

Para k=1, \(W_1=\Lambda\), de modo que \(B_v\) é normal.
Para k≥2, \(W_k\) é próprio e \(B_v\) não é normal. O normalizador
é independente do modelo M1/M2/M3 na forma estrutural.

## Limites

A conclusão \(N(B_v)/B_v\cong C_2^2\) depende de a extensão do
quociente ser split; isso deve ser verificado pela relação quadrática
do gerador e não apenas pela ordem. O verificador atual confirma os
índices e a forma do normalizador, não constitui sozinho prova da
estrutura interna do quociente. A demonstração estrutural deve checar
explicitamente essa relação. Escopo: modelos codificados; sem
identificação de C15 ou conclusão sobre \(Wh(C_{15})\).
