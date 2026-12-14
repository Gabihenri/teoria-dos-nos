# Correção: linearidade de todas as componentes de Khovanov

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** correção de interpretação da fonte primária.

## 1. Afirmação explícita do Teorema 5.13

A Seção 6 de *Thin links and Conway spheres* começa afirmando que, para qualquer Conway tangle \(T\), **todas as componentes** de \(\widetilde{\operatorname{Kh}}(T)\) são lineares (Teorema 5.13). A afirmação refere-se ao sentido técnico de “linear” adotado pelos autores para as curvas no recobrimento planar; não significa que o desenho imerso seja literalmente uma reta euclidiana.

A fonte contrasta isso com \(\widetilde{\operatorname{BN}}(T)\), cujas componentes não precisam ser lineares.

## 2. Consequência para a curva especial

O exemplo \(P_{2,-3}\) tem uma componente racional de inclinação \(1/2\) e uma componente especial de inclinação \(0\) em \(\widetilde{\operatorname{Kh}}(P_{2,-3})\) (Exemplo 5.12). Como o Teorema 5.13 vale para todas as componentes de \(\widetilde{\operatorname{Kh}}(T)\), a componente especial \(\mathbf{s}_2(0)\) também é linear no sentido técnico do artigo.

Portanto, fica revogada a exclusão metodológica registrada anteriormente: não se pode dizer que o Lema 6.6 deixa de se aplicar à curva especial apenas por ela ser especial. A aplicação do lema deve ser feita com sua hipótese correta de curva linear e com a distinção entre inclinação zero e inclinação infinita.

## 3. O que o Lema 6.6 realmente permite

Para uma curva linear de inclinação \(s\):
- se \(s\ne0\), os pontos de interseção com linhas horizontais têm graduação constante \(\delta_-\);
- se \(s\ne\infty\), os pontos de interseção com linhas verticais têm graduação constante \(\delta_{|}\).

Assim, para inclinação \(s=0\), o lema controla a família vertical. Ele não afirma constância para todas as interseções da curva, nem fornece por si só a ação graduada do twist sobre a identificação dos arcos parametrizadores.

O artigo também descreve componentes especiais de inclinação zero por pares de geradores em graduações \(\delta_{|}-1/2\) e \(\delta_{|}+1/2\), distinção que deve ser mantida ao escolher quais interseções pertencem à família controlada pelo lema.

## 4. Consequência para o problema do twist

A curva \(\mathbf{s}_{2n}(0)\) está dentro da classe técnica de curvas lineares à qual a Seção 6 se dedica. Portanto, a rota correta é:
1. identificar exatamente os pontos de interseção da componente com os dois arcos pontilhados da parametrização da Figura 13(c);
2. separar os pontos pertencentes à família vertical usada para \(\delta_{|}\);
3. transportar os arcos e os pontos pela ação \(D(x,y)=(x+2y,y)\);
4. usar os domínios da Figura 16 e as fórmulas dos Lemas 6.1–6.2 para comparar os geradores correspondentes;
5. calcular separadamente a graduação quântica/bigraduação, pois a igualdade de \(\delta\) isolada não identifica necessariamente a bigraduação.

Não se conclui ainda que \(D\) estabiliza ou não estabiliza \(\mathbf{s}_{2n}(0)\). A correção remove uma falsa barreira de aplicabilidade, mas não substitui o cálculo da ação graduada.

## 5. Fonte

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 5.3, Exemplo 5.12; Seção 6, Teorema 5.13, Lema 6.6 e Figuras 13 e 16. DOI: https://doi.org/10.1112/S0010437X24007152.
