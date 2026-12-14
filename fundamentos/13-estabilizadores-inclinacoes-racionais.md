# Estabilizadores de tangles racionais de inclinação arbitrária

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** cálculo explícito demonstrado para a ação efetiva do grupo de mapeamento puro; levantamento ao grupo de tranças puras esféricas incluído.

## 1. Convenções

Seja \(Q_{p/q}\) um tangle racional de inclinação \(p/q\in\mathbb Q\cup\{\infty\}\), com \(\gcd(p,q)=1\). Para \(\infty\), usamos o vetor primitivo \((p,q)=(1,0)\).

A ação projetiva é
\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}\cdot r
=\frac{ar+b}{cr+d}.
\]
O grupo de mapeamento puro da esfera com quatro pontos marcados é identificado, na convenção modular adotada, com \(\Gamma(2)\subset PSL(2,\mathbb Z)\). O grupo de tranças puras esféricas \(P_4(S^2)\) não é esse grupo: há a sequência central
\[
1\longrightarrow\mathbb Z/2
\longrightarrow P_4(S^2)
\longrightarrow\operatorname{PMod}(S^2,4)
\longrightarrow1.
\]
O elemento central de ordem dois está no núcleo da ação efetiva sobre inclinações.

## 2. Construção de um conjugador

Como \(\gcd(p,q)=1\), existem inteiros \(a,c\) tais que
\[
aq-cp=1.
\]
Defina
\[
M_{p/q}=
\begin{pmatrix}
a&p\\c&q
\end{pmatrix}\in SL(2,\mathbb Z).
\]
Então
\[
M_{p/q}\cdot0=\frac pq.
\]

O estabilizador de \(0\) em \(\Gamma(2)\) é gerado por
\[
U=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]
Como \(\Gamma(2)\) é normal em \(PSL(2,\mathbb Z)\), o estabilizador de \(p/q\) é
\[
\operatorname{Stab}_{\Gamma(2)}(p/q)
=M_{p/q}\operatorname{Stab}_{\Gamma(2)}(0)M_{p/q}^{-1}.
\]
Logo, é cíclico infinito.

## 3. Fórmula matricial explícita

Calculando a conjugação,
\[
M_{p/q}U^nM_{p/q}^{-1}
=
\begin{pmatrix}
1+2npq&-2np^2\\
2nq^2&1-2npq
\end{pmatrix}.
\]
Portanto,
\[
\boxed{
\operatorname{Stab}_{\Gamma(2)}(p/q)
=
\left\langle
\begin{pmatrix}
1+2pq&-2p^2\\
2q^2&1-2pq
\end{pmatrix}
\right\rangle
\cong\mathbb Z.
}
\]
A escolha de \(a,c\) não aparece na matriz final: o estabilizador depende apenas da inclinação. Trocar o gerador pelo inverso corresponde a inverter a orientação do Dehn twist.

A matriz tem determinante
\[
(1+2pq)(1-2pq)+4p^2q^2=1,
\]
e fixa \(p/q\) pela ação fracionária. Seus elementos são congruentes à identidade módulo dois.

## 4. Estabilizador no grupo de tranças puras esféricas

Pela sequência central da Seção 1, o estabilizador em \(P_4(S^2)\) é a pré-imagem do subgrupo cíclico acima. Se \(\widetilde U_{p/q}\) é qualquer levantamento do gerador e \(\omega\) é o elemento central de ordem dois, então
\[
\operatorname{Stab}_{P_4(S^2)}(Q_{p/q})
=
\langle\widetilde U_{p/q},\omega\rangle
\cong\mathbb Z\times\mathbb Z/2.
\]
A razão é que \(\omega\) é central, tem ordem dois, e \(\widetilde U_{p/q}\) tem ordem infinita porque sua imagem tem ordem infinita. Assim, não há relação não trivial entre as potências de \(\widetilde U_{p/q}\) e \(\omega\).

## 5. Exemplos

### Inclinação \(0/1\)

\[
G_{0/1}=
\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad
r\mapsto\frac r{2r+1}.
\]

### Inclinação \(1/1\)

\[
G_{1/1}=
\begin{pmatrix}3&-2\\2&-1\end{pmatrix},
\qquad
r\mapsto\frac{3r-2}{2r-1}.
\]
Substituindo \(r=1\), obtemos \(1\).

### Inclinação \(1/0=\infty\)

\[
G_{1/0}=
\begin{pmatrix}1&-2\\0&1\end{pmatrix},
\qquad
r\mapsto r-2.
\]
A inclinação \(\infty\) é fixa.

## 6. Alcance e limitações

O resultado vale para a ação efetiva nas classes de tangles racionais e para a convenção de quatro pontos marcados adotada. Ele não calcula:
- estabilizadores de tangles não racionais;
- estabilizadores sob equivalências que permitem permutar os pontos marcados;
- a ação em tangles com número diferente de quatro extremidades;
- o núcleo de representações adicionais associadas a invariantes de tangles mais finos.

O fator \(\mathbb Z/2\) é específico da passagem de tranças esféricas para classes de mapeamento na esfera. Não deve ser omitido quando o grupo atuante é \(P_4(S^2)\).

## 7. Referências

- L. Chen e N. Salter, “Section problems for configurations of points on the Riemann sphere”, seção 2.6: sequência central entre grupos de tranças esféricas e grupos de mapeamento. https://nsalter.science.nd.edu/research/sphericalbraid.pdf.
- P. R. Cromwell, *Knots and Links*, Cambridge University Press, 2004, capítulo 8, “Rational Tangles”, DOI: https://doi.org/10.1017/CBO9780511809767.010.
- A. Maloney, H. Maxfield e G. S. Ng, “A conformal block Farey tail”, seção 5.2: ação modular em tangles racionais e estabilizador de uma inclinação. https://arxiv.org/abs/1609.02165.
