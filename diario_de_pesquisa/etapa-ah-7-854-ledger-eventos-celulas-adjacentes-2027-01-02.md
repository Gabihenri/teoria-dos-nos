AH.7.854 — ledger de eventos por células adjacentes

O indicador de cruzamento próprio é falso no instante em que um dos determinantes de orientação zera. Comparar o estado de cada célula com o valor no instante algébrico classifica indevidamente uma passagem ordinária por vértice como mudança de cruzamento.

A auditoria agora compara os estados das duas células abertas adjacentes. Cada evento é rotulado como SEGMENT_PAIR_STATUS_CHANGE quando os estados laterais diferem; VERTEX_TRANSFER_OR_CONTACT quando há incidência finita mas o estado lateral é preservado; ou ORIENTATION_EVENT_NO_FINITE_CONTACT quando há raiz de orientação sem contato finito. O log EVENT_LEDGER registra sinais e incidências.

Os representantes racionais permanecem dentro das células, entre limites isoladores consecutivos. A correção de classificação não homologa AH.854: a CI precisa passar e os eventos devem ser reconciliados com o ledger global. Mesmo uma aprovação não certifica altura sobre/baixo nem isotopia ambiente.


## Addendum de correção da interpolação — 02/01/2027

A auditoria posterior mostrou que a função de orientação anterior não correspondia à interpolação linear das posições before/after. A correção matemática está registrada em `diario_de_pesquisa/correcao-formula-orientacao-interpolacao-PL-AH854-2027-01-02.md`; 1.576 polinômios foram comparados e, após a correção, todos coincidiram exatamente com a expansão direta.

As contagens antigas desta nota são históricas e não devem ser usadas como estado atual. Com a fórmula corrigida, o ledger global encontrou 12 pontos geométricos distintos: 11 interiores (AC=5, BC=6) e um ponto de fronteira em t=0. Os 11 pontos interiores têm duas incidências segmentares adjacentes e duas transições locais cada, totalizando 22 transições. O ponto de fronteira tem duas incidências, sem transição entre células interiores.

AH.886 foi revalidada (run 15, `53268918706`): 221 instantes globais, 443 células abertas, AB=AC=BC=1 em todas, 11 eventos de vértice preservando o cruzamento nas células adjacentes. AH.854 continua **NÃO HOMOLOGADA** porque as asserções originais de zero contato/zero transição falham com o filme corrigido. Nenhuma asserção original foi relaxada.
