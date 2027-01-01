# AH.7.615-C15 — transitividade da continuação por contato de intervalos

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Questão

Verificar se a relação de contato entre intervalos levantados (interseção não vazia, incluindo contato em um único extremo) gera, por fecho transitivo, exatamente as componentes conexas maximais da união finita de intervalos em cada classe de suporte traduzido.

## Método

Para cada classe de suporte:
1. alinham-se os intervalos a um representante comum por translações inteiras;
2. constrói-se um grafo cujos vértices são os intervalos e cujas arestas representam contato exato;
3. calcula-se a partição em componentes conexas por união-find;
4. calcula-se independentemente a união maximal dos intervalos;
5. compara-se a lista ordenada dos intervalos envoltórios de cada componente do grafo com a lista de componentes da união.

A igualdade é exigida exatamente sobre \(\mathbb Q\). Componentes distintas devem permanecer separadas por lacunas estritamente positivas.

## Interpretação

O resultado, se aprovado, mostra que a relação de continuação definida por contato de intervalos é transitiva no fecho de cadeias e que suas classes coincidem com as componentes maximais da família finita. Isso fornece uma caracterização combinatória independente da rotina de fusão de intervalos.

## Limites

O universo é a família finita de segmentos enumerada em AH.583/AH.596. O teste não prova que essa família contenha todos os segmentos relevantes no toro, nem que as componentes sejam arestas globalmente maximais na decomposição geométrica completa. Não estabelece completude CW.

## Classificação

**Verificado computacionalmente, condicionado à CI:** equivalência entre componentes do grafo de contato e componentes maximais da união finita de intervalos.  
**Em aberto:** completude global da enumeração e maximalidade das arestas no toro.

## Próximo passo

AH.616-C15: auditar estabilidade da partição em componentes sob mudanças de representante da reta suporte e escolhas equivalentes de translação inteira.
