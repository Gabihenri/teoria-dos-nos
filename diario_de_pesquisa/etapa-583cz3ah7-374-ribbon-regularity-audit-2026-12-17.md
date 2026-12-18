# Etapa 583-CZ.3-AH.7.374 — auditoria de regularidade das patches ribbon

**Data:** 17/12/2026  
**Branch:** `research/ah7-374-ribbon-regularity-audit`.

## Questão

Uma rotação ribbon ((D,\alpha,\sigma)) determina um grafo ribbon espessado e seus ciclos de fronteira. Isso não fornece automaticamente uma cellulação regular bidimensional da superfície. Esta etapa audita separadamente o grafo-espinha e os CW-círculos de fronteira.

## Critérios exatos

1. O grafo-espinha é um CW complexo regular de dimensão 1 se, e somente se, nenhuma aresta é um laço: a aderência de cada 1-célula deve ser homeomorfa a um intervalo.
2. Uma fronteira circular subdividida em (k) arestas possui estrutura CW regular quando (k\geq 2). Para (k=1), a única 1-célula tem os dois extremos identificados e sua aderência não é um intervalo.
3. A rotação ribbon isolada não especifica 2-células nem seus mapas de colagem. Portanto, esta auditoria não certifica regularidade de uma cellulação completa da superfície nem uma realização PL.

## Resultados dos exemplos

- **Disco ribbon:** duas classes de vértices ligadas por uma aresta; grafo-espinha regular. Sua fronteira tem dois lados e é um CW-círculo regular.
- **Anel ribbon:** uma classe de vértice e uma aresta em laço; o grafo-espinha não é regular como CW de dimensão 1. Os dois ciclos de fronteira têm comprimento 1 e suas estruturas CW de um único lado também não são regulares.
- A superfície espessada continua sendo um anel orientável de gênero zero. A falha é da representação celular específica, não da superfície.

## Consequência metodológica

Não devemos alimentar automaticamente AH.7.370/AH.7.373 com toda saída ribbon como se fosse uma cellulação regular. É necessário:
- manter os dados ribbon como objeto combinatório primário;
- subdividir/refinar as fronteiras quando isso corrige apenas a estrutura CW de fronteira;
- tratar laços do grafo-espinha por uma decomposição celular apropriada, sem apagar a incidência original;
- construir explicitamente 2-células ou uma triangulação antes de afirmar regularidade PL da superfície.

**CI homologada:** execução GitHub Actions `50188710851` concluída com sucesso; verificador principal aprovado e 8 testes passaram em 0,14 s. A homologação cobre apenas o grafo-espinha e os CW-círculos de fronteira; não certifica 2-células nem uma realização PL.
