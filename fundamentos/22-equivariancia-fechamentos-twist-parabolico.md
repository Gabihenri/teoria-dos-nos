# Equivariância dos fechamentos e obstrução a simetria topológica parabólica

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição condicional demonstrada a partir do Lema 5.4; não demonstra estabilização da multicurva especial.

## 1. Convenção de inclinações

Usamos a ação fracionária
\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}\cdot x
=\frac{ax+b}{cx+d}.
\]
O elemento
\[
g=\begin{pmatrix}1&0\\2&1\end{pmatrix}
\]
é parabólico, fixa a inclinação \(0\) e atua por
\[
g(x)=\frac{x}{2x+1}.
\]
Em particular,
\[
g\left(\frac1{2n}\right)
=\frac{1}{2(n+1)}.
\]
A matriz é a convenção de gerador do estabilizador puro de \(0\); inversão do sentido do twist substitui \(g\) por \(g^{-1}\) e troca \(n+1\) por \(n-1\).

## 2. Equivariância do preenchimento

Se \(T\) é um tangle de Conway e \(Q_r\) o tangle racional de inclinação \(r\), o fechamento \(T(r)\) é a colagem de \(T\) com \(Q_r\).

Se \(g\) é um difeomorfismo da esfera de quatro furos que representa a ação na fronteira, a naturalidade da colagem dá
\[
(gT)(r)\cong T(g^{-1}r),
\]
com a convenção de ação à esquerda. Equivalentemente, após substituir \(r\) por \(g(r)\),
\[
(gT)(g(r))\cong T(r).
\]
A igualdade é uma igualdade de tipos de fechamento, com a identificação da fronteira transportada por \(g\). Ela não afirma que \(gT\cong T\).

## 3. Proposição — ausência de simetria topológica

Suponha que:
1. \(\widetilde{\mathrm{Kh}}(T)\) contém somente componentes de inclinação \(0\);
2. pelo menos uma dessas componentes é especial;
3. \(g\) é o Dehn twist acima, ou seu inverso, atuando na parametrização da fronteira.

Então
\[
gT\not\cong T
\]
como tangles relativos à parametrização apontada da fronteira.

**Demonstração.** Pelo Lema 5.4 de Kotelskiy–Lidman–Moore–Watson–Zibrowius, os fechamentos
\[
K_n=T\left(\frac1{2n}\right)
\]
são dois a dois não isotópicos para \(n\ne m\).

Suponha, por contradição, que exista uma equivalência de tangles relativos \(gT\cong T\), compatível com a parametrização de fronteira especificada. Ao colar o mesmo tangle racional de inclinação \(r\) nos dois lados, obtemos
\[
(gT)(r)\cong T(r).
\]
Pela equivariância do preenchimento,
\[
(gT)(g(r))\cong T(r).
\]
Com \(r=1/(2n)\), resulta
\[
T\left(\frac1{2(n+1)}\right)
\cong
T\left(\frac1{2n}\right),
\]
contradizendo o Lema 5.4. Para \(g^{-1}\), usa-se \(n-1\). \(\square\)

**Observação de categoria.** A conclusão exige equivalência que respeite a parametrização apontada da fronteira. Se a equivalência puder aplicar uma permutação adicional dos quatro pontos ou uma transformação externa da fronteira, essa transformação deve ser incorporada na fórmula de preenchimento; não se pode aplicar a contradição sem recalcular a órbita de inclinações.

## 4. O que este resultado resolve — e o que não resolve

O resultado prova que, para tangles na classe do Lema 5.4, o twist parabólico não pode estabilizar o próprio tangle na categoria relativa indicada.

Ele **não** prova que
\[
g\widetilde{\mathrm{Kh}}(T)=\widetilde{\mathrm{Kh}}(T).
\]
Essa igualdade exige calcular a ação sobre todas as componentes especiais e racionais, incluindo bigraduações. A não invariância topológica do tangle não implica não invariância do invariante, nem o contrário.

Portanto, temos agora uma obstrução concreta para o estabilizador topológico, mas o problema original — encontrar discrepância entre estabilizador do invariante e estabilizador do tangle — continua dependendo da ação explícita sobre \(\mathbf s_{2n}(0)\).

## 5. Referência

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930, especialmente Lema 5.4 e §2.2. DOI: https://doi.org/10.1007/s00208-023-02697-5.
