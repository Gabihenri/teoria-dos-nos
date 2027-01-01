# AH.7.616-C15 — invariância sob mudança de representante da reta suporte

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Questão

Verificar se a partição dos segmentos em componentes conexas da união de intervalos depende da escolha do representante da reta suporte ou da escolha do representante da translação inteira.

## Método

Em cada classe de suporte traduzido, o verificador repete a construção da união:
- usando cada segmento da classe, sucessivamente, como âncora alternativa;
- usando representantes de translação relacionados por \(z\mapsto z+kd\), para \(k\in\{-2,-1,0,1,2\}\), onde \(d\) é a direção primitiva canônica.

Para cada escolha, compara-se:
1. a lista normalizada das componentes maximais (subtraindo o menor extremo global);
2. a lista normalizada das lacunas estritamente positivas;
3. a partição dos índices dos segmentos induzida pelo grafo de interseção dos intervalos.

A comparação é exata sobre \(\mathbb Q\).

## Critério

Todas as escolhas de âncora e de representante equivalente devem produzir as mesmas componentes e lacunas normalizadas, bem como a mesma partição dos segmentos em blocos conexos.

## Limites

A auditoria trata apenas das classes e segmentos finitos já enumerados. O teste não demonstra que a enumeração seja completa no toro, nem que as componentes finitas sejam arestas maximalmente imersas em uma decomposição CW global.

## Classificação

**Verificado computacionalmente, condicionado à CI:** invariância da partição e das componentes normalizadas sob as mudanças finitas de representante testadas.  
**Em aberto:** completude global das famílias de suporte e maximalidade global das arestas.

## Próximo passo

AH.617-C15: construir um certificado canônico independente da âncora para cada componente finita, baseado no conjunto de segmentos e nos extremos racionais globais.
