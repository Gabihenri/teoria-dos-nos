# AH.7.462 — faces e critério de planaridade por sistemas de rotação

## Objetivo
Dado um grafo finito com sistema de rotação orientável, construir os passeios de face e verificar se o embedding celular induzido está na esfera. Esta etapa verifica um sistema combinatório fornecido; não certifica que ele foi transcrito corretamente de uma figura.

## Convenção
Para cada vértice, sigma envia cada dart ao seguinte na ordem cíclica local. alpha troca os dois darts da mesma aresta. Fixamos phi = sigma o alpha. Cada órbita de phi é um passeio de face (equivalentemente, um ciclo de fronteira do espessamento ribbon).

Para cada componente conexa:
- V: vértices;
- E: arestas;
- F: órbitas de phi;
- chi = V - E + F;
- g = (2 - chi)/2.

O sistema define um embedding celular em uma superfície orientável fechada após tampar cada ciclo de fronteira com um disco. O componente é planar exatamente quando g=0, equivalentemente V-E+F=2. Para componentes desconexas, o teste é aplicado separadamente.

## O que o certificado garante
Se a entrada descreve corretamente o grafo e a ordem cíclica, o algoritmo calcula as faces do embedding determinado por essa rotação e decide se a superfície fechada associada é a esfera. Não decide se o embedding corresponde ao desenho fonte, não resolve equivalência de diagramas e não prova isotopia de tangles.

## Fixtures sintéticas
Aresta, ciclo triangular, theta planar, K4 planar e uma roseta ribbon de gênero um. A roseta é controle negativo: sistema de rotação válido, mas não planar. Todas as fixtures são sintéticas, sem relação de transcrição com G2.
