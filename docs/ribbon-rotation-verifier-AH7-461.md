# AH.7.461 — verificação de sistemas de rotação ribbon

## Objetivo
Implementar uma verificação combinatória explícita de sistemas de rotação finitos, extraindo os ciclos de fronteira do espessamento ribbon e calculando o gênero de cada componente conexa. Esta etapa fornece uma ferramenta de auditoria para diagramas e tangles; não transcreve a figura G2.

## Convenções
Um sistema de rotação é dado por:
- vértices, cada um com uma lista cíclica de darts (meias-arestas);
- arestas, cada uma emparelhando exatamente dois darts distintos.

A permutação `sigma` envia cada dart ao seguinte na ordem cíclica do seu vértice. A involução `alpha` troca os dois darts de cada aresta. Fixamos a convenção de fronteira `phi = sigma o alpha`, isto é, `phi(d) = sigma(alpha(d))`. Os ciclos de `phi` são os ciclos de fronteira do espessamento ribbon orientado.

Para cada componente conexa, sejam V o número de vértices, E o número de arestas e b o número de ciclos de fronteira. Como o espessamento se retrai no grafo, `chi = V - E`. O gênero é

`g = (2 - b - chi)/2 = (2 - b - V + E)/2`.

O resultado deve ser inteiro e não negativo. A convenção `phi = sigma o alpha` é parte do formato e não deve ser trocada silenciosamente por `alpha o sigma`.

## Escopo e limitações
O verificador certifica a consistência do sistema de rotação fornecido e a topologia da superfície orientável associada ao espessamento ribbon. Ele não prova que um desenho raster corresponde ao sistema, que um embedding é o pretendido pelo artigo, nem isotopia ambiente de tangles. Para diagramas de cruzamentos, ainda será necessário transcrever over/under e a estrutura dos arcos separadamente.

## Fixtures sintéticas
Os testes usam somente exemplos combinatórios construídos para esta etapa: uma aresta isolada (disco), um theta planar e uma rosa de dois laços com gênero um. Não são derivados da figura G2 nem constituem evidência sobre ela.
