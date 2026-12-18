# AH.7.466 — isomorfismo de mapas combinatórios orientados

## Definição
Um mapa combinatório orientado finito é codificado por:
- conjunto finito de darts (D);
- involução sem pontos fixos α, que emparelha os dois darts de cada aresta;
- permutação σ, cujos ciclos registram a ordem cíclica orientada dos darts em cada vértice;
- marcações de fronteira, dadas por uma lista cíclica de pares (porto, dart);
- um dart pertencente à face externa.

Adotamos explicitamente φ=σ∘α. Os ciclos de φ são as faces segundo esta convenção. O conjunto de faces é derivado, não inserido independentemente.

## Isomorfismo marcado
Dois mapas são isomorfos se existe uma bijeção (f:D_1\to D_2) que satisfaz:
1. (f(\alpha_1(d))=\alpha_2(f(d)));
2. (f(\sigma_1(d))=\sigma_2(f(d)));
3. preserva os rótulos de porto e sua ordem cíclica orientada, módulo rotação;
4. leva o dart marcado da face externa a um dart da mesma face externa no segundo mapa.

A preservação de α e σ implica a preservação de φ e, portanto, das faces e incidências de fronteira derivadas.

## Alcance
Para mapas combinatórios finitos codificados corretamente, esse isomorfismo preserva a estrutura de vértices, arestas, faces e orientação cíclica. O verificador usa busca exaustiva de bijeções, apropriada apenas a instâncias pequenas de auditoria; não é um algoritmo escalável.

A codificação ainda depende de uma transcrição correta. Não demonstra que um diagrama raster representa o mapa, nem por si só prova isotopia de uma família de diagramas. A relação entre o mapa de um patch com fronteira e a superfície física/disco deve ser estabelecida por hipóteses de regularidade e pela identificação correta dos darts de fronteira.

Todas as fixtures são sintéticas.
