# AH.7.614-C15 — reconciliação entre germes locais e uniões de intervalos

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Questão

Relacionar a classificação local de AH.613 com a geometria unidimensional das componentes de suporte: germes em raios opostos devem corresponder a extremos de intervalos que se tocam; germes no mesmo raio devem produzir sobreposição positiva após alinhamento dos levantamentos.

## Método exato

Para cada par de germes com a mesma classe toroidal de vértice:
1. compara-se a colinearidade dos vetores tangentes racionais;
2. verifica-se a equivalência da reta suporte por uma translação inteira;
3. ajusta-se o representante da translação por um múltiplo inteiro da direção primitiva, fazendo coincidir exatamente os extremos que representam o mesmo vértice toroidal;
4. comparam-se os intervalos racionais alinhados.

O critério é:
- **raios opostos:** um intervalo termina exatamente onde o outro começa;
- **mesmo raio:** a interseção dos intervalos tem comprimento estritamente positivo;
- **não colineares:** permanecem fora da classificação de concatenação retilínea.

## Limites

O teste é restrito aos segmentos e intervalos da enumeração finita. A condição de toque local não demonstra que a união completa seja uma aresta maximal global; sobreposição local não resolve a multiplicidade geométrica de toda a componente; pares não colineares não são automaticamente interseções transversais de subvariedades.

## Classificação

**Verificado computacionalmente, condicionado à CI:** reconciliação racional exata entre direção dos germes e relação dos intervalos após alinhamento por translações inteiras.  
**Em aberto:** maximalidade global das arestas e links locais completos.

## Próximo passo

AH.615-C15: auditar se a relação de continuação obtida pelos germes opostos é transitiva ao longo de cada classe de suporte e se suas cadeias coincidem com as componentes maximais finitas.
