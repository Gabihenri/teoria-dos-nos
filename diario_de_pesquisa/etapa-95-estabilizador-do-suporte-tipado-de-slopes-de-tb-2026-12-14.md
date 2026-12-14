# Etapa 95 — Estabilizador do suporte tipado de slopes de T_b — 14/12/2026

## 1. Dados de partida

A Tabela 2 de Kotelskiy–Watson–Zibrowius (KWZ24) registra para \(T_b\):
\[
\widetilde{Kh}(T_b)=
\left\{
s_4(\infty):4\delta_-^{11/2}+12\delta_-^{9/2}+8\delta_-^{7/2};
\quad s_4(4):\delta_{|}^{3}+\delta_{|}^{4};
\quad r_1(15/4):\delta_{|}^{3}
\right\}.
\]
Assim, o suporte de slopes é \(\{\infty,4,15/4\}\), com os dois primeiros slopes de tipo especial e o terceiro de tipo racional.

A classificação do artigo distingue componentes racionais e especiais. A discussão da ação de classes de mapeamento em §5.4 ressalta expressamente que a afirmação ali é não graduada; por isso, esta etapa não usa a graduação como invariante sob a ação.

## 2. Convenção da ação

Usamos a convenção de §5.3:
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1,
\]
e a ação sobre o slope \(t\) é
\[
f_A(t)=\frac{p+st}{q+rt}.
\]
Em particular, \(f_A(\infty)=s/r\).

## 3. Cálculo do estabilizador

Considere uma classe de mapeamento que preserve o suporte tipado:
- o slope racional \(15/4\) deve permanecer em \(15/4\), pois é o único slope racional no suporte;
- os slopes especiais \(\infty\) e \(4\) podem, a priori, ser fixados ou permutados.

**Caso I — os três slopes são fixados.** Uma transformação de Möbius que fixa três pontos distintos é a identidade.

**Caso II — \(\infty\) e \(4\) são permutados.** As condições
\[
f_A(\infty)=4,\qquad f_A(4)=\infty
\]
implicam \(s=4r\) e \(q=-4r\). A condição de determinante dá
\[
1=qs-pr=-16r^2-pr,
\qquad p=-16r-1/r.
\]
Como \(p,r\) são inteiros e \(r\ne0\), necessariamente \(r=\pm1\). A matriz é, a menos de sinal,
\[
A=\begin{pmatrix}-4&1\\-17&4\end{pmatrix}.
\]
Sua ação é
\[
f_A(t)=\frac{-17+4t}{-4+t},
\qquad f_A(15/4)=8\ne15/4.
\]
Logo, não preserva o slope racional.

Conclui-se que o estabilizador em \(\mathrm{PSL}(2,\mathbb Z)\) do suporte tipado \(\{\infty,4,15/4\}\), preservando os tipos racional/especial, é trivial.

## 4. Interpretação e limite lógico

Este resultado é uma restrição algébrica rigorosa para qualquer mudança de marcação que se apresente como automorfismo da multicurva final de \(T_b\), preservando seu conjunto tipado de componentes.

**Não** determina a rotação de \(\pi/2\) usada para construir \(T_b\) como soma de tangles. Essa rotação atua em um dos fatores antes da soma; não foi demonstrado que ela seja uma simetria do tangle final. Também não se pode aplicar diretamente o estabilizador do resultado final à transformação de um fator antes da operação de soma, pois o teorema de colagem envolve um pareamento de Floer, não a união dos conjuntos de curvas.

A ação do grupo de classes de mapeamento discutida em KWZ24 §5.4 é explicitamente não graduada. Portanto, nenhuma conclusão desta etapa depende da preservação das graduações absolutas listadas na Tabela 2.

## 5. Classificação

- **Demonstrado:** o estabilizador do suporte tipado publicado de \(T_b\) é trivial.
- **Demonstrado:** a única transformação que permutaria \(\infty\) e \(4\) em \(\mathrm{PSL}(2,\mathbb Z)\) não fixa \(15/4\).
- **Não determinado:** a classe de mapeamento da rotação do fator na construção de \(T_b\).
- **Não determinado:** a marcação de fronteira que relaciona a palavra Morse de \(T_{4_1}\) ao tangle rotacionado.
- **Sem alegação de novidade.**

## 6. Referências primárias

- A. Kotelskiy, L. Watson, C. Zibrowius, “Thin links and Conway spheres”, Compositio Mathematica 160 (2024), DOI: 10.1112/S0010437X24007152. Em particular, §§5.3–5.4 e Tabela 2.
