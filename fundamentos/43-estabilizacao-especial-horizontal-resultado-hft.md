# Estabilização das curvas especiais horizontais: resultado publicado em HFT

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** resultado publicado em HFT; transferência para a bigraduação de Khovanov ainda não demonstrada.

## 1. Fonte primária localizada

Claudius Zibrowius, “On symmetries of peculiar modules, or \(\delta\)-graded link Floer homology is mutation invariant”, *Journal of the European Mathematical Society* 25 (2023), 2949–3006, DOI 10.4171/JEMS/1201.

Na Seção 7, Definição 7.7 introduz a graduação relativa entre curvas absolutamente \(\delta\)-graduadas de mesma inclinação. O Lema 7.8 afirma que, para duas curvas \(\gamma,\gamma'\) da mesma inclinação e uma meia-torção \(\tau\),
\[
\delta(\tau(\gamma),\tau(\gamma'))=\delta(\gamma,\gamma').
\]
Na demonstração, o autor afirma explicitamente que a torção não afeta curvas de inclinação \(1/0\) (horizontal, na convenção usada) exceto por um deslocamento global de graduação.

A conclusão é mais forte que a mera preservação da diferença entre duas curvas: para a inclinação horizontal, a curva subjacente permanece a mesma até isotopia, enquanto a graduação absoluta pode sofrer um shift comum.

## 2. As curvas especiais estão incluídas

Na Definição 1.3, o artigo constrói as curvas especiais
\[
s_n(p/q;i_1,i_2)
\]
a partir de uma pequena perturbação de uma reta de inclinação \(p/q\), com interseções periódicas com os intervalos marcados. Para inclinação \(0/1\), o Exemplo 1.4 e a Figura 4 exibem precisamente as duas escolhas de pares de punctures:
\[
(i_1,i_2)=(4,1),\qquad (i_1,i_2)=(2,3).
\]
Essas são as duas configurações especiais horizontais relevantes. O Lema 7.8 aplica-se a curvas de mesma inclinação sem excluir curvas especiais.

## 3. Relação com a matriz \(D\)

A transformação em nosso problema é
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Ela é a torção parabólica horizontal de duas unidades. A meia-torção \(\tau\) usada na Seção 3 é um gerador elementar da ação do grupo de classes de mapeamento; conforme a convenção de orientação, a transformação parabólica correspondente é \(\tau^2\) ou \(\tau^{-2}\).

Aplicando o Lema 7.8 sucessivamente, a ação de \(D\) preserva a curva horizontal subjacente no contexto HFT, permitindo no máximo um deslocamento global de \(\delta\)-graduação. O sinal e o valor desse shift não são fornecidos pelo Lema 7.8.

## 4. O que isso resolve e o que não resolve

**Resolvido no contexto HFT:**
- curvas especiais horizontais estão incluídas na classe de curvas de inclinação horizontal;
- a torção horizontal preserva sua classe geométrica;
- o efeito sobre a graduação \(\delta\) é, no máximo, um deslocamento global;
- o deslocamento relativo entre quaisquer duas curvas da mesma inclinação é preservado.

**Ainda não resolvido para o problema Khovanov:**
- identificação formal entre cada \(\mathbf s_{2n}(0)\) de *Cosmetic operations and Khovanov multicurves* e a curva especial \(s_n(0;i_1,i_2)\) do artigo de HFT, incluindo a convenção exata de comprimento e os punctures;
- valor do deslocamento absoluto de \(\delta\) em HFT;
- valor do deslocamento absoluto da bigraduação \((q,h)\) de Khovanov;
- prova de que a naturalidade da ação de \(D\) transfere o mesmo shift entre os dois modelos de multicurvas.

Não se deve identificar a graduação \(\delta\) de HFT com a bigraduação de Khovanov. O resultado de HFT resolve a parte geométrica por uma fonte independente, mas não calcula o shift Khovanov procurado.

## 5. Consequência para a investigação

A prioridade muda. Já não é necessário tentar provar a invariância geométrica das curvas especiais apenas por reconstrução da Figura 5(d). O problema central passa a ser calcular o shift graduado no modelo Khovanov, usando:
1. a identificação exata das duas famílias de curvas especiais;
2. a naturalidade da ação do mapping class group;
3. a comparação das graduações nos arcos parametrizadores;
4. uma normalização absoluta compatível com a orientação.

## 6. Referências primárias

- Zibrowius, C. “On symmetries of peculiar modules, or \(\delta\)-graded link Floer homology is mutation invariant”. *J. Eur. Math. Soc.* 25 (2023), 2949–3006. DOI: https://doi.org/10.4171/JEMS/1201. Ver especialmente Definição 1.3, Exemplo 1.4, Seção 3, Definição 7.7 e Lema 7.8.
- Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Definição 2.4 e Teorema 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.
