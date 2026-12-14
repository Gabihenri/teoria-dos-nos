# Estabilizador do tangle racional trivial — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo do estabilizador efetivo nas inclinações.

Na convenção fracionária \(A\cdot r=(ar+b)/(cr+d)\), o grupo puro de quatro pontos atua por \(\Gamma(2)\). Para \(Q_0\), a condição de estabilização é \(A\cdot0=0\), isto é, \(b=0\). A condição \(\det A=1\) dá \(a=d=\pm1\); em \(PSL(2,\mathbb Z)\), escolhemos \(a=d=1\). A congruência módulo dois exige \(c=2n\). Logo,
\[
\operatorname{Stab}_{\Gamma(2)}(0)
=
\left\langle
\begin{pmatrix}1&0\\2&1\end{pmatrix}
\right\rangle
\cong\mathbb Z.
\]

A transformação geradora é \(r\mapsto r/(2r+1)\), que fixa \(0\). Não confundir com a torção superior \(r\mapsto r+2\), que leva \(Q_0\) a \(Q_2\) e não estabiliza \(Q_0\).

Limite: resultado para a ação projetiva efetiva em tangles racionais, com identificação padrão \(P_4(S^2)\cong\Gamma(2)\). Para outra base, o subgrupo é conjugado. Não se estende automaticamente a tangles arbitrários.

Próximo: fórmula do estabilizador para inclinação geral \(p/q\).
