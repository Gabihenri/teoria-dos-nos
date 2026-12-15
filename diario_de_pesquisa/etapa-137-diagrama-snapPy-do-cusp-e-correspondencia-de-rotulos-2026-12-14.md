# Etapa 137 — Diagrama SnapPy do cusp e correspondência de rótulos — 14/12/2026

## 1. Nova fonte primária complementar

Foi localizada uma descrição independente e recente da triangulação padrão do complemento de \(4_1\):

S. Garoufalidis e T. Yu, “A quantum trace map for 3-manifolds”, *Advances in Mathematics* 486 (2026), 110735, §6.2, pp. 42–43, Figuras 17–18. DOI: https://doi.org/10.1016/j.aim.2025.110735

Os autores declaram usar a triangulação padrão do SnapPy, com assinatura de isometria
\[
\texttt{cPcbbbiht\_BaCB},
\]
composta de dois tetraedros \(T_0,T_1\) e quatro emparelhamentos de faces \(A,B,C,D\).

A Figura 17 representa cada tetraedro com vértices locais \(0,1,2,3\). A Figura 18 mostra o diagrama da triangulação do cusp após truncação. O triângulo próximo do vértice local \(i\) em \(T_j\) recebe o índice
\[
i+4j,\qquad i\in\{0,1,2,3\},\ j\in\{0,1\}.
\]
Portanto, os oito triângulos truncados recebem os índices 0 a 7.

## 2. Informação adicional que a fonte fornece

A Figura 17 marca com setas as arestas 01 e 13 em \(T_0\). O texto explica que essas marcações permitem continuar e determinar os demais emparelhamentos das arestas truncadas, de modo que os círculos \(A\) do modelo de superfície dual sejam montados corretamente.

A Figura 18 registra:
- a triangulação do toro cusp calculada pelo SnapPy;
- os oito triângulos truncados indexados de 0 a 7;
- a numeração das arestas para a construção posterior dos diagramas de lantern;
- os rótulos 1 e 2 nos vértices truncados, que indicam arestas de \(T\) correspondentes a setas simples ou duplas na Figura 17;
- curvas meridiana \(\mu\) e longitudinal \(\lambda\), sendo a longitude simplificada por duas torções em torno da meridiana.

O texto da fonte afirma explicitamente que os emparelhamentos de todas as arestas azuis também podem ser determinados por dados adicionais do SnapPy não exibidos na figura. Isso confirma que a figura publicada é uma representação geométrica útil, mas não uma tabela textual completa de todas as identificações.

## 3. O que pode ser transportado para Kang–Rubinstein

A triangulação SnapPy e a triangulação de Kang–Rubinstein têm o mesmo objeto topológico subjacente: o complemento do nó figura-oito, com dois tetraedros ideais e um toro cusp. A assinatura de isometria da triangulação SnapPy é explicitamente fornecida pelos autores.

Entretanto, não foi demonstrado ainda um isomorfismo simplicial marcado entre:
- os vértices globais \(1,\ldots,8\) de Kang–Rubinstein, para os quais \(h=(15)(26)(37)(48)\);
- os pares \((i,j)\) de vértices locais dos tetraedros \(T_j\) do SnapPy.

A equivalência topológica dos complementos não determina por si só esse isomorfismo marcado. Também não basta que ambas as figuras usem quatro rótulos de faces \(A,B,C,D\): a posição dos rótulos e a orientação das faces devem ser comparadas por uma bijeção explícita que preserve as colagens.

## 4. Consequência para a reconstrução celular

A fonte de 2026 fornece o diagrama do cusp e a indexação dos oito triângulos. Ela reduz substancialmente o problema de reconstrução, mas ainda não oferece, no texto visível, a lista das quatro aplicações de face com as imagens ordenadas dos vértices.

Para localizar os pontos fixos de \(h\), precisamos executar os passos seguintes:
1. recuperar os quatro emparelhamentos de faces da triangulação SnapPy "cPcbbbiht_BaCB", incluindo a permutação de vértices em cada face;
2. derivar as identificações dos lados e vértices dos oito triângulos do link;
3. reconstruir a ação da simetria \(h\) como automorfismo simplicial do cusp;
4. encontrar os pontos fixos da realização geométrica induzida, incluindo subdivisão baricêntrica se necessária;
5. identificar explicitamente a conjugação entre essa triangulação e a rotulagem \(1,\ldots,8\) de Kang–Rubinstein;
6. validar a ação de \(f^2\) nos quatro pontos fixos contra o modelo afim periférico da Etapa 133.

A ferramenta SnapPy fornece meios de carregar a triangulação por nome ou assinatura e de consultar dados da triangulação. A documentação confirma que a assinatura pode reconstruir uma triangulação combinatoriamente isomorfa e que o cusp é triangulado a partir dos tetraedros ideais. Isso é suficiente para especificar um experimento reprodutível, mas não substitui o registro dos resultados concretos da execução.

## 5. Limites e correções de precisão

- O número de triângulos truncados é oito, não doze: quatro por tetraedro.
- A contagem celular da Etapa 136, \((V,E,F)=(4,12,8)\), continua compatível com essa triangulação.
- Os números 0 a 11 que aparecem em partes da Figura 18 são rótulos de arestas do diagrama do cusp, não índices adicionais de triângulos.
- Não se deve confundir os rótulos locais \(0,1,2,3\) do SnapPy com os rótulos globais \(1,\ldots,8\) de Kang–Rubinstein.
- A simetria \(h\) de Kang–Rubinstein ainda não foi transportada para a triangulação SnapPy por uma conjugação simplicial explícita.

## 6. Resultado e classificação

- **Confirmado pela fonte de 2026:** triangulação padrão SnapPy de \(4_1\), assinatura "cPcbbbiht_BaCB", dois tetraedros e quatro emparelhamentos de faces \(A,B,C,D\).
- **Confirmado pela fonte:** os oito triângulos truncados são indexados por \(i+4j\).
- **Confirmado pela fonte:** as marcações das arestas 01 e 13 em \(T_0\) permitem continuar os emparelhamentos; dados adicionais SnapPy são usados para completar a construção.
- **Compatível:** a contagem de oito faces, doze arestas e quatro vértices do toro cusp da Etapa 136.
- **Não determinado:** a tabela completa de emparelhamentos ordenados recuperada computacionalmente.
- **Não determinado:** o isomorfismo simplicial marcado com a rotulagem de Kang–Rubinstein.
- **Não determinado:** os quatro pontos fixos de \(h\) no toro cusp e sua ação por \(f^2\).

## 7. Próximo passo

A Etapa 138 deve obter os dados efetivos da triangulação SnapPy (ou uma fonte equivalente que publique a tabela completa), registrar as quatro colagens de faces e gerar a tabela de identificações dos oito triângulos truncados. O resultado deverá ser validado pela característica de Euler e pela estrutura periférica meridiano-longitude antes de tentar localizar pontos fixos.

## 8. Referências

- S. Garoufalidis e T. Yu, “A quantum trace map for 3-manifolds”, *Advances in Mathematics* 486 (2026), 110735, §6.2, pp. 42–43, Figuras 17–18. https://doi.org/10.1016/j.aim.2025.110735
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figura 6 e Tabela 1. https://arxiv.org/abs/math/0410541
- Documentação SnapPy 3.3.2, “Triangulation”. https://snappy.computop.org/triangulation.html
- Diário de pesquisa, Etapas 133–136.
