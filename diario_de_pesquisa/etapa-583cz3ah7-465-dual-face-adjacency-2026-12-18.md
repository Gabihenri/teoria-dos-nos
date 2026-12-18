# Etapa 583-CZ.3-AH.7.465 — adjacência dual de faces — 18/12/2026

**Branch:** `research/ah7-465-dual-face-adjacency`  
**Base:** AH.7.464, branch `research/ah7-464-boundary-face-incidence`.

## Modelo
Representamos cada face por um vértice do grafo dual. Cada aresta interna primal é representada por uma aresta dual entre as duas faces incidentes; o multiconjunto preserva arestas paralelas e laços. Cada intervalo da fronteira produz uma incidência dual entre a face externa distinguida e a face do lado interno, ancorada pelo rótulo do porto inicial.

## Critério
Dois patches são equivalentes neste modelo quando existe uma bijeção entre suas faces que preserva a face externa, a incidência por intervalo de fronteira, a ordem cíclica orientada dos portos, o emparelhamento terminal e o multiconjunto de arestas duais internas. Os rótulos arbitrários de faces e arestas são ignorados.

## Verificação
Fixtures sintéticas cobrem renomeação de faces, alteração de adjacência interna, arestas duais paralelas, alteração de multiplicidade e mudança de incidência na fronteira. O verificador procura bijeções de faces compatíveis com as assinaturas de fronteira e compara as adjacências como multiconjuntos.

## Resultado e limites
**Demonstrado para o modelo finito codificado:** o teste distingue patches com mesma fronteira e incidência superficial, mas estrutura dual interna diferente; preserva multiplicidades de arestas paralelas.

**Limites:** o grafo dual marcado não registra ordem cíclica das arestas em torno dos vértices primais nem todas as incidências celulares. Logo, não é classificação completa de mapas planares, nem prova de homeomorfismo relativo ou isotopia. Fixtures sintéticas, sem transcrição G2.

## Artefatos
- `docs/dual-face-adjacency-AH7-465.md`
- `data/dual_face_adjacency_fixtures_AH7_465.json`
- `scripts/verify_dual_face_adjacency_AH7_465.py`
- `scripts/tests/test_dual_face_adjacency_AH7_465.py`
- workflow CI dedicado.
