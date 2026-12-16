# Etapa 583-CN — componentes conexas do grafo bipartido de incidência

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49714713271; artefato conferido.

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

## 5. Execução e correção de hipótese

A primeira execução (`49714633118`) falhou porque o script assumia incorretamente que não haveria linhas escalares isoladas. O log apontou a asserção. A implementação foi corrigida para contar e reportar linhas isoladas, sem descartá-las nem confundi-las com colunas isoladas.

A segunda execução, `49714713271`, foi aprovada. O artefato `16961153756` foi baixado e inspecionado. Resultado:
- **647.441 componentes** no grafo bipartido completo;
- **606.732 componentes unitários**: 602.382 linhas sem coeficientes não nulos e 4.350 colunas sem incidência;
- **40.709 componentes não triviais**;
- quatro maiores blocos com 109.231, 102.743, 76.763 e 50.783 vértices.

Os quatro maiores blocos são:
| Vértices | Linhas | Colunas | Arestas |
|---:|---:|---:|---:|
| 109.231 | 59.950 | 49.281 | 240.468 |
| 102.743 | 60.873 | 41.870 | 240.668 |
| 76.763 | 44.548 | 32.215 | 183.524 |
| 50.783 | 28.223 | 22.560 | 126.380 |

Há também 35 componentes em cada uma das oito classes de tamanho 1.231, 1.987, 2.131, 2.743, 2.848, 3.211, 4.173 e 4.291 vértices.

## 6. Interpretação

A matriz contém um número muito grande de linhas vazias: 602.382 das 1.629.156 linhas escalares não possuem coeficientes não nulos. Elas são componentes unitários do grafo e não contribuem para o posto. Isso explica por que a contagem de linhas dependentes na eliminação anterior (331.470) não coincide com o total de linhas menos o posto: as linhas vazias foram excluídas dessa contagem de dependências durante a redução.

A parte não trivial divide-se em 40.709 blocos independentes no padrão de incidência. O déficit algébrico de 56.514 ainda não foi distribuído por bloco; isso exige cálculo que considere os coeficientes em F5, não apenas o grafo.

O certificado está em `certificados/borromean_stage583cn_componentes_grafo_bipartido_f5.json`.
