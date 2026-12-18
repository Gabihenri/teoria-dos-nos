# Etapa 583-CZ.3-AH.7.377 — extensão a bouquets e grafos theta

**Data:** 18/12/2026  
**Branch:** `research/ah7-377-multivertex-collapse-cases`.

## Objetivo

Testar a construção de espinha e o certificado de colapso relativo de AH.7.376 em grafos ribbon com mais de um laço, múltiplas arestas entre vértices e posto de ciclo maior que um.

## Instâncias

1. Disco: árvore com posto de ciclo 0.
2. Anel: um laço, posto 1.
3. Bouquet com dois laços em um vértice: posto 2.
4. Grafo theta com dois vértices e três arestas paralelas: posto 2.

## Critérios

- A sequência de colapsos é reproduzida desde a triangulação.
- Nenhuma aresta ou vértice da espinha é removido.
- O complexo final coincide com a espinha selecionada.
- O posto (E-V+1) é preservado nas quatro instâncias.

## Limites

A extensão cobre duas famílias adicionais finitas. Não constitui classificação de todos os sistemas de rotação nem prova universal de colapsabilidade relativa. Os exemplos precisam passar na CI antes de serem considerados certificados.

**Estado:** HOMOLOGADA na CI GitHub Actions `50189579420`. Verificador principal aprovado; suíte: 9 testes passaram em 0,30 s. Bouquet com dois laços e grafo theta preservaram posto de ciclo 2, com sequência de colapsos reproduzida.
