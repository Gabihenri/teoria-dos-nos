# Fixação geométrica de s₄(0) pelo twist D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** demonstrado para a curva imersa não graduada; a equivalência bigraduada permanece em aberto.

## 1. Dados publicados

Na Figura 5(a–c) de Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, a curva especial (s_4(0)) aparece no hemisfério superior da esfera quatro-punctuada, inteiramente acima do equador desenhado. A Figura 5(d) apresenta o lift que define a família especial; a Definition 2.4 identifica (s_{2n}(0)) como a curva que admite esse lift. A legenda da figura identifica um Dehn twist que intercambia os dois punctures inferiores. A legenda destaca a invariância de (r_n(0)), mas não afirma que (s_{2n}(0)) seja não invariante.

Na convenção matricial adotada no estudo, (D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}). Zibrowius, *On symmetries of peculiar modules*, Observation 3.2 e Figura 17, identifica (B=\begin{pmatrix}1&1\\0&1\end{pmatrix}) com a meia-torção dos dois punctures inferiores. Assim, (D_0=B^2) é o Dehn twist completo em torno da classe que separa o par inferior do par superior. A possível troca entre o sentido positivo e negativo não afeta o argumento de suporte abaixo.

## 2. Lema de suporte

Seja (Esubset S^2_{4,*}) a curva simples que separa os dois punctures inferiores dos dois superiores. O Dehn twist em torno de (E) admite um representante (d) cujo suporte está contido em qualquer anel aberto suficientemente estreito (A) em torno de (E).

Pela Figura 5(b), o representante desenhado de (s_4(0)) é compacto e está contido estritamente na componente superior de (S^2_{4,*}\setminus E). Portanto, existe um anel (A) em torno de (E) tal que
\[
A\cap s_4(0)=\varnothing.
\]
Escolha o representante do twist (d) com suporte em (A). Como (d) é a identidade fora de (A), temos
\[
d|_{s_4(0)}=\operatorname{id}_{s_4(0)}.
\]
Como (d) representa a classe de mapping class (D_0), segue que
\[
D_0(s_4(0))=s_4(0)
\]
como curva imersa, não graduada. A igualdade vale inclusive na categoria de regular homotopia, pois foi obtida por um representante que fixa a curva ponto a ponto.

**Observação importante.** O argumento não exige coordenadas do lift nem reconstrução de uma palavra em \(\pi_1\): para esta pergunta não graduada, a separação topológica e o suporte do twist bastam. A Figura 5(b) é a evidência geométrica direta da posição do representante (s_4(0)).

## 3. Correção de um erro anterior

Um registro anterior sugeriu que não seria possível escolher o suporte de um Dehn twist disjunto de uma curva paralela ao seu núcleo por ambas pertencerem à mesma classe de isotopia. Isso é falso: pode-se escolher o anel de suporte suficientemente estreito em torno de um representante do núcleo e uma curva paralela fora desse anel. A curva paralela é então fixa ponto a ponto pelo representante do twist.

Para (s_4(0)), a situação é ainda mais direta: o representante mostrado na Figura 5(b) está no lado superior do equador, e o anel de suporte pode ser escolhido entre a curva e o equador. A correção não deve ser confundida com a prova específica de (s_2(0)), cujo representante simples pode ser paralelo ao equador e exige a escolha explícita de um representante paralelo fora do anel.

## 4. O que permanece em aberto

A fixação geométrica não graduada de (s_4(0)) **não** resolve a pergunta graduada de Khovanov. Ainda precisamos:

1. transportar os dois arcos parametrizadores usados na construção da multicurva;
2. identificar a bijeção entre os pontos de interseção de (s_4(0)) com os arcos antes e depois do twist;
3. comparar os morfismos/diferenciais correspondentes ou os domínios de conexão;
4. calcular as diferenças de graduação e, com uma orientação/normalização fixada, o shift absoluto.

A fórmula geométrica de graduação
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
só pode ser aplicada depois da identificação efetiva do domínio \(\varphi\). Não afirmamos equivalência bigraduada de grau zero.

## 5. Referências primárias

1. A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, *Cosmetic operations and Khovanov multicurves*, Math. Ann. 389 (2024), 2903–2930, Definition 2.4 e Figure 5, especialmente painel (b) e legenda. DOI: https://doi.org/10.1007/s00208-023-02697-5. PDF: https://link.springer.com/content/pdf/10.1007/s00208-023-02697-5.pdf
2. C. B. Zibrowius, *On symmetries of peculiar modules or δ-graded link Floer homology is mutation invariant*, Observation 3.2 e Figure 17. https://arxiv.org/abs/1909.04267
3. A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, §5.3 e Figure 14. https://doi.org/10.1112/S0010437X24007152

## Conclusão

**Demonstrado:** o Dehn twist (D_0) que intercambia os dois punctures inferiores fixa (s_4(0)) ponto a ponto para um representante adequado; portanto fixa sua classe de regular homotopia não graduada.

**Em aberto:** a ação na parametrização por dois arcos e a equivalência bigraduada, incluindo o shift absoluto.
