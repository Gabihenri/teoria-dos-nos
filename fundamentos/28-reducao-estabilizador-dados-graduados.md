# Redução do estabilizador aos dados graduados

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** redução estrutural; deslocamento graduado sob o twist ainda não calculado.

## 1. Naturalidade e ressalva de graduação

O Teorema 5.2 de *Thin links and Conway spheres* afirma que \(\widetilde{\mathrm{Kh}}\) comuta com a ação do grupo de classes de mapeamento. Na discussão da Seção 5.3, os autores ressaltam expressamente que a descrição por transformações lineares no recobrimento é uma afirmação **não graduada**; a informação de graduação é sutil.

Portanto, a naturalidade geométrica não autoriza concluir, sem cálculo adicional, que a graduação absoluta é preservada por um shear.

## 2. Dados de classificação

Pela Definição 2.4 e Teorema 2.5 de *Cosmetic operations and Khovanov multicurves*, as componentes são classificadas, até deslocamento de bigraduação, por:
- tipo (racional ou especial);
- inclinação;
- comprimento;
- bigraduação.

A transformação
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
preserva a inclinação zero e, como homeomorfismo, preserva o tipo e o comprimento da componente. Assim, para uma componente especial \(\mathbf{s}_{2n}(0)\), os dados geométricos listados não distinguem a imagem \(D(\mathbf{s}_{2n}(0))\) da componente original. O dado restante relevante é a bigraduação absoluta e sua identificação sob a ação.

## 3. Redução lógica

Seja \(\Gamma\) uma componente especial de inclinação zero. Uma igualdade graduada
\[
D(\Gamma)=\Gamma
\]
exige, além da coincidência do tipo, inclinação e comprimento, que o deslocamento de bigraduação induzido pela ação seja nulo (ou que o multiconjunto de deslocamentos das componentes coincida, caso haja permutações entre componentes indistinguíveis).

Em particular, não basta provar que \(D\) preserva a inclinação zero nem que a curva é isotópica à sua imagem depois de esquecer a graduação.

## 4. O que está provado e o que falta

**Provado pelas fontes:**
1. a ação da classe de mapeamento é natural para o invariante;
2. a ação no recobrimento dá a transformação geométrica;
3. os tipos, inclinações, comprimentos e bigraduações são os dados classificatórios das componentes, até o deslocamento indicado no teorema;
4. a análise geométrica da Seção 5.3 é explicitamente não graduada.

**Ainda em aberto:**
1. calcular o deslocamento absoluto de bigraduação de \(D(\mathbf{s}_{2n}(0))\);
2. verificar se componentes iguais podem ser permutadas;
3. concluir ou refutar a igualdade graduada para \(\mathbf{s}_{2n}(0)\).

A fórmula local \(\Delta\delta=-2e(\varphi)\) dos Lemas 6.1–6.4 é ferramenta para o cálculo, mas precisa ser aplicada a domínios que realizem a identificação induzida por \(D\). A soma de incrementos locais sem essa identificação não é uma prova de estabilização.

## 5. Fontes

- Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 5.3, Teorema 5.2; Seção 6.3, Teorema 6.16. DOI: https://doi.org/10.1112/S0010437X24007152.
- Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Definição 2.4 e Teorema 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.
