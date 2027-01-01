# AH.7.702-C15 — Quociente pelas classes de gêmeos verdadeiros

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** GitHub Actions 53109740797  
**Commit do ajuste do verificador:** 992a897d63f1aaffc6df5335c4ed975a71680973

## Objetivo
Construir o quociente do núcleo bipartido de incidência padrão após identificar as três classes de vértices do lado L com vizinhanças idênticas.

## Resultado verificado
As classes são:
- C0: tamanho 4, adjacente a S0, S1 e S2;
- C1: tamanho 5, adjacente a S1 e S2;
- C2: tamanho 6, adjacente a S0 e S2.

Ao contrair cada classe em um único vértice, mantendo S0, S1 e S2, obtém-se um grafo bipartido com 6 vértices e 7 arestas. O perfil de graus é **[2, 2, 2, 2, 3, 3]**; os graus do lado separador são [2, 2, 3] e os graus dos três vértices de classe são [3, 2, 2].

## Correção metodológica
A primeira execução falhou porque a expectativa codificada para o perfil de graus continha apenas um vértice de grau 3. O próprio log mostrou dois vértices de grau 3. A expectativa foi corrigida e a execução subsequente passou. A mensagem textual final do script ainda conserva uma descrição antiga do perfil; o valor efetivamente impresso e assertado é [2, 2, 2, 2, 3, 3]. Essa inconsistência textual deve ser saneada no próximo ajuste.

## Limites
O resultado é uma propriedade combinatória do quociente finito do grafo de incidência. Não demonstra equivalência topológica, nem determina a classe de Whitehead.

## Próxima investigação
Determinar o grupo de automorfismos do quociente e classificar suas órbitas de vértices e arestas, mantendo as classes C0, C1 e C2 e o lado separador como estrutura bipartida rotulada.
