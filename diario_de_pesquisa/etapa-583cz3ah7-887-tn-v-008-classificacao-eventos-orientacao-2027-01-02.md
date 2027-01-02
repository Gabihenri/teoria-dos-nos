# AH.7.887 — classificação algébrica dos eventos de orientação

**Data:** 02/01/2027  
**Escopo:** polinômios de orientação dos pares de segmentos de fios distintos na família PL TN-V-008.  
**Estado:** verificador implementado; homologação condicionada à CI.

## Objetivo

AH.886 certificou o censo de cruzamentos geométricos únicos em todas as células abertas. AH.856 agrupou contatos por instante algébrico e ponto. A AH.887 dá o passo seguinte, ainda estritamente algébrico: para cada raiz global dos polinômios de orientação, determina quais incidências segmentares têm orientação nula e compara exatamente os sinais nos intervalos racionais imediatamente à esquerda e à direita do intervalo isolador da raiz.

Cada incidência é classificada como:
- **mudança de sinal:** o determinante de orientação troca de sinal;
- **zero sem mudança de sinal:** o polinômio toca zero sem inverter sinal.

A classificação é registrada por par de fios e por instante algébrico. O teste não substitui o filtro de pertinência dos parâmetros dos segmentos nem a deduplicação dos pontos geométricos; portanto, não interpreta automaticamente uma mudança de sinal como nascimento/desaparecimento de cruzamento.

## Limites

A etapa não classifica, sozinha, o tipo topológico local de todos os eventos, não verifica a ordem vertical over/under e não prova isotopia ambiente. A AH.854 permanece não homologada como auditoria completa; C15 e Wh(C15) permanecem em aberto.

Verificador: `verificadores/tn_v_008_orientation_event_classification.py`.  
Workflow: `.github/workflows/tn-v-008-orientation-event-classification.yml`.


## Resultado CI — 02/01/2027

CI `53229926820`: **success**. Foram reconciliados 108 instantes algébricos distintos e 214 incidências de polinômios de orientação. As 214 incidências mudam de sinal entre os intervalos racionais adjacentes; não houve zeros sem mudança de sinal nem raízes nos extremos do parâmetro. Distribuição: A–B = 8, A–C = 122 e B–C = 84 incidências com mudança de sinal. Em dois instantes (índices 71 e 95) apareceu uma única incidência, enquanto nos demais houve duas.

**Interpretação limitada:** o resultado descreve a mudança de sinal dos determinantes de orientação associados aos pares de segmentos. Não demonstra que cada incidência corresponda a um cruzamento geométrico distinto, nem classifica isoladamente nascimento/desaparecimento de cruzamentos ou a coerência over/under. A constância do censo geométrico nas células abertas vem da AH.886; a separação vertical uniforme vem da AH.881. A auditoria completa AH.854 continua não homologada.
