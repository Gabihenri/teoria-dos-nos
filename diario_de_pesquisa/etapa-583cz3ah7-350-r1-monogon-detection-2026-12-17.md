# Etapa 583-CZ.3-AH.7.350 — detecção combinatória de candidatos a monógono R1

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.348–349.

## Objetivo

Separar a identificação de um padrão local compatível com Reidemeister I da operação de reescrita canônica implementada em AH.7.349. A etapa detecta candidatos em mapas planos válidos, sem modificar o mapa.

## Critério implementado

Uma aresta é marcada como candidata a monógono quando:

1. seus dois darts pertencem ao mesmo vértice;
2. esse vértice é 4-valente e está declarado como cruzamento;
3. os dois darts são consecutivos na rotação cíclica local.

A validação integral do mapa ocorre antes da busca, incluindo partição das passagens opostas, decoração sobre/baixo, conectividade e condição de Euler.

## Verificações

- No patch canônico de AH.7.349, são encontrados os dois laços locais.
- Em um mapa planar conectado misto, com um cruzamento e um vértice 2-valente, é identificado somente o laço incidente ao cruzamento; as arestas que conectam os vértices não são classificadas como monógonos.
- Mapas inválidos são rejeitados antes da detecção.
- A saída é determinística e ordenada.

## Resultado e limite lógico

**Certificado computacional:** o critério identifica padrões de laço local em mapas válidos nos casos de teste especificados.

**Não demonstrado:** que todo candidato detectado possa ser removido sem condições adicionais de fronteira, que a redução global esteja implementada, ou que o critério seja completo para todos os diagramas. A detecção não é, por si só, um movimento de Reidemeister nem uma prova de isotopia.

R2 e R3 permanecem fora do escopo. A relação entre os conjuntos da trilha AH e diagramas de nós continua não estabelecida.

## Arquivos

- `scripts/verify_stage583cz3ah7_350_r1_monogon_detection.py`
- `scripts/tests/test_stage583cz3ah7_350_r1_monogon_detection.py`
- `.github/workflows/verify-stage583cz3ah7-350.yml`

**Estado:** aguardando CI.
