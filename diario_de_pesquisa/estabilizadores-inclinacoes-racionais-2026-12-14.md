# Estabilizadores para inclinação racional geral — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** fórmula explícita obtida.

Para \(p/q\) primitivo, escolhem-se \(a,c\in\mathbb Z\) com \(aq-cp=1\) e
\[
M=\begin{pmatrix}a&p\\c&q\end{pmatrix},\quad M\cdot0=p/q.
\]
Conjugando o gerador \(U=\begin{pmatrix}1&0\\2&1\end{pmatrix}\), resulta
\[
G_{p/q}=
\begin{pmatrix}
1+2pq&-2p^2\\
2q^2&1-2pq
\end{pmatrix}.
\]
Assim, o estabilizador efetivo em \(\Gamma(2)\) é \(\langle G_{p/q}\rangle\cong\mathbb Z\).

Correção conceitual: \(P_4(S^2)\) tem núcleo central \(\mathbb Z/2\) ao projetar no grupo de mapeamento puro da esfera com quatro pontos. O estabilizador no grupo de tranças puras esféricas é a pré-imagem, isomorfa a \(\mathbb Z\times\mathbb Z/2\), pois um levantamento do gerador tem ordem infinita e o núcleo central comuta.

A fórmula foi verificada diretamente: determinante um, congruência identidade módulo 2 e fixação de \(p/q\). Exemplos 0, 1 e infinito foram registrados no Fundamento XIII.
