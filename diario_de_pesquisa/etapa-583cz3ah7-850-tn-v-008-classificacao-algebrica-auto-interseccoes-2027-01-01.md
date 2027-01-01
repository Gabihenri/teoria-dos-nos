# AH.7.850 — classificação algébrica de eventos de auto-interseção

**Data:** 01/01/2027  
**Escopo:** pares de segmentos não adjacentes do mesmo fio na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A AH.849 identificou eventos de orientação e amostrou as células complementares. A AH.850 avança para os próprios instantes algébricos: para cada raiz isolada de um determinante-fonte, calcula o sinal exato dos quatro determinantes relevantes no mesmo instante. O sinal é decidido por máximo divisor comum (para certificar zeros compartilhados) e refinamento racional do intervalo isolante (para sinais não nulos).

O critério de cruzamento próprio é a oposição estrita dos sinais dos dois extremos de cada segmento em relação à reta-suporte do outro. Um zero de orientação não é tratado automaticamente como contato: pode ocorrer fora do segmento finito. A rotina distingue os padrões que excluem cruzamento próprio e interrompe se encontrar padrão de sinais que ainda permita cruzamento próprio.

**Limite:** esta etapa não certifica todos os contatos de extremos, pois a inclusão do parâmetro de interseção nos dois segmentos exige uma decisão adicional quando há zeros. Portanto, mesmo uma CI aprovada não será prova completa de simplicidade de cada fio nem de isotopia.

Verificador: `verificadores/tn_v_008_self_intersection_event_classification.py`. Workflow: `.github/workflows/tn-v-008-self-intersection-event-classification.yml`.


## Resultado homologado da CI — 01/01/2027

Workflow AH.850, run `53194804431`: **success**. Foram classificados 59 registros par-evento. Em nenhum deles o padrão de sinais certificou cruzamento próprio dos dois segmentos não adjacentes; não houve padrão inconclusivo quanto a cruzamento próprio. A rotina registrou 59 eventos de orientação-zero excluídos da categoria de cruzamento próprio.

**Ressalva decisiva:** o verificador ainda não decide inclusão de parâmetros para classificar contatos de extremos nos segmentos finitos (contador de testes de contato = 0). Portanto, o resultado exclui cruzamentos próprios nos registros tratados, mas não exclui todos os contatos nem certifica simplicidade integral dos fios.
