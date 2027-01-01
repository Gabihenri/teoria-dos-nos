# AH.7.610-C15 — maximalidade das componentes de união de intervalos

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI específica.

## Objetivo

Auditar a maximalidade das componentes conexas produzidas pelas uniões de intervalos racionais em cada classe de suportes traduzidos, sem confundir maximalidade relativa à família finita enumerada com maximalidade global de arestas no toro.

## Método

A construção reutiliza as classes de suporte e os alinhamentos por translações inteiras das etapas AH.594–AH.596. Em cada classe, todos os intervalos são transportados para um representante comum da reta de suporte e unidos por um algoritmo exato sobre racionais.

Para cada componente resultante, o verificador exige:

1. todos os intervalos de entrada pertencem a exatamente uma componente;
2. os extremos inferior e superior da componente são testemunhados por extremos de intervalos de entrada;
3. componentes distintas são separadas por lacunas estritamente positivas;
4. intervalos que se tocam são unidos na mesma componente.

## Interpretação

Essas condições certificam que cada componente é maximal como subconjunto conexo da união finita de intervalos fornecida ao algoritmo. O certificado é relativo à enumeração de segmentos e às classes de suporte já definidas.

## Limites

- Não se demonstra que a enumeração finita contenha todos os segmentos ou arestas do quociente toroidal.
- Não se demonstra que uma componente de suporte seja uma aresta maximal do 1-esqueleto toroidal.
- A auditoria não resolve identificações de faces, incidências globais, nem a torção de Whitehead.
- A invariância afim das uniões de intervalos é tratada separadamente na AH.598; esta etapa não repete essa demonstração.

## Classificação

**Verificado computacionalmente, condicionado à CI:** maximalidade das componentes conexas da união finita de intervalos racionais enumerados e existência de testemunhos exatos para seus extremos.  
**Em aberto:** completude global da enumeração e maximalidade de arestas no quociente toroidal.

## Próximo passo

AH.611-C15: auditar a compatibilidade das extremidades das componentes com as classes de vértices e as incidências de fronteira, sem inferir uma estrutura CW completa.
