# Estabilidade quantitativa de tangles finitos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** proposição demonstrada por redução às cotas individuais e separação entre componentes.

## Problema

A estabilidade individual dos arcos não impede, por si só, que componentes diferentes se interceptem durante uma deformação. Para um conjunto finito de arcos disjuntos, introduzimos a distância mínima inicial entre componentes:
\[
\Delta=\min_{i\ne j}\operatorname{dist}(a_i([0,L_i]),a_j([0,L_j]))>0.
\]

## Resultado

Se cada componente satisfaz as cotas individuais de estabilidade (deslocamento inferior a \(\sigma_i/4\), quando aplicável, e erro tangencial inferior a \(1/4\)), e o deslocamento posicional uniforme satisfaz
\[
\varepsilon=\sup_{i,s}\|b_i(s)-a_i(s)\|<\Delta/2,
\]
a interpolação linear mantém cada arco embutido e mantém componentes diferentes disjuntas, pois a distância entre elas permanece pelo menos \(\Delta-2\varepsilon>0\).

Como os colares dos extremos são fixos, a união dos subarcos centrais é uma subvariedade compacta desconexa inteiramente interior. A extensão de isotopia de Hirsch aplica-se a essa união finita e fornece isotopia ambiente com suporte afastado da fronteira. Assim, a classe do tangle é preservada relativamente à fronteira.

## Hipóteses e limites

O resultado exige arcos com extremos marcados distintos, colares disjuntos e fixos, e separação positiva inicial. Não cobre extremos compartilhados, componentes circulares, pontas móveis nem reconexões. A cota é suficiente, não necessária nem ótima. A distância \(\Delta\) é um parâmetro geométrico adicional, independente das cotas individuais.

## Próxima etapa

Estudar se a formulação se estende a tangles mistos (arcos e círculos), e em seguida investigar uma versão com extremidades móveis e condições de contorno relativas. Não inferir estabilidade de um tangle apenas a partir dos reaches individuais: é necessária também separação entre componentes.
