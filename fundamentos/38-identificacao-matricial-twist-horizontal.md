# Identificação matricial do twist horizontal na parametrização das multicurvas

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** identificação do subgrupo estabilizador confirmada; sinal do gerador depende da convenção de orientação.

## 1. Parametrização publicada

Na Definição 2.4 de *Cosmetic operations and Khovanov multicurves*, as curvas de inclinação \(p/q\) são definidas pela ação da matriz
\[
M=\begin{pmatrix}q&r\\p&s\end{pmatrix},\qquad qs-pr=1.
\]
A ação envia retas de inclinação zero a retas de inclinação \(p/q\). Portanto, o estabilizador de inclinação zero contém as matrizes
\[
M_k=\begin{pmatrix}1&k\\0&1\end{pmatrix}.
\]

Nossa transformação
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
é precisamente \(M_2\), e \(D^{-1}=M_{-2}\). Logo, ela pertence ao subgrupo parabólico que fixa a inclinação zero na parametrização publicada.

## 2. Relação com a legenda da Figura 5

A legenda da Figura 5 afirma que \(\mathbf r_n(0)\) é invariante sob o Dehn twist que intercambia os dois punctures inferiores. A transformação \(D\) fixa a reta horizontal \(y=0\) e desloca horizontalmente a linha \(y=m\) por \(2m\); essa é a ação linear de uma torção horizontal na cobertura plana.

Assim, a identificação geométrica do tipo de twist é compatível com \(D\). Entretanto, a legenda isolada não especifica a convenção de mão/orientação do twist. Sem fixar essa convenção no desenho ou no texto, não devemos afirmar se o gerador nomeado pelos autores é \(D\) ou \(D^{-1}\). Para a pergunta de invariância, essa distinção não altera o subgrupo cíclico gerado.

## 3. O que foi e o que não foi estabelecido

**Estabelecido:**
- \(D\) preserva a inclinação zero;
- \(D\) é a matriz \(M_2\) na convenção da Definição 2.4;
- o twist da Figura 5 é uma torção sobre os dois punctures inferiores, compatível com a ação parabólica horizontal;
- os autores afirmam explicitamente a invariância de \(\mathbf r_n(0)\).

**Não estabelecido:**
- a invariância de \(\mathbf s_{2n}(0)\) sob \(D\);
- a não invariância de \(\mathbf s_{2n}(0)\);
- qualquer deslocamento absoluto de bigraduação da curva especial.

A ausência de uma afirmação na legenda não constitui um resultado negativo.

## 4. Próximo teste geométrico

A Figura 5d descreve \(\widetilde{\mathbf s}_{2n}(0)\) apenas esquematicamente. Para provar invariância ou não invariância, é necessário extrair uma representação combinatória exata do lift (vértices, segmentos, punctures evitados e periodicidade), e comparar essa representação com sua imagem por \(D\) por isotopia regular no plano perfurado. Não se pode reconstruir coordenadas exatas apenas da ilustração esquemática.

## 5. Fonte primária

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Definição 2.4, Figura 5 e Teorema 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.
