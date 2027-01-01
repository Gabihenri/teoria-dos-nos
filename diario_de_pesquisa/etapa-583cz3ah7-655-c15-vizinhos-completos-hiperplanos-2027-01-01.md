# AH.7.655-C15 — vizinhanças completas dos hiperplanos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito  
**CI:** [run 53083113162](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53083113162) — sucesso  
**Verificador:** `verificadores/ah7655_c15_full_hyperplane_neighborhoods.py`

## Objetivo

Repetir a classificação de vizinhanças dos hiperplanos, agora usando todos os vértices de posto quatro de cada arranjo, e não apenas os 67 vértices comuns.

## Resultados

**Arranjo transportado**
- vértices: 126;
- hiperplanos recortados: 64;
- vizinhanças completas distintas: 19;
- histograma dos tamanhos: `{1: 10, 2: 8, 38: 1}`;
- hiperplanos em classes não unitárias: 54.

**Arranjo padrão**
- vértices: 155;
- hiperplanos recortados: 38;
- vizinhanças completas distintas: 29;
- histograma dos tamanhos: `{1: 26, 2: 2, 8: 1}`;
- hiperplanos em classes não unitárias: 12.

A CI terminou com `PASS` e confirmou que as classes esgotam cada família de hiperplanos.

## Interpretação

Ampliar a vizinhança dos hiperplanos de 67 para todos os vértices de cada arranjo **não** eliminou as classes repetidas. Os histogramas permaneceram iguais aos de AH.654. Isso mostra que a incidência com vértices de posto quatro, isoladamente, não distingue todos os hiperplanos.

A classe de 38 hiperplanos no arranjo transportado e a classe de 8 no padrão têm vizinhança vazia nesse conjunto de vértices. A interpretação natural é que a assinatura atual não detecta hiperplanos que não contêm vértices de posto quatro enumerados. Não se deve confundir vizinhança vazia com hiperplanos geometricamente iguais: as equações afins podem ser distintas.

## Limites

O resultado não determina o grupo de automorfismos completo. A estrutura de incidência vértice–hiperplano não contém informação suficiente para distinguir as classes vazias. Não se conclui equivalência ou não-equivalência topológica.

## Próxima etapa

Examinar os hiperplanos por seus dados afins exatos e por incidências entre hiperplanos: interseções não vazias no domínio, posto das normais, níveis e relações com a fronteira. O objetivo é construir invariantes de dimensão inferior/adjacência, sem tratar a igualdade de vizinhanças de vértices como igualdade geométrica.

## Reprodutibilidade

Execução oficial no commit `adf5ff43a8888b7e9e54800487271879516fd3dc`; job `verify` concluído com sucesso. Resultados extraídos diretamente do log oficial.
