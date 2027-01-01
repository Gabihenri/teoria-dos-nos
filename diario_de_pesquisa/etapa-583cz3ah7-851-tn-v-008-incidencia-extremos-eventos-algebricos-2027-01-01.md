# AH.7.851 — incidência exata de extremos em segmentos nos eventos algébricos

**Data:** 01/01/2027  
**Escopo:** pares de segmentos não adjacentes do mesmo fio na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A etapa completa a classificação iniciada na AH.850. Para cada instante algébrico isolado por um dos quatro determinantes de orientação, avalia exatamente os outros determinantes e os produtos escalares
\[
(P-U)\cdot(P-V),
\]
que, quando a orientação é zero, decidem se o ponto \(P\) pertence ao segmento fechado \(UV\): o valor deve ser não positivo. A avaliação algébrica usa o mesmo procedimento certificado por máximo divisor comum e refinamento racional do intervalo isolante.

A rotina também verifica se algum dos dois segmentos se degenera no instante. Dois ou mais extremos incidentes são registrados como candidatos a sobreposição, para inspeção.

**Limite:** a auditoria cobre os instantes-raiz da lista atual de polinômios de orientação. Não substitui uma prova de exaustividade da lista de eventos nem, isoladamente, certifica a ausência de interseções em todos os tempos ou uma isotopia ambiente.

Verificador: `verificadores/tn_v_008_self_intersection_event_incidence.py`. Workflow: `.github/workflows/tn-v-008-self-intersection-event-incidence.yml`.


## Resultado homologado da CI — 01/01/2027

Workflow AH.851, run `53194987674`: **success**. Foram classificados exatamente 59 registros par-evento. Resultado: zero cruzamentos próprios, zero incidências de extremo em segmento oposto, zero candidatos a sobreposição colinear e zero segmentos degenerados. Todas as desigualdades de parâmetro foram decididas exatamente nos instantes algébricos isolados.

A conclusão vale para os eventos da lista atual de raízes dos polinômios de orientação. A exaustividade global da lista e a certificação de toda a trajetória continuam sendo obrigações separadas.
