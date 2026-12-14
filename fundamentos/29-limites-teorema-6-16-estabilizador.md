# Limites do Teorema 6.16 para o problema do estabilizador

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** correção de escopo do método; estabilizador de componentes especiais permanece em aberto.

## 1. Enunciado efetivo do Teorema 6.16

Em *Thin links and Conway spheres*, o Teorema 6.16 constrói uma aplicação
\[
\Phi:\mathfrak C_{\mathrm{Kh}}\longrightarrow
\mathcal P_{\mathrm{finite}}(\mathfrak C)
\]
e uma função de graduação entre linhas. Para cada multicurva \(\Gamma\), o conjunto de linhas \(\Phi(\Gamma)\) preserva:
1. o conjunto de inclinações de suporte;
2. o conjunto \(\Theta_G\);
3. não trivialidade;
4. excepcionalidade;
5. a condição \(s\)-racional;
6. a equivalência de \(G\)-thinness dos pares.

A prova associa a uma curva absolutamente \(\delta\)-graduada de inclinação \(s\) uma linha cuja decoração é \(\delta_-\) se \(s\ne0\), e \(\delta_{|}-1/2\) se \(s=0\), com terceira coordenada distinguindo tipo racional/especial.

## 2. O que o teorema não afirma

O enunciado não diz que \(\Phi\) é injetiva, nem que a igualdade de line sets implica isotopia graduada das multicurvas originais. Tampouco fornece uma fórmula para a ação de uma classe de mapeamento sobre a decoração de graduação das linhas.

Assim, a igualdade
\[
\Phi(D(\Gamma))=\Phi(\Gamma)
\]
— mesmo se demonstrada — não seria, sem um resultado adicional de fidelidade, suficiente para concluir
\[
D(\Gamma)=\Gamma
\]
como curvas graduadas.

Também não se pode interpretar a decoração \(g\) de uma linha como uma graduação absoluta invariante sob todo elemento do grupo de classes de mapeamento. O Teorema 6.16 define a decoração a partir de \(\delta_-\) ou \(\delta_{|}\), mas não estabelece a lei de transformação dessa decoração sob \(D\).

## 3. Redução correta do problema

Para provar a estabilização de \(\mathbf s_{2n}(0)\), é necessário obter uma das seguintes informações adicionais:

- uma descrição explícita da ação graduada de \(D\) no modelo de curvas, incluindo deslocamentos de \(\delta\) e de graduação quântica;
- um cálculo direto dos domínios de conexão entre os geradores correspondentes de \(\mathbf s_{2n}(0)\) e \(D(\mathbf s_{2n}(0))\), com parametrizações compatíveis;
- um invariante graduado mais forte, demonstradamente completo para a classe de curvas em questão.

Para refutar a estabilização, basta encontrar uma obstrução graduada bem definida: por exemplo, um multiconjunto de graduações de interseção que não seja preservado pela correspondência induzida.

## 4. Consequência metodológica

A representação por line sets continua útil para estudar inclinações, espaços de preenchimento e condições de thinness. Ela não resolve, por si só, a igualdade de componentes graduadas. A pesquisa deve separar:
- **dados de suporte e thinness**, controlados por \(\Phi\);
- **tipo e comprimento**, dados geométricos das componentes;
- **graduação absoluta e identificação de geradores**, necessários para o estabilizador.

Nenhuma conclusão sobre o estabilizador de \(\mathbf s_{2n}(0)\) decorre apenas do Teorema 6.16.

## 5. Fonte

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Teorema 6.16, especialmente a construção de \(\Phi\) e a lista de propriedades (i)–(vi), pp. 1508–1509. DOI: https://doi.org/10.1112/S0010437X24007152.
