# AH.7.620-C15 — independência da ordem na saturação finita

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073537241 (success).

## Objetivo

Complementar a monotonicidade de AH.619 verificando se a partição final da união finita depende da ordem em que os intervalos são inseridos.

## Método

Para cada classe de suporte alinhada a uma âncora fixa, o verificador processa seis ordenações determinísticas:
- ordem original da enumeração;
- ordem inversa;
- segmentos mais curtos primeiro;
- segmentos mais longos primeiro;
- extremos esquerdos crescentes;
- extremos direitos crescentes.

Em cada ordenação, a união é recalculada após cada inserção. No estado final, comparam-se:
- blocos de segmentos pertencentes às componentes;
- comprimentos das componentes;
- multiconjunto dos comprimentos das lacunas.

## Critério

A assinatura final deve coincidir em todas as ordenações. Os estados intermediários podem diferir; a igualdade exigida é a da união final da mesma família finita.

## Limites

O teste verifica seis ordens determinísticas da família já enumerada. Não prova que essa família inclua todos os segmentos geométricos possíveis, nem certifica saturação global contra segmentos ainda não enumerados. Portanto, independência da ordem não equivale a completude geométrica.

## Classificação

**Verificado computacionalmente, condicionado à CI:** independência da ordem de inserção para a partição final da família finita testada.  
**Em aberto:** critério geométrico independente para provar completude/saturação global.
