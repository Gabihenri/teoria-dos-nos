# Etapa 583-CT — prolongamento do refinamento 1-WL rotulado por coeficientes

**Data:** 16/12/2026  
**Estado inicial:** protocolo publicado; execução CI pendente.

## Motivação e resultado anterior

A Etapa 583-CS executou oito rodadas de refinamento 1-WL no grafo bipartido de incidência rotulado pelos coeficientes em F5. O artefato foi auditado: as classes aumentaram de 19.959 para 270.845, e 188.559 vértices pertenciam a classes antigas divididas na oitava rodada. Logo, a execução foi bem-sucedida, mas a partição **não** estabilizou no limite de oito rodadas.

## Objetivo

Reexecutar o refinamento desde a coloração inicial, com limite ampliado para 32 rodadas, usando o mesmo grafo e os mesmos rótulos. A contagem de divisões usa pares (cor antiga, cor nova), evitando confundir renumeração canônica com mudança real da partição.

## Critérios

- Estabilidade somente se o número de classes deixar de crescer, pois cada assinatura inclui a cor anterior e, portanto, o refinamento não funde classes.
- Se não estabilizar em 32 rodadas, registrar a limitação sem alegar estabilidade e planejar uma implementação incremental/memória-eficiente.
- Comparar fingerprints por componente com as coortes 583-CQ e 583-CR; igualdade de fingerprints não é prova de isomorfismo.
- Reproduzir hashes da entrada e das equações exatamente.

## Limites matemáticos

O resultado caracteriza somente a partição 1-WL equitativa do grafo bipartido com rótulos em F5. Não prova isomorfismo entre componentes com fingerprints iguais, equivalência matricial, base canônica do núcleo, equivalência geométrica ou conjugação não linear.
