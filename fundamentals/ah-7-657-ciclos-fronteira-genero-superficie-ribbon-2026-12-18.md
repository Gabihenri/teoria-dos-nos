# AH.7.657 — ciclos de fronteira e gênero da superfície ribbon

**Data:** 18/12/2026  
**Branch:** \`main\`

## Pergunta

Até que ponto o sistema de rotações de uma transcrição de tangle determina uma superfície planar? A resposta exige distinguir o gênero da superfície ribbon associada ao mapa da existência de um embedding no disco com uma ordem de fronteira prescrita.

## Construção combinatória

Considere o conjunto \(D\) dos darts, isto é, as extremidades de arcos. Cada arco fornece uma involução sem pontos fixos \(\alpha\), que troca seus dois darts. O sistema de rotações fornece uma permutação \(\sigma\):

- em cada crossing, \(\sigma\) é o ciclo de comprimento quatro dado pela ordem cíclica local;
- em cada porto, \(\sigma\) fixa o único dart incidente.

A permutação
\[
\varphi=\sigma\circ\alpha
\]
decompõe-se em ciclos. Esses ciclos são as componentes de fronteira da superfície ribbon obtida ao engrossar o grafo com o sistema de rotações. Denotamos seu número por \(b\).

Sejam \(V\) o número de vértices do grafo (crossings mais portos), \(E\) o número de arcos e \(c\) o número de componentes conexas. A superfície ribbon retrai-se por deformação ao grafo, logo
\[
\chi=V-E.
\]
Para uma superfície orientável compacta com \(c\) componentes, gênero total \(g\) e \(b\) componentes de fronteira,
\[
\chi=2c-2g-b.
\]
Portanto,
\[
\boxed{g=\frac{2c-b-(V-E)}{2}}.
\]

## Implementação

Foi adicionada a função \`ribbon_surface_invariants(tangle)\` em \`scripts/verify_oriented_tangle_transcription.py\`. Ela:
1. constrói \(\sigma\) a partir das rotações locais e dos portos;
2. constrói \(\alpha\) a partir dos pares de extremidades de cada arco;
3. conta os ciclos de \(\varphi=\sigma\circ\alpha\);
4. calcula \(V,E,c,\chi,g\);
5. rejeita resultados incompatíveis com um gênero inteiro não negativo.

A função retorna \`vertices\`, \`edges\`, \`boundary_cycles\`, \`components\`, \`euler_characteristic\` e \`genus\`.

## Testes

- O tangle sintético em forma de árvore tem \(V=5\), \(E=4\), \(c=1\), \(b=1\), \(\chi=1\) e \(g=0\).
- Foi construída uma componente fechada com grafo subjacente \(K_5\), anexada como componente disjunta à fixture de fronteira. A rotação testada produz \(V=10\), \(E=14\), \(c=2\), \(b=4\), \(\chi=-4\) e \(g=2\). Isso confirma que o verificador distingue uma superfície ribbon de gênero positivo de uma superfície de gênero zero.
- Um teste adicional confirma que isomorfismos combinatórios reconhecidos preservam os invariantes calculados.

## Interpretação e limites

**Resultado certificado:** o gênero da superfície ribbon determinada pelo sistema de rotações pode ser calculado diretamente da transcrição. Se \(g>0\), essa rotação não pode ser realizada em uma superfície planar preservando o sistema de rotações.

**Não se conclui:** \(g=0\) não basta para certificar um embedding no disco com os quatro portos na ordem cíclica prescrita. Nesta representação, a ordem de fronteira está armazenada como dado marcado, mas não foi incorporada como uma rotação de uma face exterior ou como uma colagem explícita com a circunferência do disco. O cálculo de \(\varphi\) mede as componentes da fronteira da vizinhança ribbon do grafo, não identifica automaticamente qual delas deve corresponder à fronteira externa do disco.

Assim, permanecem distintos:
1. isomorfismo dos dados combinatórios orientados (AH.7.656);
2. gênero da superfície ribbon associada (esta etapa);
3. embedding no disco relativo à ordem dos portos;
4. isotopia relativa à fronteira e equivalência por movimentos de Reidemeister.

A próxima etapa deverá construir explicitamente a estrutura de fronteira externa — por exemplo, por uma colagem marcada dos portos à circunferência — e testar um critério necessário e suficiente para a realização no disco. Não declarar planaridade relativa apenas com base em \(g=0\).

## CI

- Transcrição orientada **#33**, execução \`50205444099\`, job \`154836686816\`: **26 testes aprovados** (\`Ran 26 tests\`, \`OK\`).
- Planarity **#13**, execução \`50205416448\`, job \`154836593954\`: **5 testes aprovados** (\`Ran 5 tests\`, \`OK\`).

G2 permanece sem homologação geométrica independente.
