# AH.7.802-C15 — teste de twists sobre reflexão integral

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Configuração

Usamos a reflexão integral identificada em AH.800:
\[
X=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},\quad
U_r=T=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U_s=\begin{pmatrix}1&2\\-1&-3\end{pmatrix}.
\]
Verificamos que X²=I, X≡I (mod 2), U_r≡U_s≡T (mod 2)
e U_sU_r=X.

Para cada modelo M2/M3, k=1, mantemos os blocos finitos
determinados pelos geradores D8 e percorremos todos os
τ_r,τ_s∈F₂⁶. São 4096 pares por modelo. Cada par é testado
diretamente na igualdade de automorfismos SRSR=1.

## Limites

O teste cobre uma reflexão e um U_r específico. Mesmo se
a fibra for vazia, isso não elimina outras reflexões ou
outros U_r. Se não for vazia, fornece seções explícitas
nessa fibra, mas não classifica todas as seções integrais.
