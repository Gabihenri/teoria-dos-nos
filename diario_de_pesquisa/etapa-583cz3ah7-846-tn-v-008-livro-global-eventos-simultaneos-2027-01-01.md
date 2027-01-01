# AH.7.846 — livro global de incidência temporal dos eventos simultâneos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; candidata TN-V-008; Capítulo 34.  
**Estado:** verificador e workflow criados; CI pendente.

## 1. Objetivo

A AH.845 reconciliou a contagem de 108 instantes algébricos globais com 214 grupos locais par-segmentos/instante. A AH.846 aprofunda o ledger global: cada registro de determinante é agrupado pelo instante algébrico exato e associado ao tipo de par de fios (AB, AC ou BC) e aos índices de segmentos que o originaram.

## 2. Método

A rotina reexecuta a construção dos polinômios de orientação da AH.837, isola as raízes reais no intervalo aberto e usa máximo divisor comum, com isolamento de raiz comum, para identificar registros que representam o mesmo instante algébrico. Em seguida, consolida os tipos de pares de fios presentes em cada cluster.

As contagens globais esperadas são verificadas contra AH.838: 214 registros brutos, 108 instantes, 106 clusters múltiplos e no máximo dois registros por cluster.

## 3. Cuidado interpretativo

Um mesmo instante pode reunir registros de mais de um par de fios, mas isso não demonstra, por si só, contato geométrico, cruzamento triplo ou incidência simultânea dos segmentos finitos. A nulidade de um determinante é condição de alinhamento de retas-suporte; a incidência nos segmentos finitos exige testes próprios. A etapa também não prova a exaustividade do inventário nem uma isotopia.

## 4. Arquivos

- Verificador: `verificadores/tn_v_008_global_simultaneous_event_ledger.py`
- Workflow: `.github/workflows/tn-v-008-global-simultaneous-event-ledger.yml`

**Homologação:** condicionada ao sucesso da CI.


## Resultado homologado da CI — 01/01/2027

Workflow AH.846, run `53194068459`: **success**. Foram confirmados 214 registros brutos, 108 instantes algébricos distintos, 106 clusters com múltiplos registros, máximo de dois registros por cluster. Nenhum dos 108 clusters reúne mais de um tipo de par de fios: 108 clusters envolvem exatamente um tipo de par. Isso é uma propriedade do ledger de determinantes; não equivale a uma prova de ausência de incidências geométricas entre os três fios.
