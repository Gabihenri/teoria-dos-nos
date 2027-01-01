# AH.7.612-C15 — invariância afim das incidências de extremidade

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Questão

Verificar se a transformação afim utilizada nos modelos preserva, na enumeração finita, a correspondência entre extremos das componentes de suporte, slots de extremidade dos segmentos e classes de vértices do toro.

## Construção

O verificador reutiliza o rastreamento de AH.611 e o emparelhamento bijetivo de segmentos e slots de AH.608. Para cada testemunho de extremo de componente, transporta:
- o identificador do segmento pela permutação afim;
- o slot 0/1 pela orientação correspondente;
- o ponto extremo pela aplicação afim, reduzido módulo \(\mathbb Z^4\).

Compara-se o conjunto de registros transportados e suas multiplicidades com a enumeração de extremos das componentes. Também são comparadas as quantidades de classes de extremidades no quociente.

## Critério

A etapa exige correspondência bijetiva dos segmentos, transporte coerente dos slots e igualdade exata dos registros (segmento, slot, classe toroidal), incluindo multiplicidades. Não se usa tolerância numérica.

## Limites

A auditoria cobre apenas a enumeração finita herdada de AH.583 e as componentes de suporte consideradas em AH.610. Ela não estabelece invariância de links topológicos completos, nem demonstra colagem global de faces, maximalidade global de arestas ou completude CW.

## Classificação

**Verificado computacionalmente, condicionado à CI:** invariância afim dos registros finitos de extremidade e de suas multiplicidades.  
**Em aberto:** links locais completos e estrutura global de colagem.

## Próximo passo

AH.613-C15: auditar a consistência entre incidências de extremidade compartilhadas e a orientação local dos germes, distinguindo continuação, sobreposição e incidência transversal.
