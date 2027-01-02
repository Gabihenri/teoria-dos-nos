# AH.7.889 — reconciliação diagnóstica entre os livros de eventos

**Data:** 02/01/2027  
**Escopo:** comparação reprodutível entre AH.856 (agrupamento por ponto algébrico) e AH.847 (reconciliação com incidência em segmentos finitos).  
**Estado:** diagnóstico implementado; conclusão matemática pendente de CI e investigação.

## Motivação

Os registros existentes apresentam uma divergência de escopo que não pode ser ignorada. A AH.856 registra 108 instantes algébricos, 10 incidências de extremos em segmentos opostos e cinco pontos geométricos únicos. Já a AH.847, ao reconciliar o livro global de determinantes com o verificador de segmentos finitos, reporta 214/214 registros de raízes sem interseção em segmentos finitos.

Essas afirmações não são automaticamente contraditórias: os procedimentos podem estar testando objetos diferentes, agrupando raízes de modo distinto ou aplicando predicados de incidência diferentes. Mas, até que os registros sejam ligados um a um, não se pode usar a AH.856 para classificar nascimentos/desaparecimentos de cruzamentos nem usar a AH.847 para descartar os cinco pontos-evento.

## Verificação implementada

O verificador executa novamente os dois pipelines, extrai os invariantes publicados por cada um e confirma que a divergência é reproduzível. Ele não escolhe um resultado como correto e não altera os dados científicos de origem.

Verificador: `verificadores/tn_v_008_event_ledger_discrepancy.py`.  
Workflow: `.github/workflows/tn-v-008-event-ledger-discrepancy.yml`.

## Resultado esperado e limites

A CI deve confirmar, separadamente, 108 instantes / 10 incidências / 5 pontos na AH.856 e 214/214 registros sem interseção finita na AH.847. Se ambos forem reproduzidos, a saída marca **DISCREPANCY CONFIRMED** como diagnóstico, não como falha matemática resolvida.

A próxima investigação deve mapear os cinco pontos-evento aos determinantes, intervalos algébricos e índices de segmentos que os originaram, comparando diretamente o predicado `point_on_segment_at_root` com o teste de incidência usado na AH.856. A AH.854 permanece não homologada; nenhum nascimento/morte de cruzamento, tangência ou equivalência ambiente é afirmado nesta etapa.
