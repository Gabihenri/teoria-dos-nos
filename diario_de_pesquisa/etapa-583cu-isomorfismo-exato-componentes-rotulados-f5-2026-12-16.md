# Etapa 583-CU — isomorfismo exato dos componentes bipartidos rotulados

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; CI `49720789983` em execução. A auditoria dos artefatos e das testemunhas ainda está pendente.

## Motivação

A Etapa 583-CT estabilizou a partição 1-WL rotulada por coeficientes na rodada 16, produzindo 22 coortes repetidas que abrangem 40.705 componentes não triviais. Fingerprints iguais não garantem isomorfismo. Esta etapa compara os componentes por um algoritmo exato de isomorfismo de grafos.

## Método

1. Reconstruir o grafo bipartido a partir do sistema esparso auditado em F5.
2. Recalcular a partição 1-WL até estabilização, preservando os rótulos de aresta.
3. Dentro de cada coorte repetida, construir cada componente e comparar com representantes usando VF2/GraphMatcher, exigindo preservação do lado bipartido, cor WL estável e rótulo de aresta em F5.
4. Para cada correspondência positiva, exportar uma bijeção explícita de IDs globais dos vértices e seu SHA-256.
5. Registrar componentes introduzidos como novos representantes. A ausência de correspondência em relação aos representantes anteriores é um resultado do algoritmo exato executado, mas não é fornecida como certificado formal compacto de não-isomorfismo.

## Critério de auditoria

O verificador independente deve conferir cada bijeção testemunha: bijetividade, lado bipartido, cor WL, adjacência e rótulos de aresta. O relatório também registra as comparações e a decomposição em classes exatas encontradas.

## Limites

O resultado trata apenas de isomorfismo do grafo bipartido de incidência com coeficientes em F5. Não implica equivalência de matrizes sob mudanças gerais de base, conjugação não linear, nem equivalência geométrica. Uma partição 1-WL estável e um teste VF2 não substituem prova de levantamento ao sistema não linear original.
