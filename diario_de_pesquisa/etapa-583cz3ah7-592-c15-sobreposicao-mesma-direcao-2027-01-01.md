# AH.7.592-C15 — auditoria de sobreposição na mesma direção

**Data:** 01/01/2027

## Construção

Para cada classe de extremo toroidal, são comparados pares de germes exteriores com a mesma direção inteira primitiva \(d\). Os pontos levantados diferem por uma translação inteira, verificada coordenada a coordenada. Depois de alinhar os pontos-base, os intervalos unilaterais são \((0,L)\) e \((0,M)\), com \(L,M\in\mathbb Q_{>0}\).

O verificador classifica exatamente os casos de comprimentos iguais e de inclusão estrita de um intervalo no outro, e testa a invariância do conjunto de pares (classe, direção) pela involução afim.

## Interpretação

Dois germes com a mesma classe-base e a mesma direção compartilham um intervalo inicial após alinhamento. Isso constitui candidato a sobreposição local. Comprimentos iguais sugerem coincidência local dos intervalos; comprimentos diferentes indicam inclusão de um no outro.

## Limites

A coincidência local não prova que os segmentos globais sejam o mesmo segmento: podem existir levantamentos distintos, outras incidências interiores ou continuações diferentes. A classificação não autoriza remover duplicatas nem fundir arestas sem verificar a reta completa e o restante do arranjo.

## Próximo passo

AH.593: comparar os suportes afins das retas levantadas e os intervalos completos, para distinguir duplicação exata de sobreposição parcial.
