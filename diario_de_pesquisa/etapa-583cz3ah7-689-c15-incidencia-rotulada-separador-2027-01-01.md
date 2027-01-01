# AH.7.689-C15 — incidência rotulada do separador

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**CI:** [53101959265](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101959265)

## Objetivo
Registrar, sem reduzir a análise a contagens, a lista exata de vizinhos na componente residual maior associada a cada vértice do separador mínimo.

## Resultados certificados
A CI confirmou as três linhas rotuladas de incidência em cada grafo. No transportado, cada vértice do separador possui seis vizinhos na componente maior, totalizando 18 incidências; os graus internos do separador são [1,1,0], cuja soma é 2. No padrão, as incidências com a componente maior são [10,12,16], totalizando 38; cada vértice do separador tem grau interno 2, com soma 6. O verificador registrou explicitamente os rótulos exatos dos vizinhos e verificou as identidades de grau e os valores esperados.

## Limites
O resultado distingue as interfaces rotuladas dos dois grafos finitos. Não demonstra equivalência nem inequivalência topológica e não resolve a classe de Whitehead.

## Próxima etapa
AH.7.690-C15: comparar as interseções par a par entre os conjuntos de vizinhos da componente maior associados aos vértices do separador.
