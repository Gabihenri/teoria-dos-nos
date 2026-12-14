# Auditoria geométrica da curva especial sob o Dehn twist — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** inspeção direta da Figura 5; cálculo de estabilizador ainda aberto.

## 1. Fonte e observação visual verificável

Foi inspecionada a página 2912 do artigo de Kotelskiy, Lidman, Moore, Watson e Zibrowius, *Cosmetic operations and Khovanov multicurves* (Mathematische Annalen 389 (2024), 2903–2930), Figura 5 e Definição 2.4.

A figura distingue:
- \(\widetilde{\mathbf s}_{2n}(0)\), levantamento da curva especial, com \(2n\) puncturas indicadas em cada um dos dois blocos;
- \(\widetilde{\mathbf r}_{n}(0)\), levantamento da curva racional, com \(n\) puncturas indicadas no bloco inferior.

A legenda afirma expressamente que as curvas racionais \(\mathbf r_n(0)\) são invariantes sob o Dehn twist que intercambia as duas puncturas inferiores. Não faz afirmação análoga sobre as curvas especiais. A ausência dessa afirmação não é prova de não-invariância.

## 2. Ação linear

Na convenção da Definição 2.4, o representante relevante é
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D(x,y)=(x+2y,y).
\]
A transformação preserva \(\mathbb Z^2\), pois \(D\) e \(D^{-1}\) têm entradas inteiras e determinante um. Em alturas inteiras \(y=m\), o deslocamento horizontal é \(2m\), mas em alturas não inteiras o deslocamento varia continuamente.

Isso explica por que preservar a rede de puncturas não basta para preservar uma curva imersa que passa entre fileiras.

## 3. Limite do que a figura permite concluir

A Figura 5(d) é um diagrama esquemático, não uma parametrização analítica nem uma lista de palavras de grupo para os segmentos da curva. A inspeção da imagem não determina, por si só:
- a classe de homotopia regular exata de \(D(\widetilde{\mathbf s}_{2n}(0))\);
- a identificação correta por transformações de deck e escolha de levantamento;
- a correspondência dos pontos de interseção com os arcos de parametrização;
- a preservação da bigraduação.

Assim, não há neste estágio prova de que \(D\) estabiliza ou não estabiliza \(\mathbf s_{2n}(0)\).

## 4. Consequência para a investigação

O cálculo deve ser feito em uma descrição combinatória/algébrica da curva imersa (por exemplo, palavra em geradores do grupo fundamental com dados de regular homotopy, ou parametrização por trechos), e não por inferência visual do desenho. Depois deve-se aplicar a ação de \(D\), reduzir por conjugação/deck transformations conforme a convenção do recobrimento e comparar a classe regular-homotópica e a bigraduação.

## 5. Referência

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Ver Figura 5 e Definição 2.4.
