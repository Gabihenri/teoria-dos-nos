# AH.7.601 — incorporação planar sintética para R3

**Data:** 17/12/2026  
**Escopo:** fixture abstrata de mapa planar com três crossings e seis portos.  
**Status:** arquivos publicados; execução local/CI não confirmada. Não é transcrição de G2.

## 1. Modelo combinatório

Foi criado `scripts/verify_r3_planar_embedding.py`. A representação usa:
- três vértices de crossing, cada um de grau quatro;
- seis vértices de porto, cada um de grau um;
- nove arestas, totalizando dezoito darts;
- rotação cíclica em cada vértice;
- pareamento de darts para formar arestas;
- rótulo de strand em cada dart;
- identidade, strand e orientação de cada porto.

Em cada vértice de crossing, os darts opostos devem pertencer à mesma strand e as duas strands incidentes devem ser distintas. As três combinações AB, AC e BC devem ocorrer uma única vez.

O verificador constrói as permutações de vértices/arestas, calcula as faces, exige conectividade e a característica de Euler (V-E+F=2), e exige que os seis darts de porto pertençam a uma face comum. A ordem cíclica induzida pelos portos nessa face é comparada entre os estados, até rotação cíclica.

## 2. Fixture sintética

Foi adicionada em `tests/test_verify_r3_planar_embedding.py` uma fixture com:
- crossings (v_{AB},v_{AC},v_{BC});
- uma aresta interna de cada strand entre os dois crossings em que ela incide;
- seis arestas externas ligando os crossings aos portos;
- incidências crossing–porto trocadas entre before e after, mantendo os seis portos identificados;
- rotação escolhida de modo que o mapa seja planar e os seis portos estejam na face de fronteira comum.

A fixture inclui testes para aceitação da configuração sintética, rejeição de uma rotação que perde a face comum dos portos, rótulo de strand incompatível numa aresta e ausência de alteração da incidência crossing–porto.

## 3. O que foi efetivamente verificado pelo código

O código implementa verificações de consistência de uma rotação combinatória fornecida. A fixture foi construída para satisfazer o modelo descrito. Entretanto, não se declara execução dos testes nem homologação de CI nesta etapa.

O modelo ainda não contém uma codificação geométrica por coordenadas ou um filme isotópico contínuo. A característica de Euler e a face comum verificam a incorporação combinatória representada; não demonstram que a figura do artigo tenha essa rotação, nem que os discos locais desenhados pelos autores estejam livres de outros arcos.

## 4. Limites remanescentes

1. Os sinais de crossing são entradas declaradas e não são recalculados a partir de vetores tangentes e da convenção orientada da fonte.
2. A ordem de altura é declarada; o código não a infere da figura.
3. A correspondência dos crossings é feita pelos vértices identificados e pelas strands incidentes; a figura original ainda não foi transcrita independentemente.
4. A igualdade da ordem dos portos na face comum é necessária para a fixture, mas não substitui a prova de que a isotopia ocorre dentro de um disco com fronteira fixa.
5. A fixture não é evidência de que os movimentos R3 extremos de G2 sejam válidos.

## 5. Próxima etapa

AH.7.602 deve auditar a própria fixture contra a semântica de um movimento R3: construir uma descrição geométrica explícita ou um filme local de três strands, derivar a rotação antes/depois em vez de escolhê-la por conveniência, e verificar que as incidências e os portos realmente correspondem ao movimento. Se a construção não puder ser demonstrada, rebaixar a fixture para exemplo de mapa planar com dados compatíveis, não chamá-la de realização de R3.
