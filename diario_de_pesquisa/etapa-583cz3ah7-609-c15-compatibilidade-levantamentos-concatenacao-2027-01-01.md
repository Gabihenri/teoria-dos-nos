# AH.7.609-C15 — compatibilidade dos levantamentos e filtragem de falsas concatenações

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI específica.

## Objetivo

Distinguir pares de extremos que representam o mesmo ponto de \(T^4=\mathbb R^4/\mathbb Z^4\) e cujos germes levantados permitem concatenação local daqueles que coincidem apenas após a projeção, mas têm direções incompatíveis.

## Critério exato

Para representantes \(p,q\in\mathbb R^4\), a igualdade \([p]=[q]\) no toro equivale a

\[
q-p=k\in\mathbb Z^4.
\]

O vetor \(k\) é a transformação de deck que alinha os representantes. Em cada extremo de um segmento, registra-se o vetor tangente orientado para o interior do segmento. Para dois segmentos distintos que chegam à mesma classe toroidal, a concatenação local colinear exige que esses vetores sejam opostos:

\[
e=-d.
\]

A igualdade \(e=d\) indica germes no mesmo lado e é classificada como candidato de sobreposição, não como concatenação. Direções não colineares são rejeitadas como concatenação reta.

## Implementação

O verificador `verificadores/ah7609_c15_lift_compatible_concatenation.py` enumera os germes dos segmentos finitos definidos pelo verificador-base AH.7.583, agrupa-os por classe toroidal, calcula os deslocamentos inteiros exatos e classifica os pares. Também verifica que a involução afim preserva o multiconjunto das classes de pares e transforma os deslocamentos por \(k\mapsto Hk\).

## Limites e ressalvas

- A coincidência no toro implica, por definição, a existência de um deslocamento inteiro entre quaisquer representantes; portanto, “coincidência apenas módulo” não é uma classe separada depois que os representantes são fixados. A distinção relevante é a compatibilidade dos germes e dos intervalos após o alinhamento.
- O teste de direções opostas é condição local necessária para concatenação retilínea, não prova de maximalidade global.
- Sobreposição, incidências intermediárias, cruzamentos e completude da enumeração permanecem questões separadas.
- O resultado não estabelece uma decomposição CW completa nem resolve a torção de Whitehead.

## Classificação

**Verificado computacionalmente, condicionado à CI:** classificação exata dos pares de germes do conjunto finito enumerado e invariância afim da classificação.  
**Em aberto:** maximalidade global das arestas e completude do 1-esqueleto toroidal.

## Próximo passo

Auditar a extensão dos intervalos alinhados, a sobreposição global e as incidências intermediárias antes de qualquer afirmação de aresta maximal.
