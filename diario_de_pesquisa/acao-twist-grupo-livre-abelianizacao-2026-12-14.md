# Ação algébrica do twist sobre o grupo livre — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** cálculo condicional em convenção padrão; identificação geométrica dos geradores com o desenho de KWZ ainda precisa ser fixada.

## 1. Modelo do grupo fundamental

Identifique a esfera com quatro punctures com um disco contendo três punctures, deixando o quarto no exterior (equivalentemente, no ponto do infinito). Escolhidos caminhos-base padrão a partir de um ponto-base na borda, temos
\[
\pi_1(S^2_{4,*})\cong F_3=\langle x_1,x_2,x_3\rangle.
\]
O quarto meridiano é determinado pela relação de contorno, conforme a convenção de orientação e ordem dos caminhos.

## 2. Automorfismo de um Dehn twist envolvendo dois punctures

Suponha que o twist seja o Dehn twist positivo ao redor de uma curva simples que envolve precisamente os punctures 1 e 2, e que os caminhos-base sejam escolhidos de modo que o laço de contorno seja \(c=x_1x_2\). Uma convenção padrão para a ação induzida é
\[
\begin{aligned}
D_*(x_1)&=c x_1 c^{-1},\\
D_*(x_2)&=c x_2 c^{-1},\\
D_*(x_3)&=x_3,
\end{aligned}
\qquad c=x_1x_2.
\]
A convenção de twist negativo substitui esse automorfismo por seu inverso. Alterar a ordem dos caminhos-base ou a orientação pode trocar a fórmula por uma versão conjugada/inversa; por isso a identificação com os arcos da Figura 13 deve ser feita antes de declarar que esta é a fórmula exata para a matriz \(D=\begin{pmatrix}1&2\\0&1\end{pmatrix}\) do estudo.

A fórmula é um automorfismo: o produto \(x_1x_2\) permanece fixo, pois
\[
D_*(x_1x_2)=c(x_1x_2)c^{-1}=c.
\]
O terceiro gerador permanece fixo.

## 3. Consequência rigorosa na abelianização

Na abelianização \(H_1(F_3;\mathbb Z)\cong\mathbb Z^3\), conjugação desaparece. Portanto,
\[
[D_*(x_1)]=[x_1],\quad
[D_*(x_2)]=[x_2],\quad
[D_*(x_3)]=[x_3].
\]
Logo, neste modelo de twist puro,
\[
(D_*)_{\mathrm{ab}}=I_{3\times3}.
\]

Este é o cálculo correto da ação na abelianização do grupo fundamental, distinto do cálculo anterior do vetor de inclinação no recobrimento. Ele explica por que nenhuma obstrução baseada apenas em \(H_1\) pode distinguir uma classe livre de sua imagem por esse twist.

**Atenção:** identidade na abelianização não implica identidade em \(F_3\), igualdade de classes de conjugação, homotopia regular ou invariância de \(s_2(0)\).

## 4. Aplicação ao problema especial

Se a palavra cíclica de \(s_2(0)\) for \(w\), o teste correto será comparar
\[
[w]\quad\text{e}\quad[D_*(w)]
\]
em classes de conjugação (e, se a orientação da curva for esquecida, também considerar inversão). A fórmula acima fornece o substituto algébrico para aplicar ao traço, assim que a codificação combinatória da Figura 14 estiver fixada.

Não se atribui uma palavra a \(s_2(0)\) nesta etapa. O texto da fonte define a curva por seu levantamento na Figura 14(d), mas não fornece uma palavra em geradores livres nem caminhos-base explícitos. A Seção 5.2 identifica as curvas compactas com classes de homotopia livre de curvas imersas; a Seção 5.3 define \(s_{2n}(0)\) pelo levantamento da Figura 14(d). Fonte: Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, §§5.2–5.3, especialmente Definição 5.11 e Figura 14; DOI 10.1112/S0010437X24007152.

## 5. Pendência precisa

Para converter este cálculo condicional no automorfismo exato do nosso \(D\), falta:
1. identificar qual par de punctures é envolvido pelo twist horizontal na parametrização da Figura 13(c);
2. fixar a ordem e orientação dos três geradores a partir dos arcos parametrizadores;
3. verificar se a matriz adotada corresponde ao twist positivo ou negativo.

Depois disso, basta aplicar a substituição em uma palavra combinatória verificável de \(s_2(0)\) e reduzir palavras/conjugação. Até essa identificação, a fórmula é um modelo padrão útil, não uma prova específica sobre \(s_2(0)\).

**Conclusão:** a ação de um twist puro que envolve dois punctures é trivial em \(H_1\), mas pode ser não trivial em \(F_3\). A questão sobre \(s_2(0)\) permanece aberta. Não afirmar \(\Delta_D(0)=1\). Estudo em andamento, sem alegação de originalidade/prioridade.
