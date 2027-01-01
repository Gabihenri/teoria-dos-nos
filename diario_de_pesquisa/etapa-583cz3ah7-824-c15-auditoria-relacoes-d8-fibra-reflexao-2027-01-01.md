# AH.7.824-C15 — auditoria das relações completas na fibra de reflexão D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53152377342, job 164594242860, etapa Verify full D8 reflection-fiber relations.

## Motivação

A AH.802 examinou 4096 pares de twists para a reflexão
X=[[3,2],[-4,-3]], com U_r=T e U_s=XT⁻¹, e reteve
512 pares que satisfaziam SRSR=1. Isso não basta para
uma seção de D8: também é necessário R⁴=1 e S²=1.

## Resultado

Para M2 e M3, k=1, na mesma fibra de blocos livres:

| Teste | M2 | M3 |
|---|---:|---:|
| Pares brutos de twists | 4096 | 4096 |
| Levantamentos R com R⁴=1 | 0 | 0 |
| Levantamentos S com S²=1 | 0 | 0 |
| Pares que satisfazem apenas SRSR=1 | 512 | 512 |
| Seções D8 completas | 0 | 0 |

A CI verifica as relações por igualdade exata das aplicações
nos geradores integrais do grupo auxiliar. A conclusão
é que a fibra particular de AH.802 não contém seção D8.

## Errata das AH.802–AH.806

As contagens e estruturas afins de AH.802–AH.806 permanecem
corretas para o conjunto de soluções da equação isolada
SRSR=1. Não podem, porém, ser interpretadas como seções
D8 nem como famílias de seções. As interpretações anteriores
nesse sentido ficam retiradas. Os diários AH.802–AH.806,
as seções 30.307–30.311 e o índice-mestre foram anotados
com esta correção.

A AH.799 é independente: ali foram filtradas as três
relações D8 completas em uma janela integral limitada,
obtendo 1024 seções explícitas por modelo. Portanto, a
auditoria não refuta a existência de seções D8 em outras
fibras; corrige somente a fibra de AH.802.

## Limites

Não se classificam todas as involuções X∈Γ(2), todos os
blocos livres U_r, nem todas as seções integrais. A
existência de seções na janela AH.799 não fornece a
contagem global. Não identifica os modelos com a colagem
original C15 e não determina Wh(C15).
