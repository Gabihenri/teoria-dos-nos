# Etapa 583-CZ.3-AH.7.357 — colagem de mapas combinatórios por darts de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Implementar uma operação efetiva de colagem entre dois mapas combinatórios finitos, mantendo as rotações locais e emparelhando todos os darts de fronteira.

## Definição operacional
Cada patch contém:
- vértices com rotações cíclicas σ;
- pares de darts já unidos por arestas internas;
- darts de fronteira, definidos exatamente como os darts ainda não emparelhados;
- pares opostos τ e escolha sobre/baixo em cada vértice 4-valente.

A colagem recebe uma bijeção entre os darts de fronteira do patch esquerdo e os do direito. Cada par passa a ser uma aresta da involução α. As rotações dos vértices são preservadas; as estruturas de ambos os patches são unidas e o mapa fechado resultante é validado.

## Certificados
O verificador:
1. rejeita rótulos repetidos e fronteiras declaradas incorretamente;
2. exige que a colagem emparelhe todos os darts de ambos os lados exatamente uma vez;
3. reconstrói α, σ e τ;
4. calcula ciclos de fronteira por φ=σα;
5. calcula componentes do grafo de projeção e dos fios;
6. verifica (V-E+F_{\partial}=2C), a condição planar para a contagem de ciclos de fronteira adotada.

No fixture mínimo, dois patches de um vértice 2-valente são unidos por dois pares de fronteira. O mapa final tem dois vértices, duas arestas, uma componente de projeção, uma componente de fio e característica de Euler igual a 2.

## Limites
Esta é uma cirurgia de colagem real para mapas com fronteira modelada por darts livres e rotação de vértices preservada. Não identifica automaticamente submapas em diagramas existentes, não implementa corte ao longo de curvas de fronteira arbitrárias e não reconhece movimentos R1/R2/R3 gerais. A condição planar é verificada após a colagem, não garantida para qualquer emparelhamento.

## Arquivos
- `scripts/verify_stage583cz3ah7_357_combinatorial_map_gluing.py`
- `scripts/tests/test_stage583cz3ah7_357_combinatorial_map_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-357.yml`

**Estado:** CI pendente.
