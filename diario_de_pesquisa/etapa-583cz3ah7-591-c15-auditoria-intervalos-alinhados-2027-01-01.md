# AH.7.591-C15 — auditoria dos intervalos após alinhamento

**Data:** 01/01/2027

## Construção

Cada segmento levantado fornece, em cada extremo, um germe exterior com direção inteira primitiva \(d\) e comprimento racional positivo \(L\), medido no parâmetro da reta \(p+t d\). Para pares de germes opostos na mesma classe toroidal, a etapa AH.590 garante que os pontos-base diferem por uma translação inteira.

Após alinhar os pontos-base, os intervalos locais ficam em lados opostos: \((-M,0)\) e \((0,L)\), com \(L,M>0\). O verificador confirma exatamente a positividade e registra também pares de germes na mesma direção, que são candidatos a sobreposição e não devem ser concatenados automaticamente.

## Resultado lógico

Para cada par oposto testado, os dois intervalos unilaterais encontram-se no ponto-base alinhado e seus interiores não se sobrepõem localmente. Isso é uma verificação de adjacência local, não uma prova de que a união seja uma única aresta maximal do arranjo.

## Limites

Não se verificam todas as identificações de faces do cubo, nem se excluem sobreposições globais de segmentos em outras partes do toro. A enumeração de segmentos herdada de AH.583 continua sendo a base do teste. Não se afirma construção do poset CW ou do complexo de cadeias.

## Próximo passo

AH.592: auditar pares na mesma direção, sobreposições e cobertura de intervalos, antes de propor qualquer fusão maximal.
