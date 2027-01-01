# AH.7.878 — extração exata do grafo planar dos traços completos

**Data:** 01/01/2027  
**Estado:** homologada no escopo da extração combinatória; CI `53202953739` (success).

A AH.877 encontrou domínios convexos que cobrem todos os caminhos. A AH.878 passa a codificar os próprios traços como grafos planares finitos: cada vértice original de cada poligonal é mantido, cada cruzamento geométrico entre fios é calculado exatamente e inserido como vértice, e cada segmento é subdividido em todos os pontos marcados que nele incidem.

O verificador usa coordenadas racionais extraídas diretamente do SVG, deduplica pontos geométricos, constrói a adjacência e testa conectividade. Para cada painel, calcula (F=2-V+E) e confirma a identidade de Euler (V-E+F=2), apropriada ao grafo planar conexo.

**Objetivo:** produzir uma representação combinatória exata dos traços completos, adequada para a próxima construção de triangulações adaptadas aos vértices e cruzamentos.

**Limite:** a identidade de Euler e a extração do grafo não constroem uma equivalência entre os grafos Before/After, não produzem um homeomorfismo de discos e não provam isotopia ambiente 3D. O dado de sobreposição/altura deve continuar associado separadamente aos cruzamentos.

Verificador: `verificadores/tn_v_008_full_trace_planar_graph.py`. Workflow: `.github/workflows/tn-v-008-full-trace-planar-graph.yml`.


## Resultado da CI — 01/01/2027

CI AH.878 `53202953739`: **success**. Em ambos os painéis, a extração exata produz grafo conexo com 15 vértices geométricos distintos e 15 arestas após subdividir os segmentos nos três cruzamentos. A sequência de graus é idêntica: seis vértices de grau 1 (extremos), seis de grau 2 (vértices intermediários) e três de grau 4 (cruzamentos). A fórmula de Euler fornece (F=2-15+15=2), confirmando (V-E+F=2).

Coordenadas exatas dos cruzamentos:
- Before: AB ((230,250)), AC ((450,250)), BC ((22800/67,20760/67)).
- After: AB ((450,370)), AC ((230,370)), BC ((22760/67,20780/67)).

**Conclusão:** os dois diagramas têm o mesmo perfil de grafo planar abstrato (15 vértices, 15 arestas, mesma sequência de graus e três vértices de cruzamento de grau 4). Isso é um dado combinatório útil para construir uma correspondência marcada. Não é, isoladamente, um isomorfismo que preserve os rótulos e a ordem de incidência de cada fio; tampouco certifica homeomorfismo dos discos ou isotopia ambiente 3D.
