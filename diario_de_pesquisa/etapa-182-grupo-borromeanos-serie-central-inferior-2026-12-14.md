# Etapa 182 — O grupo dos borromeanos e a série central inferior — 14/12/2026

## 1. Objetivo

Estudar o que a série central inferior do grupo do complemento registra sobre os borromeanos e distinguir:
- o grupo nilpotente abstrato;
- a posição das longitudes nos quocientes nilpotentes;
- a informação periférica que contém o invariante triplo de Milnor.

Seja
\[
G=\pi_1(S^3\setminus L),\qquad L=K_1\cup K_2\cup K_3.
\]
A série central inferior é
\[
G_1=G,\qquad G_{q+1}=[G,G_q].
\]
Usaremos a convenção de comutador
\[
[x,y]=xyx^{-1}y^{-1}.
\]

## 2. Primeiro quociente: abelianização

Para qualquer enlace orientado de três componentes,
\[
G/G_2\cong H_1(S^3\setminus L;\mathbb Z)\cong\mathbb Z^3,
\]
com base dada pelas classes dos meridianos \(m_1,m_2,m_3\).

A classe de uma longitude preferida \(\lambda_i\) na abelianização é determinada pelos números de enlace com as outras componentes:
\[
[\lambda_i]_{\mathrm{ab}}
=\sum_{j\ne i}\operatorname{lk}(K_i,K_j)[m_j].
\]
Nos borromeanos todos os números de enlace par a par são zero. Portanto,
\[
\lambda_i\in G_2\quad(i=1,2,3).
\]

Isso explica por que a abelianização não detecta o enlace: ela é a mesma \(\mathbb Z^3\) do enlace trivial de três componentes.

## 3. Segundo quociente: comutadores de grau dois

Para o grupo livre \(F=F(m_1,m_2,m_3)\), o quociente
\[
F_2/F_3
\]
é livre abeliano de posto três, com base de comutadores básicos
\[
[m_1,m_2],\quad [m_1,m_3],\quad [m_2,m_3].
\]
No quociente \(F/F_3\), os comutadores são centrais, pois todos os comutadores de peso três são anulados.

A longitude da terceira componente obtida na Etapa 179 é
\[
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}
=[m_2^{-1},m_1].
\]
Com a convenção fixada, no quociente de classe dois:
\[
[m_2^{-1},m_1]\equiv[m_1,m_2]\pmod{F_3}.
\]
A igualdade é no quociente \(F/F_3\), não uma identidade literal entre palavras no grupo livre.

A expansão de Magnus confirma a classe:
\[
E(\lambda_3)=1+X_1X_2-X_2X_1+O(3).
\]
O termo de grau dois é precisamente o comutador de Lie
\[
[X_1,X_2]=X_1X_2-X_2X_1.
\]

## 4. O quociente \(G/G_3\) dos borromeanos

O teorema de apresentação nilpotente de Milnor afirma, para uma escolha de basamento, que \(G/G_q\) pode ser apresentado por meridianos, pelas relações de comutação entre cada meridiano e sua longitude representada no quociente, e pelas relações de \(F_q\).

Para \(q=3\), como cada longitude dos borromeanos tem abelianização nula, sua representante pertence a \(F_2\). Logo,
\[
[m_i,\ell_i]\in F_3.
\]
Essas relações já são anuladas ao impor \(F_3=1\). Assim, para os meridianos escolhidos,
\[
G/G_3\cong F/F_3.
\]
É o grupo nilpotente livre de classe dois em três geradores.

**Consequência importante:** como grupo abstrato, \(G/G_3\) dos borromeanos coincide com o quociente correspondente do enlace trivial de três componentes. Portanto, esse quociente abstrato, isoladamente, não distingue os dois enlaces.

O dado adicional está nas classes das longitudes preferidas:
\[
\lambda_3\equiv[m_1,m_2]\pmod{G_3},
\]
com relações cíclicas análogas para as outras componentes, até os sinais determinados pelas orientações e pela ordenação. No enlace trivial, as longitudes preferidas são triviais. É a estrutura periférica — meridianos junto com longitudes — que registra a diferença.

## 5. Onde aparece o invariante triplo

O primeiro termo não nulo da longitude \(\lambda_3\) está em grau dois. Seu coeficiente de \(X_1X_2\) é \(+1\), portanto, com as convenções das etapas anteriores,
\[
\bar\mu(123)=1.
\]

A correspondência entre o termo de grau dois da longitude e a classe em \(F_2/F_3\) é a ponte entre:
- a série central inferior;
- a álgebra de Lie graduada associada;
- a expansão de Magnus;
- o invariante triplo de Milnor.

A apresentação de Milnor para os quocientes nilpotentes e a leitura das longitudes são discutidas por Davis, Nagel, Orson e Powell. A exposição de Peter Teichner também ilustra explicitamente, para os borromeanos, a correspondência entre \([x_1,x_2]=\ell_3\) e \(X_1X_2-X_2X_1\).

## 6. O que esta etapa não conclui

1. Não afirma que \(G\) seja isomorfo ao grupo livre \(F\). A igualdade demonstrada é apenas \(G/G_3\cong F/F_3\).
2. Não afirma que o quociente abstrato \(G/G_3\) distingue os borromeanos do unlink; ele não distingue.
3. Não afirma que a palavra exata da longitude seja independente do basamento. A classe relevante e os coeficientes devem ser interpretados com as convenções de Milnor.
4. Não calcula integralmente \(G/G_4\). Esse quociente envolve relações de peso três e será objeto de etapa posterior.
5. A igualdade \(\lambda_3\equiv[m_1,m_2]\) é no quociente de classe dois, não no grupo livre sem quociente.

**Correção de notação:** quando uma expansão retém todos os termos até grau quatro, o resto correto é \(O(5)\). Essa é a convenção usada no documento e no script da Etapa 180.

## 7. Quadro de resultados

| Objeto | Resultado para os borromeanos | O que registra |
|---|---|---|
| \(G/G_2\) | \(\mathbb Z^3\) | Meridianos e números de enlace |
| \(G_2/G_3\) | \(\mathbb Z^3\) | Comutadores básicos de peso dois |
| \(G/G_3\) | Livre nilpotente de classe dois, posto três | Grupo abstrato; não distingue do unlink |
| Longitude \(\lambda_3\) em \(G_2/G_3\) | \([m_1,m_2]\), nas convenções adotadas | Informação tripla periférica |
| Coeficiente de Magnus \(X_1X_2\) | \(+1\) | \(\bar\mu(123)=1\) |

## 8. Referências

- C. W. Davis, M. Nagel, P. Orson e M. Powell, “Surface Systems and Triple Linking Numbers”, *Indiana University Mathematics Journal* 69 (2020), 2505–2546. Ver introdução, seção 1.3 e Teorema 6.1. https://www.maths.gla.ac.uk/~mpowell/Milnor-invariants-pub.pdf
- P. Teichner, “A Very Informal Introduction to Whitney Towers, Part 2”, HIM, 2016, seção “Milnor invariants, lower central series, and Magnus expansion”. https://people.mpim-bonn.mpg.de/teichner/ewExternalFiles/HIM-2016-Part%202.pdf
- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319. https://arxiv.org/abs/1812.03319
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 183 — avançar para o quociente \(G/G_4\): estudar as relações de peso três induzidas pelas longitudes dos borromeanos, a centralidade dos comutadores de peso dois no quociente de classe dois e o que muda ao passar para classe três.
