# Ação de D₀ nos vértices dos arcos parametrizadores — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo exato na rede do recobrimento; identificação geométrica dos arcos individuais ainda pendente.

## 1. Convenções geométricas da fonte

Em *Thin links and Conway spheres*, §5.3 e §6.1, o recobrimento usado é
\[
\mathbb R^2\setminus\mathbb Z^2\longrightarrow S^2_{4,*}.
\]
Os punctures não especiais são representados por pontos da rede \(\mathbb Z^2\), enquanto o puncture especial é representado por quadrados marcados. A fonte afirma que os arcos parametrizadores terminam nos vértices desses quadrados (Figura 13(d), texto imediatamente após a Figura 14).

Na Figura 14(d), os lifts de \(s_{2n}(0)\) e \(r_n(0)\) são desenhados relativamente a essa rede marcada. A Figura 16 fornece os domínios locais usados para calcular os graus.

## 2. Cálculo da ação linear

Fixamos a matriz que está sendo investigada:
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D_0(x,y)=(x+2y,y).
\]

### 2.1. Punctures da rede

Para qualquer \(p=(m,n)\in\mathbb Z^2\),
\[
D_0(m,n)=(m+2n,n).
\]
Logo \(D_0\) preserva \(\mathbb Z^2\). O deslocamento horizontal \(2n\) é par; em particular, a classe de \(m\) módulo 2 é preservada.

### 2.2. Vértices dos quadrados marcados

Um vértice de um quadrado unitário centrado em um ponto da rede tem a forma
\[
v=(m+\varepsilon_x/2,n+\varepsilon_y/2),
\qquad \varepsilon_x,\varepsilon_y\in\{\pm1\}.
\]
Então
\[
D_0(v)-v=(2n+\varepsilon_y,0).
\]
Como \(2n+\varepsilon_y\) é ímpar, o deslocamento horizontal de todo vértice é ímpar.

Em particular, no quociente do recobrimento por translações de deck \(2\mathbb Z^2\), o deslocamento do vértice tem classe
\[
(1,0)\in (\mathbb Z/2)^2,
\]
e não classe zero. Assim, a ação de \(D_0\) preserva a rede de punctures, mas não fixa ponto a ponto a classe dos vértices dos quadrados.

## 3. Consequência para a parametrização Khovanov

Os geradores da descrição por curvas são interseções com os dois arcos parametrizadores. Como esses arcos terminam nos vértices dos quadrados especiais, o cálculo acima impede a inferência simplista de que a parametrização fixa é preservada ponto a ponto por \(D_0\).

Isso não prova, por si só, que os dois arcos são trocados entre si, nem determina a imagem completa de cada arco: para isso é necessário identificar quais vértices específicos são os extremos dos dois arcos na Figura 13(c–d), e acompanhar os lifts escolhidos. Também não prova que a curva \(s_{2n}(0)\) muda de classe livre.

O que fica estabelecido é uma obstrução à estratégia de declarar a parametrização fixa invariante apenas porque \(D_0(\mathbb Z^2)=\mathbb Z^2\).

## 4. Consequência para a graduação

A graduação dos geradores é calculada por domínios relativos aos arcos parametrizadores. A fonte fornece, para domínios de conexão,
\[
\delta(x')-\delta(x)=-2e(\varphi),
\]
e descreve na Figura 16 os segmentos básicos em faces \(S\) e \(D\).

Como os extremos dos arcos não são fixados ponto a ponto pela ação de \(D_0\), não se pode comparar os mesmos geradores usando a identidade geométrica da curva sem antes construir a correspondência dos arcos e dos geradores. O deslocamento ímpar calculado acima não fornece, isoladamente, um valor de shift de graduação.

Portanto, permanecem em aberto:
- a imagem explícita dos dois arcos parametrizadores;
- a bijeção induzida nos geradores de \(s_{2n}(0)\);
- a comparação dos domínios e seus números de Euler;
- o shift absoluto e a identidade \(\Delta_D(0)=1\).

## 5. Referência primária

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), 1467–1524, DOI: 10.1112/S0010437X24007152. Ver §5.3, Figura 13(d), Figura 14(d), §6.1, Figura 16, Lema 6.1 e Corolário 6.4.

PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf

## Conclusão

Foi calculado exatamente que \(D_0\) preserva os punctures da rede, mas desloca cada vértice dos quadrados marcados por uma quantidade horizontal ímpar. Isso identifica o ponto preciso onde a parametrização fixa pode falhar e por que a análise graduada precisa transportar explicitamente os arcos. Nenhuma afirmação sobre shift nulo ou invariância graduada foi deduzida.
