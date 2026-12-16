# Etapa 583-CS — estabilização da partição 1-WL rotulada por coeficientes

**Data:** 16/12/2026  
**Estado inicial:** script e workflow publicados; aguardando CI.

## Motivação

A Etapa 583-CR executou três rodadas de 1-WL rotulado e produziu 26 fingerprints distintos entre 40.709 componentes não triviais. Esta etapa verifica se a partição continua se refinando ou se atinge estabilidade.

## Correção metodológica da métrica

Os identificadores inteiros das cores são canonizados a cada rodada e podem ser renumerados. Portanto, comparar diretamente `new_color != old_color` não mede quantos vértices mudaram de classe. O novo verificador mede divisões reais da partição: conta quantas classes antigas se dividem e quantos vértices pertencem às classes antigas divididas. Como a assinatura inclui a cor anterior, a partição só refina; se o número de classes não aumenta, a partição estabilizou, independentemente da renumeração dos IDs.

## Método

O grafo bipartido é reconstruído da exportação auditada da 583-CC, com coeficientes não nulos em F5 como rótulos das arestas. A cor inicial distingue lado bipartido e grau. O refinamento aplica assinaturas com a cor anterior e o multiconjunto de pares (rótulo da aresta, cor do vizinho), até estabilização ou oito rodadas. O certificado registra, em cada rodada, número de classes, classes antigas divididas e vértices contidos nessas classes.

## Critério de conclusão

- Se estabilizar antes ou na oitava rodada, registrar a partição equitativa final alcançada por este 1-WL.
- Se não estabilizar, registrar explicitamente o limite de oito rodadas e não alegar estabilidade.
- Fingerprints iguais continuam sem constituir prova de isomorfismo; para isso será necessário um teste exato de isomorfismo com preservação dos lados bipartidos e dos rótulos das arestas.

## Limites

O resultado permanece restrito ao grafo de incidência rotulado da matriz exportada em F5. Não demonstra equivalência de matrizes, base canônica do núcleo, equivalência geométrica ou conjugação não linear.
