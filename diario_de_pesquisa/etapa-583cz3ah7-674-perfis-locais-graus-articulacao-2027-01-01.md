# AH.7.674-C15 — perfis locais de graus e vizinhança da articulação

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7674_c15_block_local_degree_profiles.py`  
**CI:** `53092412569` — sucesso.

## Objetivo

Refinar AH.673 examinando os graus dos nós dentro dos blocos biconexos e a vizinhança do único ponto de articulação da componente padrão.

## Resultados

### Componente principal transportada

- 144 nós: 18 hiperplanos e 126 vértices.
- 581 arestas.
- Um único bloco biconexo.
- Graus dos nós-hiperplano: histograma `{9:1, 14:1, 18:1, 27:6, 36:1, 42:6, 45:2}`.
- Graus dos nós-vértice: `{4:56, 5:63, 6:7}`.
- Nenhum ponto de articulação ou ponte.

### Componente principal padrão

- Bloco biconexo principal: 182 nós, 27 hiperplanos, 155 vértices e 767 arestas.
- Bloco-ponte: 2 nós, um hiperplano e um vértice, ligados por uma única aresta.
- O ponto de articulação é um nó do tipo vértice, de grau 7.
- Seus sete vizinhos são nós-hiperplano, com graus no grafo principal `{1, 5, 13, 35, 50, 51, 76}`.
- O extremo hiperplano da ponte tem grau 1.
- No bloco biconexo principal, os graus dos nós-vértice são `{4:70, 5:47, 6:23, 7:8, 8:5, 9:2}`.

## Interpretação

A articulação padrão é um vértice de incidência que conecta sete hiperplanos. Um desses hiperplanos tem grau 1 e forma, com o vértice, o bloco-ponte. Os outros seis vizinhos pertencem ao bloco biconexo principal. Assim, a decomposição de AH.673 possui uma descrição local explícita: uma única ligação terminal anexada ao vértice de articulação, enquanto o restante permanece em um bloco biconexo.

A família transportada não apresenta estrutura análoga: toda a componente principal está em um único bloco biconexo.

## Limites

Os graus e blocos são os do grafo bipartido finito de incidência, restrito aos hiperplanos deduplicados e vértices de posto quatro do modelo. Não se deve interpretar a ponte como uma ponte topológica no complemento do arranjo, nem extrapolar os perfis para incidências com pontos não incluídos na lista.

**Conclusão:** AH.674-C15 homologada computacionalmente. A articulação da família padrão tem vizinhança inteiramente hiperplanar e conecta um hiperplano terminal de grau 1 ao bloco principal; a componente transportada permanece biconexa.
