# AH.7.878 — extração exata do grafo planar dos traços completos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.877 encontrou domínios convexos que cobrem todos os caminhos. A AH.878 passa a codificar os próprios traços como grafos planares finitos: cada vértice original de cada poligonal é mantido, cada cruzamento geométrico entre fios é calculado exatamente e inserido como vértice, e cada segmento é subdividido em todos os pontos marcados que nele incidem.

O verificador usa coordenadas racionais extraídas diretamente do SVG, deduplica pontos geométricos, constrói a adjacência e testa conectividade. Para cada painel, calcula (F=2-V+E) e confirma a identidade de Euler (V-E+F=2), apropriada ao grafo planar conexo.

**Objetivo:** produzir uma representação combinatória exata dos traços completos, adequada para a próxima construção de triangulações adaptadas aos vértices e cruzamentos.

**Limite:** a identidade de Euler e a extração do grafo não constroem uma equivalência entre os grafos Before/After, não produzem um homeomorfismo de discos e não provam isotopia ambiente 3D. O dado de sobreposição/altura deve continuar associado separadamente aos cruzamentos.

Verificador: `verificadores/tn_v_008_full_trace_planar_graph.py`. Workflow: `.github/workflows/tn-v-008-full-trace-planar-graph.yml`.
