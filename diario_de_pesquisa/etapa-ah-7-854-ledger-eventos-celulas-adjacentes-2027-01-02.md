AH.7.854 — ledger de eventos por células adjacentes

O indicador de cruzamento próprio é falso no instante em que um dos determinantes de orientação zera. Comparar o estado de cada célula com o valor no instante algébrico classifica indevidamente uma passagem ordinária por vértice como mudança de cruzamento.

A auditoria agora compara os estados das duas células abertas adjacentes. Cada evento é rotulado como SEGMENT_PAIR_STATUS_CHANGE quando os estados laterais diferem; VERTEX_TRANSFER_OR_CONTACT quando há incidência finita mas o estado lateral é preservado; ou ORIENTATION_EVENT_NO_FINITE_CONTACT quando há raiz de orientação sem contato finito. O log EVENT_LEDGER registra sinais e incidências.

Os representantes racionais permanecem dentro das células, entre limites isoladores consecutivos. A correção de classificação não homologa AH.854: a CI precisa passar e os eventos devem ser reconciliados com o ledger global. Mesmo uma aprovação não certifica altura sobre/baixo nem isotopia ambiente.
