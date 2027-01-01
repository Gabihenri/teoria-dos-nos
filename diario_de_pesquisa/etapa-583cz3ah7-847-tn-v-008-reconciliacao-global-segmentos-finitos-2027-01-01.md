# AH.7.847 — reconciliação entre simultaneidade global e incidência em segmentos finitos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; candidata TN-V-008; Capítulo 34.  
**Estado:** verificador e workflow criados; CI pendente.

## 1. Pergunta

A AH.846 mostrou que os 108 clusters globais de zeros de determinantes envolvem, cada um, apenas um tipo de par de fios. A AH.841 classificou os 214 registros-fonte como eventos sem interseção entre os segmentos finitos. A AH.847 coloca esses resultados lado a lado numa auditoria reproduzível.

## 2. Critérios

A rotina reexecuta AH.846 e AH.841 e exige:
- 214 registros brutos e 108 instantes algébricos globais;
- zero clusters globais com mais de um tipo de par de fios;
- 108 clusters com exatamente um tipo de par;
- 214 registros classificados como sem interseção de segmentos finitos;
- 130 chaves distintas de pares de segmentos.

## 3. Interpretação

O resultado esperado significa que, no inventário atual, os zeros simultâneos de determinantes se agrupam dentro de um único tipo de par de fios por instante global, e nenhum dos 214 registros-fonte corresponde a interseção dos segmentos finitos. Não significa que a lista de eventos seja exaustiva, nem que não existam eventos em tempos não incluídos no inventário. Também não prova a isotopia planar relativa à fronteira ou sua extensão ambiente.

A distinção é essencial: zeros de orientação detectam alinhamentos com retas-suporte; o teste finito verifica se os segmentos realmente se intersectam naquele instante.

## 4. Arquivos

- Verificador: `verificadores/tn_v_008_global_finite_event_reconciliation.py`
- Workflow: `.github/workflows/tn-v-008-global-finite-event-reconciliation.yml`

**Homologação:** condicionada à CI própria.


## Resultado homologado da CI — 01/01/2027

Workflow AH.847, run `53194250454`: **success**. O verificador reexecutou os dois certificados-fonte e confirmou 214 registros em 108 clusters globais, nenhum cluster com tipos distintos de pares de fios, e 214/214 registros sem interseção de segmentos finitos, em 130 chaves de pares. O resultado é uma reconciliação entre inventários existentes; não prova exaustividade temporal nem isotopia.
