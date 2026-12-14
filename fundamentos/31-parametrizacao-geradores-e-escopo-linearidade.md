# Parametrização dos geradores e escopo correto da linearidade

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** correção de escopo e redução combinatória; cálculo do twist graduado pendente.

## 1. Parametrização do invariante de Khovanov

Na construção de \(\widetilde{\operatorname{Kh}}(T)\), a parametrização de \(S^2_{4,*}\) é dada pelos dois arcos pontilhados da Figura 13(c). Os autores assumem que as multicurvas intersectam esses arcos minimamente. Os pontos de interseção correspondem aos geradores dos complexos bigraduados; caminhos entre esses pontos correspondem aos diferenciais.

No recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), o puncture especial é representado por quadrados marcados, enquanto os outros punctures são pontos marcados. Os arcos parametrizadores terminam nos vértices dos quadrados.

## 2. Correção sobre Teorema 5.13 e linearidade

O Teorema 5.13 afirma que cada componente de \(\widetilde{\operatorname{Kh}}(T)\) é racional ou especial. Ele não é, por si só, um enunciado de definição de linearidade.

A Seção 5.3 acrescenta que o levantamento de cada componente pode ser isotopado para uma vizinhança arbitrariamente pequena de uma reta de inclinação racional que passa por punctures. A Seção 6.2 então restringe a análise às curvas lineares, no sentido técnico da Definição 4.14. A relação entre a descrição por vizinhanças de retas e a definição formal deve ser explicitada ao aplicar os Lemas 6.6–6.9 ao modelo apontado, levando em conta os quadrados puncturados.

Corrige-se, portanto, a formulação anterior: não atribuir diretamente ao Teorema 5.13 a afirmação “todas as componentes são lineares”. A linearidade decorre da descrição geométrica dos levantamentos e da definição técnica, não apenas da dicotomia racional/especial.

## 3. Dados para o cálculo

A correspondência com o complexo exige:
1. enumerar os pontos de interseção com os dois arcos pontilhados, em posição mínima;
2. identificar quais são os geradores e suas graduações \((h,q)\), ou \(\delta\) junto com a graduação complementar;
3. identificar os caminhos/diferenciais e seus rótulos algébricos;
4. aplicar a ação da classe de mapeamento à parametrização e às curvas;
5. comparar os complexos bigraduados, não apenas os suportes geométricos.

O Lema 6.6, para uma curva linear de inclinação zero, controla a graduação \(\delta_{|}\) dos pontos da família vertical. Não identifica sozinho todos os geradores nem determina a graduação quântica.

## 4. Consequência

O dado geométrico \(\mathbf s_{2n}(0)\) fixa tipo, inclinação e comprimento. O problema de estabilizador graduado exige comparar o complexo representado pelos pontos e caminhos antes e depois do twist. Uma igualdade de inclinação e tipo não basta.

A fonte apresenta ainda uma ação de ponto-base em espaços de morfismos para exemplos de inclinação positiva, na qual um morfismo identidade é enviado a um morfismo \(D\) que é nulo-homotópico. Esse mecanismo é uma pista de método, mas não pode ser transferido para \(\mathbf s_2(0)\) sem identificar o mesmo modelo de complexos, os arcos e a ação correspondentes.

## 5. Fontes

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 5.3, descrição da parametrização e Figura 13(c)–(e); Seção 6.1, Lemas 6.1–6.2; Seção 6.2, Definição/Lema 6.6. DOI: https://doi.org/10.1112/S0010437X24007152.
