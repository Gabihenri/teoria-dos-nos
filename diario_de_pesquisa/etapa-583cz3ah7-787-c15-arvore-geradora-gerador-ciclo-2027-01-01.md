# AH.7.787-C15 — árvore geradora e aresta fundamental do ciclo

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53131956988`; job `verify`, etapa `Verify spanning tree cycle generator`, sucesso). A primeira execução revelou que a estrutura union-find era reinicializada a cada aresta; o estado foi tornado persistente e a execução seguinte passou.

No grafo quociente de Bass–Serre de AH.786 há seis vértices
e seis arestas. Uma árvore geradora contém cinco arestas;
a única aresta restante é a corda que fecha o ciclo. Logo o
grupo fundamental do grafo é livre de posto um.

A escolha determinística de árvore geradora fixa um representante
do gerador de N≅Z. A troca da orientação substitui o gerador por
seu inverso; a troca de árvore/basepoint altera a descrição por
conjugação. Como N é cíclico, a conjugação interna não altera o
elemento, restando a ambiguidade de sinal.

O verificador enumera os cosets S4/A, S4/B e S4/V4, constrói
a incidência, seleciona uma árvore geradora por ordem determinística
e verifica que há exatamente uma aresta não pertencente à árvore.
Esta etapa fixa a posição combinatória do gerador, mas não calcula
ainda uma palavra reduzida em representantes específicos dos
fatores A e B nem sua imagem na extensão integral.

Verificador: `verificadores/ah7787_c15_spanning_tree_cycle_generator.py`.
