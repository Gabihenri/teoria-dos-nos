# AH.7.590-C15 — alinhamento por translações inteiras

**Data:** 01/01/2027

## Construção

Para cada extremo de cada segmento enumerado no cubo, registra-se o ponto levantado em \(\mathbb Q^4\), a classe módulo \(\mathbb Z^4\) e o vetor tangente exterior primitivo. Em uma classe toroidal comum, procuram-se pares de germes com direções exatamente opostas.

Para cada par, calcula-se a diferença entre os pontos levantados. Como pertencem à mesma classe módulo \(\mathbb Z^4\), essa diferença deve ser um vetor de \(\mathbb Z^4\); o verificador confirma a integralidade coordenada a coordenada. Também testa a invariância do conjunto de germes levantados pela transformação afim.

## Interpretação

A condição obtida mostra que os dois germes podem ser transladados por um vetor inteiro para compartilhar o mesmo ponto-base levantado e formar localmente uma linha com direções opostas. Isso fornece um dado preciso para a possível concatenação no quociente toroidal.

## Limites

O teste não verifica se os interiores dos segmentos cobrem intervalos adjacentes de uma mesma reta sem lacunas, não elimina sobreposições globais e não decide se a junção é vértice genuíno ou corte artificial. Portanto, os pares são candidatos locais, não arestas maximais homologadas.

## Próximo passo

AH.591: comparar os intervalos racionais dos segmentos após alinhamento por translação, identificando adjacência, sobreposição e lacunas na reta levantada.
