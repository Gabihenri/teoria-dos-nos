# Etapa AH.7.854 — correção do predicado de incidência finita

**Data:** 02/01/2027

A auditoria encontrou que o teste de pertinência a segmento usava a soma (P-U)·(P-V) <= 0. Essa condição é necessária, mas não suficiente para pertinência a um segmento finito em duas dimensões; termos de coordenadas podem se compensar.

O teste foi substituído por duas desigualdades coordenadas: (P_x-U_x)(P_x-V_x) <= 0 e (P_y-U_y)(P_y-V_y) <= 0, avaliadas exatamente no instante algébrico por sign_at_root. A incidência exige colinearidade (orientação nula) e inclusão coordenada a coordenada no segmento fechado.

A correção alinha AH.854 ao critério exato usado na AH.841/AH.856. Não implica aprovação automática: a CI AH.854 precisa passar e os totais precisam ser reconciliados com AH.841, AH.847, AH.856 e AH.889. Isotopia ambiente permanece fora do escopo.


## Addendum de correção da interpolação — 02/01/2027

A auditoria posterior mostrou que a função de orientação anterior não correspondia à interpolação linear das posições before/after. A correção matemática está registrada em `diario_de_pesquisa/correcao-formula-orientacao-interpolacao-PL-AH854-2027-01-02.md`; 1.576 polinômios foram comparados e, após a correção, todos coincidiram exatamente com a expansão direta.

As contagens antigas desta nota são históricas e não devem ser usadas como estado atual. Com a fórmula corrigida, o ledger global encontrou 12 pontos geométricos distintos: 11 interiores (AC=5, BC=6) e um ponto de fronteira em t=0. Os 11 pontos interiores têm duas incidências segmentares adjacentes e duas transições locais cada, totalizando 22 transições. O ponto de fronteira tem duas incidências, sem transição entre células interiores.

AH.886 foi revalidada (run 15, `53268918706`): 221 instantes globais, 443 células abertas, AB=AC=BC=1 em todas, 11 eventos de vértice preservando o cruzamento nas células adjacentes. AH.854 continua **NÃO HOMOLOGADA** porque as asserções originais de zero contato/zero transição falham com o filme corrigido. Nenhuma asserção original foi relaxada.
