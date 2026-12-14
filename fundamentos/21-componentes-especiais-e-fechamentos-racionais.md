# Componentes especiais e distinção de fechamentos racionais

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** resultado publicado identificado e interpretado; não confundir com estabilizador do tangle.

## 1. Resultado publicado

Kotelskiy, Lidman, Moore, Watson e Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), Lema 5.4, provam:

Se \(\widetilde{\mathrm{Kh}}(T)\) contém somente curvas de inclinação \(0\), e pelo menos uma dessas componentes é especial, então os nós
\[
K_n=T\left(\frac{1}{2n}\right)
\]
são dois a dois não isotópicos para \(n\ne m\).

A demonstração usa o teorema de emparelhamento para calcular os grupos de Khovanov dos fechamentos. A parte associada às componentes racionais tem comportamento controlado; a contribuição das componentes especiais produz deslocamentos de graduação quântica que distinguem os valores do parâmetro. Ver §5, Lema 5.4 e Figura 12.

Fonte: https://doi.org/10.1007/s00208-023-02697-5.

## 2. Consequência para a investigação

O resultado mostra que a classe de multicurvas com uma única inclinação e ao menos uma componente especial não é uma classe degenerada do ponto de vista das operações de fechamento: embora as inclinações coincidam, a informação de tipo especial e a graduação retêm dados detectáveis pelos fechamentos racionais.

Isso reforça a importância de não reduzir a multicurva à lista de inclinações. Tipo, comprimento e bigraduação são essenciais.

## 3. Limite lógico

O Lema 5.4 não afirma diretamente que:
\[
\tau\widetilde{\mathrm{Kh}}(T)=\widetilde{\mathrm{Kh}}(T)
\quad\text{ou}\quad
\tau T\not\sim T,
\]
para o Dehn twist \(\tau\) da Figura 5.

Ele compara os fechamentos \(T(1/(2n))\), isto é, operações de preenchimento do tangle por tangles racionais. Não se deve identificar automaticamente essa família com a órbita do tangle sob a ação do grupo de mapeamento da fronteira.

Para transformar o resultado em uma prova sobre estabilizadores, seria necessário estabelecer uma relação precisa entre:
1. a ação do twist na parametrização da fronteira;
2. os tangles resultantes como objetos relativos;
3. os fechamentos racionais usados no Lema 5.4.

Sem essa identificação, a conclusão segura é somente a distinção dos fechamentos.

## 4. Nova estratégia

Procurar um tangle \(T\) cuja multicurva tenha inclinação única e componente especial, e estudar a sequência de fechamentos como teste de não equivalência. Se uma equivalência relativa entre \(T\) e um tangle torcido induzir uma equivalência dos fechamentos correspondentes com parâmetros distintos, o Lema 5.4 pode produzir a contradição desejada.

O passo decisivo é verificar exatamente como a equivalência relativa atua nos quatro pontos marcados e em suas identificações. Uma isotopia que permita permutar extremidades ou alterar a parametrização não pode ser tratada como uma isotopia relativa ponto a ponto.

## 5. Conclusão

**Teorema publicado aplicável:** fechamentos \(K_n\) são distintos quando a multicurva tem inclinação zero e ao menos uma componente especial.

**Ainda não provado:** existência de tangle cuja multicurva completa seja estabilizada por um Dehn twist, mas cujo próprio tangle não seja estabilizado.

O resultado do Lema 5.4 passa a ser uma ferramenta concreta para testar candidatos, mas não será apresentado como solução direta da questão dos estabilizadores.
