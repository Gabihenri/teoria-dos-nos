# Ação do twist sobre a família parametrizadora e a graduação

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** cálculo geométrico exato; deslocamento absoluto de graduação ainda em aberto.

## 1. Linearidade no sentido formal

A Definição 4.14 de *Thin links and Conway spheres* chama uma curva \(\gamma\subset S^2_4\) de linear se existe uma inclinação racional \(s\) tal que, para toda vizinhança aberta \(U\) de \(s\) no espaço de inclinações, há um representante homotópico \(\gamma_U\) cujas inclinações tangentes no levantamento estão todas em \(U\).

Na Seção 5.3, os autores afirmam que os levantamentos das componentes de \(\widetilde{\mathrm{Kh}}(T)\) podem ser isotopados para vizinhanças arbitrariamente pequenas de retas de inclinação racional. Portanto, a propriedade formal de linearidade inclui as componentes especiais \(s_{2n}(0)\). Não se trata de afirmar que o desenho imerso seja uma reta euclidiana.

## 2. Ação explícita do twist

Com a convenção matricial já fixada,
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D(x,y)=(x+2y,y).
\]
Para uma reta horizontal \(y=c\),
\[
D(\{y=c\})=\{y=c\}.
\]
Para uma reta vertical \(x=k\),
\[
D(\{x=k\})=\{x-2y=k\},
\]
que tem inclinação \(dy/dx=1/2\) (equivalentemente, a equação \(x-2y=k\)). A imagem da família vertical é, portanto, uma família oblíqua.

## 3. Consequência para a graduação de inclinação zero

O Lema 6.6 afirma que, para uma curva linear de inclinação \(s\), os pontos de interseção com linhas horizontais têm graduação constante \(\delta_-\) se \(s\ne0\), e os pontos de interseção com linhas verticais têm graduação constante \(\delta_{|}\) se \(s\ne\infty\).

Para \(s=0\), o dado controlado pelo lema é \(\delta_{|}\), na família vertical. O cálculo acima mostra que \(D\) não preserva essa família como conjunto: ela é levada a linhas de inclinação \(1/2\). Assim, não se pode deduzir a invariância da decoração \(\delta_{|}\) apenas da invariância da inclinação zero.

## 4. O que o cálculo não demonstra

A observação geométrica não prova que a graduação muda. A ação de mapeamento transporta também a curva, e a comparação correta precisa considerar a identificação entre os pontos de interseção e os arcos parametrizadores. A graduação dos pontos correspondentes deve ser calculada por domínios de conexão, usando
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
e, para interseções,
\[
\delta(\bullet)=\delta(y)-\delta(x)-\frac12+2e(\varphi)
\]
na convenção da Seção 6.1.

O próximo cálculo deve comparar os pontos da curva original com a família vertical e os pontos da curva transformada com a família oblíqua transportada, incluindo a contribuição de Euler dos domínios que realizam essa identificação. Sem essa correspondência, não há deslocamento graduado determinado.

## 5. Fontes

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Definição 4.14; Seção 5.3; Seção 6.1, Lemas 6.1–6.2; Seção 6.2, Lema 6.6. DOI: https://doi.org/10.1112/S0010437X24007152.
