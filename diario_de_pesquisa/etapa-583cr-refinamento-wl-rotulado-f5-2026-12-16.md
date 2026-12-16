# Etapa 583-CR — refinamento 1-WL do grafo bipartido rotulado por coeficientes

**Data:** 16/12/2026  
**Estado inicial:** script e workflow publicados; aguardando CI.

## Objetivo

Refinar a classificação agregada da Etapa 583-CQ usando Weisfeiler–Leman unidimensional (1-WL) no grafo bipartido de incidência. Os vértices são tipados como linhas ou colunas; cada aresta recebe seu coeficiente não nulo em F5 como rótulo.

## Método

A cor inicial registra lado bipartido e grau. Em cada rodada, a nova assinatura de um vértice contém seu lado, sua cor anterior e o multiconjunto ordenado dos pares (rótulo da aresta, cor do vizinho). As cores são canonizadas por ordenação lexicográfica das assinaturas. Ao final, cada componente recebe um fingerprint formado pelo histograma de cores, separado entre vértices-linha e vértices-coluna.

## Interpretação e limites

Fingerprints iguais significam apenas que os componentes não foram distinguidos por estas rodadas de 1-WL rotulado. Isso não prova isomorfismo de grafos, equivalência de matrizes, simetria geométrica ou conjugação não linear. Fingerprints diferentes provam que os componentes não são isomorfos como grafos bipartidos com rótulos de aresta preservados.

A execução usa a matriz esparsa auditada da Etapa 583-CC e três rodadas por padrão. O certificado registrará as contagens de classes e os maiores grupos repetidos.
