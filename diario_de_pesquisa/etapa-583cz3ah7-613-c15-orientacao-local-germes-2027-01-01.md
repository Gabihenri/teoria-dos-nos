# AH.7.613-C15 — orientação local dos germes em vértices do quociente

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Questão

Classificar exatamente os pares de germes de segmentos que incidem em uma mesma classe de vértice de \(T^4\), distinguindo continuação retilínea, sobreposição na mesma direção e incidência não colinear.

## Definição operacional

Para um segmento orientado de \(p\) a \(q\), os vetores tangentes que apontam para dentro do segmento são:
- no slot 0, \(q-p\);
- no slot 1, \(p-q\).

Dois vetores não nulos \(u,v\in\mathbb Q^4\) são colineares se existe \(c\in\mathbb Q\) tal que \(v=cu\). O sinal de \(c\) determina:
- **same-ray** (\(c>0\)): germes no mesmo raio, candidatos a sobreposição;
- **opposite-ray** (\(c<0\)): germes em raios opostos, candidatos a continuação retilínea;
- **non-collinear**: direções locais distintas, sem concatenação retilínea.

Os registros são agrupados por igualdade exata da classe toroidal do extremo. O identificador de incidência é (segmento, slot), preservando os dois germes de um laço.

## Auditoria

O verificador percorre todos os pares não ordenados de germes em cada classe de vértice enumerada e exige que cada par pertença exatamente a uma das três categorias. A colinearidade e o sinal do fator são calculados sobre racionais, sem arredondamento.

## Limites

A classificação é local e relativa à lista finita de segmentos de AH.583. Germes em raios opostos são apenas candidatos a continuação; para concluir uma aresta maximal é necessário verificar a compatibilidade dos levantamentos e a ausência de obstruções ao longo de toda a componente. Germes no mesmo raio indicam direções coincidentes, mas não estabelecem sozinhos a extensão comum. Pares não colineares não são necessariamente transversais no sentido de interseção de subvariedades de dimensão superior; aqui significam apenas direções tangentes distintas.

Não se afirma completude dos links dos vértices, estrutura CW global ou maximalidade global das arestas.

## Classificação

**Verificado computacionalmente, condicionado à CI:** classificação racional exata dos pares de germes enumerados.  
**Em aberto:** reconstrução dos links locais completos e compatibilidade global das colagens.

## Próximo passo

AH.614-C15: relacionar os pares de germes opostos e coincidentes com a união efetiva dos intervalos de suporte, evitando contar como aresta distinta uma continuação já incorporada na mesma componente.
