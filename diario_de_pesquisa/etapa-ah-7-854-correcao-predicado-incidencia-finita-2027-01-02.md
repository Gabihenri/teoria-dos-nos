# Etapa AH.7.854 — correção do predicado de incidência finita

**Data:** 02/01/2027

A auditoria encontrou que o teste de pertinência a segmento usava a soma (P-U)·(P-V) <= 0. Essa condição é necessária, mas não suficiente para pertinência a um segmento finito em duas dimensões; termos de coordenadas podem se compensar.

O teste foi substituído por duas desigualdades coordenadas: (P_x-U_x)(P_x-V_x) <= 0 e (P_y-U_y)(P_y-V_y) <= 0, avaliadas exatamente no instante algébrico por sign_at_root. A incidência exige colinearidade (orientação nula) e inclusão coordenada a coordenada no segmento fechado.

A correção alinha AH.854 ao critério exato usado na AH.841/AH.856. Não implica aprovação automática: a CI AH.854 precisa passar e os totais precisam ser reconciliados com AH.841, AH.847, AH.856 e AH.889. Isotopia ambiente permanece fora do escopo.
