# AH.7.715-C15 — carga geodésica das arestas

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53116008437

## Objetivo
Para cada aresta de cada árvore geradora, contar quantos pares de vértices têm seu caminho geodésico passando por essa aresta. Em uma árvore, a remoção de uma aresta divide os seis vértices em componentes de tamanhos a e b; a carga da aresta é ab.

## Resultado
Foram obtidas 75 observações aresta-árvore. A distribuição das cargas é:
- carga 5: 38 ocorrências;
- carga 8: 28 ocorrências;
- carga 9: 9 ocorrências.

Perfis por aresta do quociente (carga: frequência nas árvores em que a aresta aparece):
- C0–S0: 5:5, 8:5, 9:1;
- C0–S1: 5:5, 8:5, 9:1;
- C0–S2: 5:2, 8:4, 9:3;
- C1–S1: 5:8, 8:2, 9:1;
- C1–S2: 5:5, 8:5, 9:1;
- C2–S0: 5:8, 8:2, 9:1;
- C2–S2: 5:5, 8:5, 9:1.

A soma das cargas é 495, igual à soma dos índices de Wiener de AH.711 e à soma de todas as distâncias par-a-par em AH.709. A equivariância sob a involução foi verificada.

## Limites
A carga é um invariante de caminhos nas árvores geradoras do quociente finito. Não é, por si só, um invariante topológico do objeto original.
