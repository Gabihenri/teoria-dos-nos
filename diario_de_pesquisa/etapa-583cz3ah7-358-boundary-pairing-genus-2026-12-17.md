# Etapa 583-CZ.3-AH.7.358 — gênero induzido por emparelhamentos de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Pergunta
Dadas duas patches com ordens cíclicas fixas, todo emparelhamento bijetivo de seus darts de fronteira preserva planaridade?

## Modelo finito
Cada patch é um único vértice 4-valente com quatro darts livres em ordem cíclica. Os dois patches são disjuntos. Uma bijeção entre os quatro darts esquerdos e os quatro direitos cria quatro arestas. A rotação em cada vértice permanece fixa.

Para o mapa fechado, definimos α como a involução que emparelha darts de cada aresta, σ como a permutação das rotações e φ=σα. Os ciclos de φ são os ciclos de fronteira do espessamento ribbon. Com C componentes do grafo, o gênero orientável total é:
[
g=\frac{2C-(V-E+F_{\partial})}{2}.
]

## Resultado computacional exaustivo
As 4! = 24 bijeções foram enumeradas:
- gênero 0: 4 emparelhamentos;
- gênero 1: 20 emparelhamentos.

Nos casos planares, (V=2), (E=4), (C=1), (F_{\partial}=4), logo (V-E+F_{\partial}=2).
Nos casos de gênero 1, (V=2), (E=4), (C=1), (F_{\partial}=2), logo (V-E+F_{\partial}=0=2-2g).

Portanto, neste modelo específico, **não é verdade que todo emparelhamento de fronteira preserve planaridade**. A ordem cíclica relativa dos terminais importa.

## Limites e interpretação
É uma classificação exaustiva de 24 bijeções para duas patches 4-valentes com rotações fixadas. O cálculo demonstra a ocorrência de gêneros 0 e 1 neste modelo. Não estabelece ainda um critério universal necessário e suficiente para patches arbitrárias, nem traduz automaticamente o gênero positivo em um diagrama planar de nós: gênero é propriedade da superfície ribbon associada ao sistema de rotações.

## Arquivos
- `scripts/verify_stage583cz3ah7_358_boundary_pairing_genus.py`
- `scripts/tests/test_stage583cz3ah7_358_boundary_pairing_genus.py`
- `.github/workflows/verify-stage583cz3ah7-358.yml`

**Estado:** CI pendente.
