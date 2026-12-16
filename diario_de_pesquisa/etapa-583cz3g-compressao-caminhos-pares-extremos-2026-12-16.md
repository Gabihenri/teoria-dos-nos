# Etapa 583-CZ.3-G — compressão de caminhos por pares de extremos

**Data:** 16/12/2026  
**Estado:** homologada por CI e implementação independente.

## Objetivo

Medir quantos pares distintos de extremos são necessários para representar os 188.735.227 caminhos simples de comprimento três, sem armazenar os caminhos nem seus vértices internos.

## Método

Para cada extremo inicial (c_0) no lado das colunas, percorrem-se os caminhos (c_0-r_m-c_m-r_0). Um vetor de contadores indexado pelos extremos (r_0), acompanhado de uma lista dos índices tocados, agrega os caminhos com o mesmo par ordenado de extremos ((c_0,r_0)). Após processar cada (c_0), os contadores dos índices tocados são reiniciados. A memória auxiliar é linear no número de vértices, além da lista de adjacência.

A implementação está em `scripts/borromean_stage583cz3g_endpoint_pair_compression.cpp`.

## Resultados

- Vértices do lado das equações: 1.629.156.
- Vértices do lado das incógnitas: 791.676.
- Arestas: 2.984.225.
- Caminhos simples de comprimento três: 188.735.227.
- Pares distintos de extremos ((coluna,linha)): **41.436.748**.
- Razão média de compressão: 4,55478 caminhos por par de extremos.
- Pares de extremos com multiplicidade um: 24.747.670 (aproximadamente 59,74%).
- Multiplicidade máxima observada: 355.
- Histograma completo: 263 classes de multiplicidade.

O histograma integral está preservado no artefato CI, e seus totais são resumidos no certificado.

## Validação independente

A CI `49734131228`, job `153206998959`, concluiu com sucesso. O artefato `borromean-stage583cz3g-endpoint-pair-compression` (ID `16969705568`) foi baixado e auditado.

- SHA-256 do ZIP: `c229decdf0ab27820a342fc9398ddddbd72c842a2c83b3821ff4e0c24cac433b`.
- SHA-256 do JSON: `760750342bc3f88d9e7a207fb9f5b4365d22d74249c4daa74047eeda135f2ab3`.

Uma segunda implementação C++ independente gerou, para cada coluna, a lista dos extremos de linha, ordenou-a e contou as multiplicidades por codificação de comprimentos de sequência. Diferentemente da implementação CI, não usou vetor de contadores e lista de posições tocadas. A execução local terminou em 6,05 s, com pico de 124.416 KiB. Houve concordância exata no total de caminhos, número de pares distintos, multiplicidade máxima e todas as 263 classes do histograma.

## Consequência algorítmica

A compressão reduz 188,7 milhões de caminhos a 41,4 milhões de pares de extremos, fator médio de 4,55. Isso é uma redução real, mas ainda deixa uma estrutura grande. Além disso, o par de extremos não determina sozinho se dois caminhos são internamente disjuntos; a contagem de ciclos exige frequências de vértices internos ou uma correção equivalente.

A próxima investigação deve contar quantos pares distintos de pares de extremos satisfazem as duas arestas cruzadas e têm caminhos de comprimento três em ambos os pares. Essa medida revelará se a compressão por extremos reduz substancialmente os 37,9 bilhões de candidatos ponderados observados em CZ.3-D. Depois, será preciso aplicar a inclusão-exclusão interna da etapa CZ.3-F sem materializar os caminhos.

## Limites

A etapa não conta ciclos de comprimento oito. O histograma e o total de pares descrevem apenas a estrutura não rotulada do grafo de incidência; não são invariantes de nó ou enlace e não preservam os coeficientes F5.
