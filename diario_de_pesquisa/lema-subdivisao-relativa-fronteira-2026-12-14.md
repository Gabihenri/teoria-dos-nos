# Lema de subdivisão relativa à fronteira — 14/12/2026

## Resultado

Provamos que um grafo PL finito em posição geral dentro de um triângulo admite uma subdivisão finita relativa à fronteira cujas peças isolam:
1. um cruzamento duplo;
2. um vértice ordinário;
3. um trecho simples de aresta;
4. região vazia.

## Ideia da prova

O conjunto de vértices e cruzamentos é finito. Escolhem-se discos PL pequenos, disjuntos, em torno desses pontos. Removidos os interiores, os trechos restantes do grafo são arcos PL compactos disjuntos. Escolhem-se faixas PL estreitas e disjuntas em torno desses arcos. Triangulam-se discos e faixas; a região complementar é livre do grafo e também admite triangulação. Refinam-se arestas comuns para obter compatibilidade e incluem-se na subdivisão da fronteira todos os pontos de encontro com o grafo.

## Hipóteses essenciais

- Grafo PL finito.
- Cruzamentos apenas duplos e transversais.
- Sem sobreposição de arestas.
- Interseções com a fronteira finitas e transversais.
- Vértices interiores afastados da fronteira.

## Limite lógico

O lema fecha a existência da subdivisão geométrica e a exaustividade dos quatro tipos. Não prova a redução de cada peça, relativa à fronteira, a RI/RII/RIII ou isotopia planar. Permanecem o controle de altura, a extensão dos modelos às bordas e a compatibilidade temporal dos movimentos em peças adjacentes.

## Próximo problema

Provar o lema de redução local relativo à fronteira, começando pela faixa de um ramo simples (Tipo III), onde não há vértice nem cruzamento interior.


## Precisão da construção das peças singulares

As vizinhanças de cruzamentos e vértices são mantidas como peças triangulares singulares, não trianguladas em células menores. A fronteira de cada peça de cruzamento é escolhida para que os dois ramos a atravessem, com quatro pontos de entrada/saída; a peça de vértice contém somente o vértice e os dois trechos incidentes. As faixas em torno dos arcos regulares, ao contrário, são subdivididas em triângulos pequenos com um único trecho simples. Essa distinção evita que a triangulação destrua a configuração singular que deve ser isolada.
