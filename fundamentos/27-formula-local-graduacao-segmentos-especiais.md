# Fórmula local de graduação para segmentos de curvas especiais

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** fórmula local publicada; aplicação global ao twist ainda pendente.

## 1. Resultado geral, sem hipótese de linearidade

Em *Thin links and Conway spheres*, Seção 6, os autores observam explicitamente que as provas dos Lemas 6.1–6.4 não assumem linearidade das curvas. Para um domínio de conexão \(\varphi\) de \(x\) a \(x'\),
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
Para a graduação de um ponto de interseção, com a notação da Definição 4.6,
\[
\delta(\bullet)=\delta(y)-\delta(x)-\frac12+2e(\varphi).
\]
Essas fórmulas são aplicáveis às curvas especiais quando os domínios e a estrutura parametrizadora são os da construção da fonte.

## 2. Segmentos básicos em uma face

Para o segmento básico \(\psi_i\) confinado a uma única face, com \(i+2\) cantos convexos, existe um único domínio de conexão \(\varphi_i\) que evita a punctura da face. A medida de Euler é
\[
e(\varphi_i)=\frac12-\frac{i}{4}.
\]
A componente diferencial associada tem rótulo \(a_i=S^i\) em faces \(S\), e \(a_i=D^{i/2}\) em faces \(D\), sendo relevantes apenas índices pares nas faces \(D\). Em ambos os casos,
\[
\delta(a_i)=-\frac{i}{2}.
\]
Como a graduação diminui uma unidade ao longo do diferencial,
\[
\begin{aligned}
\delta(x'_i)-\delta(x_i)
&=-1-\delta(a_i)\\
&=-1+\frac{i}{2}\\
&=-2e(\varphi_i).
\end{aligned}
\]

## 3. Cálculos locais de referência

| \(i\) | \(e(\varphi_i)\) | \(\delta(x'_i)-\delta(x_i)\) |
|---:|---:|---:|
| 1 | \(1/4\) | \(-1/2\) |
| 2 | \(0\) | \(0\) |
| 3 | \(-1/4\) | \(1/2\) |
| 4 | \(-1/2\) | \(1\) |

Nas faces \(D\), considerar somente \(i\) par.

Esses valores são incrementos locais entre os extremos do segmento básico; não são, isoladamente, o deslocamento total da componente sob o Dehn twist.

## 4. Aplicação ao problema de estabilizador

Para comparar \(\mathbf s_2(0)\) e \(D(\mathbf s_2(0))\), é necessário decompor os domínios que conectam os pontos de interseção correspondentes em segmentos básicos \(\psi_i\), somar suas medidas de Euler e calcular o deslocamento total:
\[
\Delta\delta=-2\sum_j e(\varphi_{i_j}).
\]
A soma só é válida depois de fixar a correspondência dos pontos, a orientação e os arcos parametrizadores transportados pela ação. Também é necessário verificar os possíveis domínios que atravessam mais de uma face.

Portanto, a fórmula local abre o cálculo, mas não determina ainda se o deslocamento global é zero.

## 5. Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), 1467–1524. Seção 6, Lemas 6.1–6.2 e prova dos Lemas 6.1–6.4; Figuras 14 e 16. DOI: https://doi.org/10.1112/S0010437X24007152.
