# Etapa 583-CZ.3-AC — invariância de C8 sob isomorfismo rotulado

**Data:** 16/12/2026  
**Estado:** lema matemático demonstrado; censo computacional por classe em CI.

## Pergunta

As duas coordenadas do par
\[
\bigl(C_{8,\{1,4\}}(G),C_{8,\{2,3\}}(G)\bigr)
\]
são invariantes das classes de isomorfismo exato dos componentes bipartidos rotulados em \(\mathbb F_5\)?

## Lema de invariância

Sejam \(G\) e \(H\) grafos bipartidos cujos vértices mantêm os lados (linha/coluna) e cujas arestas possuem rótulos em \(\mathbb F_5^*\). Suponha que
\[
\varphi:G\longrightarrow H
\]
seja um isomorfismo que preserva os lados bipartidos e o rótulo de cada aresta. Então qualquer contagem de ciclos simples de comprimento oito que classifique cada ciclo por uma função do produto dos rótulos de suas oito arestas é preservada por \(\varphi\). Em particular, são preservadas separadamente as classes de produto \(\{1,4\}\) e \(\{2,3\}\).

### Demonstração

Um isomorfismo de grafos induz uma bijeção entre os ciclos simples de comprimento oito de \(G\) e os de \(H\): aplica-se \(\varphi\) aos oito vértices do ciclo. Injetividade e sobrejetividade decorrem da existência de \(\varphi^{-1}\). A preservação de adjacência garante que a imagem continua sendo um ciclo simples de comprimento oito.

Como cada aresta mantém seu rótulo, o multiconjunto ordenado dos oito rótulos ao longo do ciclo é preservado, a menos de mudança do vértice inicial e de orientação. O produto em \(\mathbb F_5^*\) é comutativo, logo independe dessas escolhas. Portanto o produto do ciclo e sua classe em \(\{1,4\}\) ou \(\{2,3\}\) são preservados. A bijeção de ciclos restringe-se, assim, a bijeções entre as duas classes de produto, preservando suas cardinalidades. \(\square\)

### Correspondência com o algoritmo efetivamente auditado

A implementação não classifica ciclos por um produto abstrato de oito arestas sem estrutura adicional. Ela agrega pares de caminhos rotulados de comprimento três, ligados pelas duas arestas de conexão do quadrado de extremos. Para um par de caminhos, o rótulo de holonomia é calculado como
\[
h=k\,(e_{12}e_{21})^{-1}\pmod 5,
\]
em que \(k\) é o produto dos rótulos dos dois caminhos e \(e_{12},e_{21}\) são os rótulos das arestas de conexão. A seleção de caminhos e as correções por interseções removem coincidências de vértices/arestas que não pertencem à configuração simples pretendida.

Essa expressão é exatamente o produto orientado ao longo do ciclo de oito arestas formado pelos dois caminhos e pelas duas conexões (a orientação global pode inverter o produto, mas as classes \(\{1,4\}\) e \(\{2,3\}\) são fechadas por inversão em \(\mathbb F_5^*\)). Um isomorfismo que preserva lados e rótulos leva cada configuração válida a uma configuração válida, preserva \(h\), e possui inversa com a mesma propriedade. A multiplicidade de representação e a divisão final por quatro também são preservadas, pois a bijeção transporta a mesma configuração e suas representações.

Assim, o lema aplica-se à quantidade calculada pelo algoritmo, não apenas a uma contagem informal de ciclos. A auditoria direta de até 10.000 joins contra enumeração direta, implementada no código, continua sendo uma verificação computacional adicional da construção.

## Aplicação ao conjunto auditado

As Etapas 583-CU e 583-CV identificaram 26 classes exatas entre 40.709 componentes não triviais. O histograma de graus do lado-coluna distingue as 26 classes (26 assinaturas distintas). Portanto, para os 35.294 componentes que possuem os caminhos relevantes para a contagem C8, esse histograma é uma chave estrutural suficiente para agrupar os membros da mesma classe exata.

O lema acima implica, sem depender da execução numérica, que o par C8 deve ser constante em cada classe exata, desde que a definição implementada de C8 seja precisamente a contagem de ciclos simples rotulados descrita acima e que os isomorfismos de 583-CU preservem os rótulos e os lados bipartidos. A auditoria computacional AC foi preparada para verificar a implementação e detectar divergências operacionais.

## Teste computacional em andamento

- Script dedicado: `scripts/borromean_stage583czac_c8_structural_class_invariance.cpp`.
- Workflow: `.github/workflows/verify-stage583czac.yml`.
- Run: **49767682174**.
- Fonte de entrada: arquivo esparso auditado de 583-CC, SHA-256 `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- O workflow exige 26 assinaturas, uma única dupla C8 por assinatura, e cobertura de 35.294 componentes antes de publicar o artefato.

O resultado numérico permanece pendente até a conclusão e inspeção do certificado.

## Limites

O lema é uma propriedade combinatória dos grafos bipartidos com arestas rotuladas e da função de classificação dos ciclos. Não afirma que esses números sejam invariantes de isotopia do enlace de Borromeu, nem que os grafos sejam completos para classificar o sistema algébrico ou geométrico de origem.
