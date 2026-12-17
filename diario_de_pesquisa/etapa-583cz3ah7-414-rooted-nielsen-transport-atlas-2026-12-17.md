# Etapa 583-CZ.3-AH.7.414 — atlas global de transporte Nielsen com raiz

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.411 e AH.7.413 homologadas.

## Pergunta

É possível escolher uma árvore geradora no grafo de trocas e construir, a partir de uma árvore canônica raiz, um transporte Nielsen explícito para cada uma das oito bases canônicas, de modo que todos os 18 mapas de aresta sejam compatíveis com esse atlas?

## Método

1. Recuperar os 18 mapas canônicos completos da AH.411.
2. Construir deterministicamente uma árvore geradora por BFS, com raiz no vértice 0.
3. Compor, ao longo do caminho único da árvore geradora, as sequências Nielsen orientadas, usando inversas exatas nas arestas percorridas ao contrário.
4. Verificar que cada caminho raiz-vértice chega exatamente à tupla canônica daquele vértice.
5. Para cada uma das 18 arestas dirigidas, comparar o transporte raiz-origem seguido do mapa da aresta com o transporte raiz-destino.

## Critério de aprovação

- 8 transportes raiz-vértice exatos;
- 7 arestas na árvore geradora;
- 18 verificações de compatibilidade de arestas;
- igualdade exata de palavras livres reduzidas em todos os destinos.

## Limites

O atlas é finito e depende das bases canônicas e dos certificados Nielsen já registrados. Não fornece uma apresentação de Aut(F5), nem classifica todas as bases livres de posto 5.

## Arquivos

- `scripts/verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py`
- `scripts/tests/test_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py`
- `.github/workflows/verify-stage583cz3ah7-414.yml`

Resultado e CI aguardando execução.
