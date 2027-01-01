# AH.7.585-C15 — classes toroidais dos extremos

**Data:** 01/01/2027

## Construção

A colagem das faces opostas do cubo é inicialmente tratada no nível dos pontos extremos. Para cada extremo racional \(p\in[0,1]^4\), calcula-se seu representante canônico \(p\bmod\mathbb Z^4\). Os extremos que diferem por um vetor inteiro pertencem à mesma classe toroidal.

O verificador compara o conjunto de classes obtido com os vértices exatos do arranjo de AH.581, exige que todos esses vértices apareçam como extremos de segmentos enumerados e testa a invariância do conjunto sob \(f(x)=Hx+a/2\). Também verifica \(f^2(p)=p\) módulo \(\mathbb Z^4\) em todos os extremos enumerados.

## Resultado pretendido e critério de aprovação

A CI reportará, para cada modelo, o número de segmentos no cubo, o número de extremos distintos no cubo, o número de classes de extremos no toro e quantas dessas classes possuem representante na fronteira do cubo. Os números só serão considerados resultados homologados após a execução bem-sucedida da CI.

## Limite

Esta etapa cola classes de pontos extremos, não segmentos. Em particular, ela não funde automaticamente dois segmentos colineares que se encontram em faces opostas do cubo. Não fornece uma contagem de arestas toroidais, uma estrutura CW regular, um poset completo de faces ou um complexo de cadeias.

## Próxima etapa

AH.586: estudar a adjacência dos segmentos sob a colagem, determinar quando dois pedaços de cubo representam uma única aresta toroidal e quando a junção é um vértice genuíno do arranjo.
