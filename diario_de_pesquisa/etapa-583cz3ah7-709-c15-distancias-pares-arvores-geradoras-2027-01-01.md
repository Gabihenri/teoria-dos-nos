# AH.7.709-C15 — distribuição de distâncias entre pares nas árvores geradoras

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53113081738

## Objetivo
Calcular as distâncias entre todos os pares não ordenados de vértices nas 15 árvores geradoras do quociente de AH.704 e verificar a compatibilidade com o automorfismo de AH.703.

## Resultado
Foram obtidas 225 observações (15 pares em cada uma das 15 árvores). O histograma agregado das distâncias é:
- distância 1: 75;
- distância 2: 68;
- distância 3: 52;
- distância 4: 22;
- distância 5: 8.

Os histogramas por árvore formam três classes:
- (1:5, 2:4, 3:3, 4:2, 5:1): 8 árvores;
- (1:5, 2:5, 3:4, 4:1): 6 árvores;
- (1:5, 2:6, 3:4): 1 árvore.

A distribuição de distâncias foi também registrada para cada par de vértices. Exemplos: C0–S2 tem distância 1 em 9 árvores e distância 3 em 6; C1–C2 tem distância 2 em 8 e distância 4 em 7; S0–S1 tem a mesma distribuição 8/7. A aplicação do automorfismo preserva as distâncias em cada árvore e permuta corretamente os pares.

## Verificação
O verificador enumera as 15 árvores, calcula caminhos mínimos por busca em largura, totaliza exatamente 225 observações e testa a equivariância sob a involução. CI 53113081738 aprovada.

## Limites
São estatísticas métricas de árvores geradoras do grafo quociente finito. Não determinam isotopia, equivalência topológica nem a classe de torção de Whitehead do objeto original.
