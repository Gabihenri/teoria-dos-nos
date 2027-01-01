# AH.7.872 — auditoria de compatibilidade coordenada dos extremos marcados

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.871 construiu homeomorfismos PL crescentes dos intervalos de parâmetros de cada fio, preservando a ordem dos quatro marcos. Essa correspondência componente a componente não deve ser confundida com igualdade de coordenadas no disco comum.

A AH.872 extrai exatamente os seis extremos das poligonais transportadas do SVG e os compara, por rótulo de fio e lado, com os extremos das poligonais-alvo da forma normal corrigida. A comparação é feita separadamente nos painéis Before e After, em coordenadas racionais/simbólicas exatas.

O propósito é identificar se uma extensão ambiente pode usar a identidade da carta coordenada. Se os pontos diferirem, isso não constitui obstrução a um homeomorfismo de discos: significa apenas que a extensão precisa incorporar explicitamente a aplicação PL da fronteira marcada (como a construída em AH.831), em vez de assumir identidade coordenada.

**Limite:** o teste de compatibilidade de coordenadas dos extremos não constrói uma extensão ambiente tridimensional, nem prova isotopia entre as duas realizações. A AH.861 continua impedindo a equivalência planar rotulada global sob a preservação simultânea das identidades de cruzamento.

Verificador: `verificadores/tn_v_008_marked_endpoint_coordinate_audit.py`. Workflow: `.github/workflows/tn-v-008-marked-endpoint-coordinate-audit.yml`.


## Resultado da CI — 01/01/2027

CI AH.872 `53200945349`: **success**. Os seis extremos rotulados coincidem entre os painéis Before e After do SVG transportado, mas não têm igualdade literal de coordenadas com os extremos escolhidos na carta da forma normal corrigida. Em ambos os painéis, os extremos de origem são A: ((-50,87)\to(17,-98)), B: ((-77,64)\to(100,0)), C: ((-17,98)\to(-77,-64)). Os extremos-alvo são A: ((-1/2,0)\to(1/2,0)), B: ((-1/2,-1/2)\to(1/2,1/2)), C: ((-1/2,1/2)\to(1/2,-1/2)).

Portanto, a identidade da carta coordenada não pode ser usada como mapa de fronteira. Isso não é obstrução: os seis rótulos e pareamentos são preservados, e a extensão precisa usar uma aplicação PL explícita de fronteira marcada, em vez da identidade. AH.831 oferece um mapa entre discos abstratos marcados, mas sua compatibilidade com os caminhos completos e com a realização tridimensional ainda precisa ser estabelecida.
