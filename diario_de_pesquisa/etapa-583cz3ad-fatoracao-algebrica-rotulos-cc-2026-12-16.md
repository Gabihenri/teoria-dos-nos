# Etapa 583-CZ.3-AD — fatoração algébrica dos rótulos a partir das equações CC

**Data:** 16/12/2026  
**Estado:** derivação algébrica exata; ainda sem teorema de positividade para o caráter quadrático.

## 1. Motivação

O contraexemplo de um ciclo bipartido isolado com sete rótulos 1 e um rótulo 2 mostra que C8_{1,4} ≥ C8_{2,3} não vale para grafos bipartidos rotulados arbitrários. A questão correta passa a ser se os rótulos da matriz de incidência das equações 583-CC têm uma origem algébrica adicional que restrinja seus produtos ao longo dos ciclos.

## 2. Origem dos coeficientes

A etapa 583-CC exporta, para cada operador G em {X,Y}, as equações escalares provenientes de

\[ G[T,S]+\sum_U G[T,U]N[U,S]-\sum_U N[T,U]G[U,S]=0 \quad\text{sobre }\mathbb F_5. \]

Considere uma incógnita escalar n_{a,b}=N[A,B]_{a,b}, pertencente ao bloco N[A,B], e uma linha escalar da equação do bloco (T,S), com coordenadas de saída (t,s). A contribuição de G[T,U]N[U,S] só pode ocorrer quando U=A, S=B e s=b; seu coeficiente é G[T,A]_{t,a}. A contribuição de -N[T,U]G[U,S] só pode ocorrer quando T=A, U=B e t=a; seu coeficiente é -G[B,S]_{b,s}.

Portanto, o coeficiente completo é exatamente

\[ L_{(T,S,t,s),(A,B,a,b)} = \mathbf 1_{S=B}\mathbf 1_{s=b}G[T,A]_{t,a} - \mathbf 1_{T=A}\mathbf 1_{t=a}G[B,S]_{b,s}. \]

As condições de admissibilidade dos blocos e a exclusão das posições permitidas para cada operador restringem quais linhas e colunas efetivamente aparecem no sistema exportado.

## 3. Consequência para o grafo bipartido rotulado

Cada aresta do grafo de incidência 583-CC representa um coeficiente não nulo dessa expressão em F5. Assim, seu rótulo não é um parâmetro livre atribuído independentemente: é uma entrada de bloco de X ou Y, seu negativo, ou a soma de até duas contribuições quando ambas as condições indicadoras se verificam.

Isso identifica uma estrutura de proveniência que não está presente no contraexemplo de rótulos arbitrários. Os rótulos são acoplados pela mesma família de matrizes X,Y, pelas células de filtragem e pelos índices de coordenadas. Essa observação é uma restrição estrutural real, mas ainda não implica uma identidade de produtos ao longo de ciclos nem uma desigualdade de caráter quadrático.

## 4. O que ainda precisa ser demonstrado

A próxima auditoria deve reconstruir, para cada aresta selecionada num ciclo C8, sua proveniência como termo esquerdo, termo direito ou soma dos dois, e verificar se a incidência de coordenadas força cancelamentos ou emparelhamentos entre holonomias quadráticas opostas.

Não se pode concluir, a partir da fórmula local isolada, que o produto de rótulos de todo C8 seja quadrado. Também não se pode afirmar que a positividade observada decorra da origem CC sem uma prova global ou um certificado computacional que cubra a classe pretendida.

## 5. Fonte e reprodutibilidade

- Manifesto 583-CC: equação exportada sobre F5, 1.629.156 linhas escalares e 791.676 colunas compartilhadas.
- Arquivo de entrada borromean_stage583cc_sparse_equations_f5.jsonl.gz, SHA-256 comprimido d067c3ee8067f671390cc287c6ea7bba95c0c43a8447356a26f772500640a426; SHA-256 do fluxo descompactado ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215.
- A equação e a ordenação das linhas foram conferidas no manifesto e no exportador 583-CC.
- A reprodução independente AC 49770146782 ainda estava em execução na última consulta; nenhum resultado dessa execução é presumido aqui.

**Conclusão:** a pesquisa sai do espaço de grafos rotulados arbitrários e volta à origem matricial dos coeficientes. O próximo passo é certificar a proveniência termo a termo das arestas dos ciclos, sem antecipar uma conclusão de positividade.