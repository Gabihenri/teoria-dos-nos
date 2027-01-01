# AH.7.873 — mapa PL de leque usando os seis extremos reais do SVG

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.872 mostrou que os extremos rotulados do SVG transportado e os extremos normalizados da forma normal corrigida não coincidem em coordenadas. A AH.873 substitui os polígonos abstratos usados na AH.831 pelos seis pontos efetivamente extraídos do SVG.

A ordem cíclica usada é (R_B,R_A,R_C,L_B,L_A,L_C). O polígono-alvo normalizado usa, na mesma ordem, ((1/2,1/2),(1/2,0),(1/2,-1/2),(-1/2,-1/2),(-1/2,0),(-1/2,1/2)). Em cada painel, os seis pontos de origem são extraídos do SVG e verificados exatamente.

O verificador calcula o centroide de cada hexágono e constrói a triangulação em leque. Confere convexidade estrita, orientação consistente dos seis triângulos e determinantes afins com razão positiva. Assim, as seis aplicações afins triangulares se colam em um homeomorfismo PL dos discos que leva cada extremo marcado ao correspondente.

**Limite:** isso constrói um mapa PL entre discos marcados usando os extremos reais, mas não demonstra que a aplicação leve os caminhos completos dos três fios aos caminhos-alvo, nem que se estenda a um homeomorfismo tridimensional comum. A compatibilidade com as aplicações de arcos da AH.871 permanece como etapa seguinte.

Verificador: `verificadores/tn_v_008_actual_marked_boundary_fan_map.py`. Workflow: `.github/workflows/tn-v-008-actual-marked-boundary-fan-map.yml`.
