# AH.7.621-C15 — certificados exatos de incidência das componentes finitas

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente, CI 53073636554 (success), no escopo finito declarado.

## Pergunta

É possível certificar, com dados racionais exatos, a atribuição de cada intervalo a uma única componente e a realização dos extremos de cada componente por intervalos testemunhos?

## Construção

Para cada classe de suporte, os intervalos são alinhados à primeira âncora por translações inteiras e projetados na coordenada racional da direção canônica. O verificador constrói a união maximal finita e certifica:

1. cada intervalo pertence a exatamente uma componente;
2. cada componente possui pelo menos um intervalo que realiza seu extremo esquerdo;
3. cada componente possui pelo menos um intervalo que realiza seu extremo direito;
4. componentes consecutivas são separadas por lacuna estritamente positiva;
5. o número de lacunas é exatamente o número de componentes menos um em cada classe não vazia.

## Relação com etapas anteriores

AH.611 examinou testemunhos de extremidade; AH.615 comparou grafo de contato e união de intervalos. Esta etapa organiza os certificados de atribuição e de fronteira em uma auditoria conjunta por classe, sem alegar equivalência topológica global nem completude da enumeração.

## Classificação

**Em verificação computacional:** certificados racionais de incidência para as famílias finitas enumeradas.  
**Em aberto:** completude geométrica global e interpretação como estrutura CW/link completo no quociente.
