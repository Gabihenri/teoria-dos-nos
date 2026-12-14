# Comparação entre curvas racionais e especiais sob o twist estabilizador

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** pista explícita na literatura primária; identificação matricial do twist e efeito graduado sobre curvas especiais ainda exigem verificação.

## 1. Resultado bibliográfico novo

Em *Cosmetic operations and Khovanov multicurves*, Kotelskiy–Lidman–Moore–Watson–Zibrowius, Figura 5 e sua legenda, os autores afirmam:

> As curvas \(r_n(0)\) são invariantes sob o Dehn twist que intercambia os dois punctures inferiores.

A mesma figura exibe as curvas especiais \(s_{2n}(0)\), mas a legenda não afirma que elas sejam invariantes sob esse twist. A ausência da afirmação não prova que as curvas especiais não sejam invariantes; ela apenas impede estender automaticamente a propriedade das curvas racionais às especiais.

## 2. Relação com o problema atual

A Definição 2.4 constrói \(r_n(0)\) e \(s_{2n}(0)\) por seus levantamentos na cobertura \(\mathbb R^2\setminus\mathbb Z^2\). A Figura 5(d) mostra os levantamentos e distingue a fileira de punctures associada à curva especial, com \(2n\) punctures, da fileira associada à curva racional, com \(n\) punctures.

A curva racional tem comprimento \(n\), enquanto a especial tem comprimento \(2n\). A Figura 5 é, portanto, a referência geométrica mais direta para comparar os efeitos do twist nos dois tipos.

## 3. Cuidado com a identificação da matriz

Nossa convenção é
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D(x,y)=(x+2y,y).
\]
A ação preserva a inclinação zero. O Dehn twist mencionado na legenda da Figura 5 também é um twist estabilizador da configuração de inclinação zero. Contudo, antes de identificar os dois como o mesmo elemento — e antes de escolher entre \(D\) e \(D^{-1}\) — devemos conferir a orientação do twist e a identificação dos punctures na parametrização da figura. O fato de ambos estabilizarem a inclinação zero não basta para provar igualdade de classes de mapeamento.

## 4. Consequência para o método de prova

O caminho prioritário deixa de ser tentar deduzir a graduação especial apenas a partir da curva teste vertical. Devemos primeiro resolver a questão topológica no levantamento:
1. escrever a curva \(\widetilde{s}_{2n}(0)\) da Figura 5(d) como uma cadeia de segmentos/arcos em uma célula fundamental;
2. aplicar \(D\) e \(D^{-1}\) às coordenadas;
3. verificar se a imagem é regularmente homotópica à curva original no plano perfurado, respeitando punctures e o puncture especial marcado por quadrados;
4. se houver isotopia, calcular a decoração bigraduada induzida nos pontos de interseção com os dois arcos parametrizadores;
5. se não houver isotopia, extrair um invariante topológico da curva que distinga a imagem.

Essa sequência separa a pergunta em duas etapas: primeiro igualdade não graduada; depois igualdade graduada.

## 5. Limite da classificação

O Teorema 2.5 classifica componentes de \(\widetilde{\mathrm{Kh}}(T)\) por tipo, inclinação, comprimento e bigraduação, mas admite deslocamento de bigraduação. Logo, saber que \(D\) preserva tipo, inclinação e comprimento não resolve a pergunta sobre o deslocamento.

## 6. Correção de escopo sobre a curva teste

O cálculo da curva vertical e de sua imagem pelo twist fornece uma graduação relativa de Floer, mas não substitui a comparação direta entre \(\widetilde{s}_{2n}(0)\) e sua imagem. Não se deve interpretar a fórmula de Floer entre \(\eta_\infty\) e \(D\eta_\infty\) como cálculo do deslocamento absoluto da curva especial.

## 7. Fontes primárias

- Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Definição 2.4, Figura 5 e Teorema 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.
- Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seções 5–6. DOI: https://doi.org/10.1112/S0010437X24007152.
