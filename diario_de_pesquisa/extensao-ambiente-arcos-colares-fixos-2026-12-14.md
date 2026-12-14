# Extensão ambiente da isotopia de arcos com colares fixos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** corolário demonstrado sob as hipóteses da estimativa \(C^1\) já registrada.

## Resultado

A isotopia de embeddings obtida por interpolação linear na proposição de estabilidade pode ser estendida a uma isotopia ambiente de \(B^3\) que fixa toda a fronteira, desde que as duas curvas coincidam em colares dos extremos.

A prova não aplica diretamente o teorema a um arco que toca a fronteira. Em vez disso, corta-se o arco dentro dos colares comuns e considera-se o subarco central compacto, inteiramente contido em \(\operatorname{int}(B^3)\). A isotopia é estacionária perto da fronteira desse subarco. Aplica-se então o Teorema 1.3 do Capítulo 8, §1, de Hirsch, *Differential Topology* (1976): uma isotopia de subvariedade compacta cujo traço fica no interior estende-se a uma difeotopia ambiente de suporte compacto.

Como a velocidade da isotopia é nula em vizinhanças das extremidades do subarco central, a extensão do campo de velocidade pode ser escolhida nula nesses colares. O suporte fica afastado de \(\partial B^3\), e a isotopia ambiente fixa pontualmente a fronteira inteira.

## Hipóteses que não podem ser removidas sem nova prova

O argumento usa:
1. igualdade de \(a\) e \(b\) em colares dos dois extremos;
2. isotopia suave de embeddings já construída;
3. subarco central compacto contido no interior;
4. estacionariedade em vizinhanças das extremidades do subarco central.

Não se afirma que fixar apenas os dois pontos extremos, sem colares estacionários, seja suficiente para a mesma extensão relativa.

## Fonte primária

M. W. Hirsch, *Differential Topology*, Graduate Texts in Mathematics 33, Springer-Verlag, 1976, Chapter 8, §1, Theorem 1.3, p. 180. O teorema estende isotopias de subvariedades compactas que permanecem no interior a difeotopias ambientais de suporte compacto.

Cópia digital consultada: https://virtualmath1.stanford.edu/~ralph/math215b/Hirsch.pdf. O enunciado e a prova aparecem na extração do texto nas linhas 8838–8855.

## Consequência

A ressalva anterior sobre extensão ambiente está resolvida para a classe de perturbações com colares fixos. O resultado quantitativo de estabilidade de arcos pode, portanto, ser promovido de isotopia de arcos para isotopia ambiente relativa a toda a fronteira de \(B^3\), dentro dessas hipóteses.
