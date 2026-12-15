# Etapa 527 — ordem exata da fibra nos preenchimentos esféricos — 15/12/2026

## Objetivo

Refinar a análise da ordem da fibra central \(h\) nos preenchimentos com \(1\leq\Delta\leq5\), distinguindo resultados exatos de limites inferidos da homologia.

## Notação e homologia

Seja \(\Delta=|p-6q|\), com \(\gcd(p,q)=1\). A apresentação periférica adotada nas etapas anteriores fornece
\[
H_1(M_{p/q})\cong
\begin{cases}
\mathbb Z/|p|\mathbb Z,&p\ne0,\\
\mathbb Z,&p=0,
\end{cases}
\qquad [h]=6[\mu].
\]
Para \(p\ne0\),
\[
\operatorname{ord}_{H_1}([h])
=\frac{|p|}{\gcd(|p|,6)}.
\]
Se \(h\) tem ordem finita \(n\) em \(\pi_1\), então a ordem da imagem de \(h\) em qualquer quociente divide \(n\). Logo
\[
\boxed{\frac{|p|}{\gcd(|p|,6)}\mid \operatorname{ord}_{\pi_1}(h).}
\]
Essa é uma cota inferior divisória, não uma fórmula para a ordem exata.

## Caso \(\Delta=1\): ordem exata

O quociente pela fibra é o grupo triangular
\[
\langle A,B\mid A^2=B^3=(AB^{-1})=1\rangle,
\]
que é trivial: \(A=B\), e \(A^2=A^3=1\) força \(A=B=1\). Portanto, o grupo total é gerado por \(h\), logo é cíclico. Como sua abelianização tem ordem \(|p|\), o próprio grupo tem ordem \(|p|\). Assim,
\[
\boxed{\operatorname{ord}_{\pi_1}(h)=|p|\quad(\Delta=1).}
\]
A primitividade e \(\Delta=1\) implicam \(p=6q\pm1\), portanto \(p\ne0\).

## Casos \(\Delta=2,3,4,5\): centro identificado, ordem exata não determinada

O quociente pela fibra é, respectivamente, o grupo triangular orientado esférico \(S_3,A_4,S_4,A_5\). Esses grupos têm centro trivial. Como a fibra é central, qualquer elemento central do grupo total projeta-se no centro trivial do quociente e, portanto, pertence ao subgrupo da fibra. Consequentemente,
\[
\boxed{Z(\pi_1(M_{p/q}))=\langle h\rangle
\quad(2\le\Delta\le5).}
\]
A geometria esférica garante que o grupo total é finito, logo \(\langle h\rangle\) é cíclico finito. A homologia fornece apenas
\[
\frac{|p|}{\gcd(|p|,6)}
\mid \operatorname{ord}(h).
\]
Ela não determina, sozinha, a ordem exata. Para obtê-la é necessário calcular a extensão central (ou uma apresentação Seifert normalizada com convenções periféricas verificadas) e não apenas a abelianização.

## Exemplos de limites homológicos

Os exemplos abaixo ilustram somente o divisor inferior:

| \((p,q)\) | \(\Delta\) | \(\operatorname{ord}_{H_1}([h])\) | Conclusão |
|---|---:|---:|---|
| \((1,1)\) | 5 | 1 | ordem de \(h\) múltipla de 1 |
| \((8,1)\) | 2 | 4 | ordem de \(h\) múltipla de 4 |
| \((11,1)\) | 5 | 11 | ordem de \(h\) múltipla de 11 |
| \((13,2)\) | 1 | 13 | ordem exata de \(h\) é 13 |
| \((7,1)\) | 1 | 7 | ordem exata de \(h\) é 7 |

## Correção de escopo e cautela

A etapa 526 identificou corretamente a finitude da fibra nos regimes esféricos e a centralidade da fibra. Esta etapa explicita que a ordem exata nos casos \(\Delta=2,3,4,5\) ainda não foi calculada. Não se deve substituir essa lacuna por uma conjectura numérica ou por uma fórmula deduzida apenas de \(H_1\).

O verificador testa a fórmula exata em \(\Delta=1\), a identificação do centro via centro trivial dos quocientes triangulares e os divisores homológicos nos demais casos. Ele não afirma ter resolvido a ordem exata para \(\Delta=2,3,4,5\).

## Referências preliminares

- P. Orlik, *Seifert Manifolds*, para apresentações de grupos de Seifert e extensões centrais.
- D. Rolfsen, *Knots and Links*, para grupo do trevo, periferia e cirurgia de Dehn.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, para grupos triangulares e geometria esférica.

Conferir edições, páginas e convenções de orientação antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
