# AH.7.845 — reconciliação dos livros global e local de eventos algébricos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; TN-V-008; Capítulo 34.  
**Estado:** verificador e CI criados; homologação condicionada ao sucesso da execução.

## 1. Questão

AH.838 conta instantes algébricos globais, agrupando registros de determinantes diferentes quando correspondem à mesma raiz real. AH.842 agrupa eventos por par de segmentos e instante. Esses totais têm unidades de contagem distintas e não devem ser confundidos.

## 2. Reconciliação pretendida

A rotina reexecuta os dois verificadores e exige:
- 214 registros brutos de raízes em ambos os inventários;
- 108 instantes algébricos globais distintos;
- 106 instantes com mais de um registro-fonte, com máximo de dois registros;
- 214 grupos locais par-de-segmentos/instante;
- zero pares com orientação identicamente nula.

Assim, 108 é o número de instantes globais distintos, enquanto 214 é o número de grupos locais indexados também pelo par de segmentos. A diferença não é contradição.

## 3. Método e limites

Os cálculos algébricos permanecem nos verificadores AH.838 e AH.842; AH.845 os reexecuta e reconcilia os invariantes impressos. Não introduz um terceiro método de isolamento de raízes nem prova que o inventário de eventos seja exaustivo.

A etapa não demonstra incidência geométrica adicional, isotopia relativa à fronteira, levantamento espacial ou preservação da ordem de alturas A>B>C.

## 4. Arquivos

- Verificador: `verificadores/tn_v_008_event_ledger_reconciliation.py`
- Workflow: `.github/workflows/tn-v-008-event-ledger-reconciliation.yml`

**Homologação:** somente após CI concluída com sucesso.


## Resultado homologado da CI — 01/01/2027

Workflow AH.845, run `53193945115`: **success**. O log confirmou 214 registros brutos, 108 instantes algébricos globais, 106 instantes com múltiplos registros-fonte, máximo de dois registros por instante, 214 grupos locais e zero pares persistentemente colineares. A reconciliação dos dois níveis de contagem foi aprovada; exaustividade e isotopia permanecem abertas.
