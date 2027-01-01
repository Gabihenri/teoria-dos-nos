# AH.7.627-C15 — classificação de candidatos locais de continuação

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53074079215 (success), no escopo finito declarado.

## Questão

A classificação dos pares de germes por vértice pode ser refinada para identificar quando um germe possui zero, um ou mais candidatos de continuação em raio oposto?

## Método

A partir dos registros enriquecidos de AH.626, cada par de germes no mesmo vértice é classificado exatamente. Para cada germe, conta-se o número de parceiros em raio oposto:
- **isolado:** nenhum parceiro em raio oposto;
- **candidato único:** exatamente um parceiro;
- **ambíguo:** mais de um parceiro.

A reconstrução é comparada por vértice com os germes obtidos diretamente da enumeração original de AH.613. Identidade de incidência é o par (aresta, slot), preservando os dois extremos de laços no quociente.

## Interpretação e limites

Um parceiro único em raio oposto é apenas um **candidato combinatório** a continuação local. Não prova que os dois segmentos formem uma única aresta topológica, nem regularidade, suavidade ou unicidade geométrica fora da enumeração finita. Vários parceiros produzem ambiguidade; raios coincidentes e direções não colineares continuam sendo categorias separadas.

## Classificação

**Em verificação computacional:** equivalência das assinaturas de candidatos locais por vértice entre registros enriquecidos e construção direta.  
**Em aberto:** critérios topológicos suficientes para continuidade e completude do link local.
