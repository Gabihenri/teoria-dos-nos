# Etapa 583-CN — componentes conexas do grafo bipartido de incidência

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; CI pendente.

## 1. Pergunta

A diferença de 56.514 entre o posto estrutural (751.818) e o posto algébrico sobre F5 (695.304) pode estar concentrada em alguns blocos ou distribuída pelo sistema? Antes de calcular postos locais, decompomos o grafo bipartido original em componentes conexas.

## 2. Método

- Vértices à esquerda: 1.629.156 linhas escalares.
- Vértices à direita: 791.676 colunas globais.
- Arestas: 2.984.225 coeficientes não nulos.
- Uma aresta une uma linha à coluna que aparece com coeficiente não nulo.
- Componentes calculadas por `scipy.sparse.csgraph.connected_components`, em grafo não direcionado.
- A identidade do arquivo de equações é validada pelo SHA-256 do manifesto.

A decomposição em componentes corresponde a uma permutação simultânea de linhas e colunas que torna a matriz em blocos retangulares independentes, com zeros fora dos blocos.

## 3. Verificações

O script exige que:
- a soma das arestas por componente seja 2.984.225;
- todos os vértices estejam classificados;
- existam exatamente 4.350 componentes de coluna isolada;
- não existam linhas isoladas.

## 4. Limites

Componentes independentes no padrão de incidência permitem decompor a análise algébrica por blocos. Contudo, tamanhos e números de arestas não determinam os postos sobre F5. O próximo passo, após homologar a decomposição, será calcular postos exatos por componentes ou classes de componentes, verificando a soma contra 695.304.

Não se atribui ainda a diferença de 56.514 a qualquer componente particular, nem se conclui conjugação não linear.
