# Etapa 583-CZ.3-AH.7.394 — isomorfismo completo da apresentação de grafo de espaços

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Completar a ponte iniciada nas AH.7.392–393 entre a apresentação algébrica do grafo de quatro pares de calças e a apresentação celular do quociente CW de gênero 2 com duas componentes de fronteira.

## Construção

O verificador:
1. escolhe o ponto-base no espaço-vértice 0 e levanta caminhos ao longo da árvore geradora do grafo de espaços;
2. transporta os geradores de cada grupo de vértice por caminhos na árvore geradora local da superfície;
3. representa cada letra estável associada a uma aresta fora da árvore por um laço que percorre os caminhos até os dois lados da colagem;
4. traduz todos esses caminhos para a base livre celular tree-cotree;
5. substitui as imagens em todos os relatores da apresentação algébrica;
6. aplica as eliminações unitárias de Tietze da AH.383 e testa se as imagens dos geradores sobreviventes geram todo o grupo livre celular por dobramento de grafos de Stallings.

## Arquivos

- `scripts/verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py`
- `scripts/tests/test_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py`
- `.github/workflows/verify-stage583cz3ah7-394.yml`

## Critério de certificado

A apresentação algébrica precisa reduzir por eliminações unitárias explícitas a uma apresentação sem relatores e com cinco geradores. As imagens desses cinco geradores precisam gerar o grupo livre celular de posto 5; o verificador testa se o grafo de Stallings dobrado é a roseta de posto 5. Se ambos os critérios e a anulação de todos os relatores forem satisfeitos, a aplicação induz uma epimorfia (F_5\to F_5), portanto um isomorfismo, pois grupos livres finitamente gerados são Hopfianos.

## Limites

A certificação é para a fixture específica AH.386 e para a escolha determinística de árvores e pontos-base codificada. Não é um algoritmo geral de equivalência de apresentações. O mapa inverso explícito, em palavras dos geradores algébricos originais, ainda deverá ser extraído a partir do certificado de dobramento/Nielsen.

## Estado

A homologação depende da execução da CI.
