# AH.7.841 — auditoria de interseção finita em todos os eventos algébricos

**Data:** 01/01/2027  
**Escopo:** TN-V-008, Teoria dos Nós.  
**Estado:** verificador e CI criados; execução pendente.

## Motivação

AH.839 terminou com zero incidências de extremos em segmentos finitos; AH.840, por consequência, produziu um grafo vazio. Isso é um resultado negativo válido para a classe de incidências testada, mas não deve ser confundido com uma certificação global de ausência de interseções.

## Método

Para cada raiz isolada de cada um dos quatro determinantes de orientação associados a um par de segmentos móveis, AH.841 decide exatamente os quatro sinais algébricos. Testa então a condição de interseção própria (sinais opostos em ambos os pares) e os contatos de extremo em segmento fechado. As decisões são feitas com a rotina exata de sinais de AH.837 e aritmética racional/algebraica, sem ponto flutuante.

## Limites

Os registros são por determinante-fonte e podem repetir o mesmo instante algébrico. A auditoria classifica a lista de raízes já gerada, mas não prova por si só a exaustividade dessa lista, nem trata todos os casos de colinearidade persistente. Não certifica isotopia ambiente nem preservação de alturas.

## Próxima etapa

AH.842: deduplicar os eventos geométricos por instante e par de segmentos e provar a exaustividade da lista de eventos, incluindo casos degenerados e colinearidade persistente.


## Resultado da CI — 01/01/2027

Workflow `Verify AH.7.841 exact finite-segment event audit`, run `53193050732`: **success**. O log registra 214 raízes, distribuídas por 130 chaves de pares de segmentos, com 0 interseções próprias, 0 contatos de extremos e 214 eventos sem interseção dos segmentos finitos. Isso vale para as raízes candidatas isoladas pelo método atual; não prova exaustividade da lista.
