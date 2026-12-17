# Lema da reciprocidade da função geradora das variações

## Definição

Seja \(\mathcal X\) o conjunto finito de trocas direcionadas válidas, e seja \(\Delta(x)\in\mathbb Z\) a variação assinada. Defina a função geradora de Laurent
\[
P(z)=\sum_{x\in\mathcal X}z^{\Delta(x)}
=\sum_{d\in\mathbb Z}H(d)z^d,
\]
onde \(H(d)=|\{x:\Delta(x)=d\}|\).

## Teorema

Se existe uma involução sem pontos fixos \(\iota:\mathcal X\to\mathcal X\) tal que \(\Delta(\iota(x))=-\Delta(x)\), então
\[
\boxed{P(z)=P(z^{-1}).}
\]
Equivalentemente, \(H(d)=H(-d)\) para todo inteiro \(d\).

### Demonstração

A involução induz uma bijeção entre o conjunto das ocorrências com variação \(d\) e o conjunto das ocorrências com variação \(-d\). Logo \(H(d)=H(-d)\). Portanto,
\[
P(z)=H(0)+\sum_{d>0}H(d)(z^d+z^{-d}),
\]
que é manifestamente invariante por \(z\mapsto z^{-1}\). \(\square\)

## Especialização à instância AH.478–AH.480

O histograma homologado tem suporte em \([-8,8]\) e fornece
\[
\begin{aligned}
P(z)={}&112552\\
&+84512(z+z^{-1})\\
&+94504(z^2+z^{-2})\\
&+91136(z^3+z^{-3})\\
&+50960(z^4+z^{-4})\\
&+24848(z^5+z^{-5})\\
&+10272(z^6+z^{-6})\\
&+1408(z^7+z^{-7})\\
&+432(z^8+z^{-8}).
\end{aligned}
\]
Em particular, \(P(1)=828696\), o número de trocas direcionadas válidas.

Os momentos são obtidos formalmente por
\[
\left.\left(z\frac{d}{dz}\right)^kP(z)\right|_{z=1}
=\sum_x\Delta(x)^k.
\]
A reciprocidade implica o anulamento dos momentos ímpares quando a soma é finita e a especialização em \(z=1\) é definida. Os momentos pares da instância foram calculados exatamente:
\[
M_2=6371488,\quad M_4=112033888,\quad
M_6=2855399008,\quad M_8=92571596128.
\]

## Escopo

A identidade de reciprocidade é uma consequência algébrica da involução AH.479 e da contagem AH.478. Os coeficientes acima são dados finitos da instância auxiliar de árvores geradoras. Não constituem invariante de nó/enlace, distribuição probabilística nem afirmação de universalidade topológica.
