# Resultado publicado sobre o twist dos dois punctures inferiores e distinção entre r_n e s_{2n} — 14/12/2026

**Autor do registro:** Leandro Sabino dos Santos  
**Estado:** fato publicado confirmado; identificação matricial do twist com \(D_0\) ainda precisa ser fixada na figura/convenção; nenhuma conclusão de invariância para \(s_{2n}(0)\).

## 1. Fonte adicional examinada

Kotelskiy, Lidman, Moore, Watson e Zibrowius, *Cosmetic operations and Khovanov multicurves*, Mathematische Annalen 389 (2023), 2903–2930, DOI 10.1007/s00208-023-02697-5. O texto integral está disponível no PMC.

A Seção 2 fornece:
- Remark 2.1: a esfera \(S^2_{4,*}\) é desenhada como o plano mais o ponto no infinito, menos os quatro punctures; dois arcos cinza pontilhados dão a parametrização;
- §2, linhas da construção: os pontos de interseção com os dois arcos parametrizadores são os geradores do complexo sobre \(\mathcal B\), e subcaminhos entre interseções consecutivas codificam os diferenciais;
- §2.4: o recobrimento plano \(\mathbb R^2\setminus\mathbb Z^2\) fatoriza pelo toro duplo ramificado \((T^2\setminus4\text{ pontos})\);
- Definition 2.4: \(r_n(0)\) e \(s_{2n}(0)\) são definidos pelos lifts desenhados na Figura 5(d);
- Figura 5, legenda: os \(r_n(0)\) são invariantes sob o Dehn twist que intercambia os dois punctures inferiores. A legenda ressalta que essa invariância não é visualmente aparente.

## 2. O que isso acrescenta ao problema

A fonte distingue explicitamente as famílias:
- \(r_n(0)\): tipo racional;
- \(s_{2n}(0)\): tipo especial.

O fato publicado da legenda da Figura 5 refere-se a \(r_n(0)\), não a \(s_{2n}(0)\). Portanto, não pode ser usado como prova de que \(s_{2n}(0)\) seja fixada pelo mesmo twist.

A definição de inclinação na Definition 2.4 usa a ação da matriz
\[
\begin{pmatrix}q&r\\p&s\end{pmatrix},\qquad qs-pr=1,
\]
que leva a reta de inclinação zero à inclinação \(p/q\). Assim, a matriz auxiliar
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
fixa a direção horizontal (inclinação zero) no modelo de vetores-coluna, pois \(D_0(1,0)=(1,0)\). Isso é compatível com um twist cujo eixo seja horizontal, mas, sem identificar no desenho qual curva separa os dois punctures inferiores e sem fixar a convenção de orientação, ainda não afirmamos que seja exatamente o mesmo representante de mapping class da legenda da Figura 5.

## 3. Conclusões válidas e limites

**Demonstrado a partir da fonte:** existe um Dehn twist que intercambia os dois punctures inferiores e sob o qual \(r_n(0)\) é invariante, conforme a legenda da Figura 5.

**Não demonstrado:** que esse twist seja precisamente \(D_0\) com a convenção atual; que \(s_{2n}(0)\) seja invariante; ou que uma invariância não graduada implique shift absoluto zero.

**Implicação para o nosso objetivo:** o caso \(s_{2n}(0)\) não está resolvido pela invariância publicada de \(r_n(0)\). A diferença entre os tipos racional e especial é estrutural e deve ser preservada no argumento.

## 4. Próximo cálculo necessário

1. Recuperar a Figura 5 em resolução que permita identificar o eixo do twist e os quatro punctures no plano de cobertura.
2. Confirmar se a ação da figura, na convenção de vetores-coluna, é \(D_0\), \(D_0^{-1}\) ou conjugada por uma mudança de coordenadas.
3. Aplicar a matriz confirmada ao lift \(\widetilde{s}_{2n}(0)\), comparando a curva transformada com a original por isotopia relativa aos punctures.
4. Separar a comparação não graduada da comparação bigraduada; calcular o shift somente por meio da identificação dos geradores e dos domínios/morfismos.

## Referências

1. Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C., *Cosmetic operations and Khovanov multicurves*, Mathematische Annalen 389 (2023), 2903–2930, DOI 10.1007/s00208-023-02697-5, §2, Definition 2.4 e Figura 5.
2. Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §§5.1, 5.3 e 6.1, Figuras 13–14.
3. Kotelskiy, A.; Watson, L.; Zibrowius, C., *Immersed curves in Khovanov homology*, arXiv:1910.14584 (2019), Theorems 1.5 e 1.13, Definition 1.4 e Example 1.6.
