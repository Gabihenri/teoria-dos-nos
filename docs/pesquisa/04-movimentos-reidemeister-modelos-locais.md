# Movimentos de Reidemeister: modelos locais, convenções e consequências

## 1. Objetivo e escopo

Este capítulo isola a parte diagramática do teorema de Reidemeister. O objetivo é descrever com precisão o que muda em cada uma das três operações locais, por que a informação de sobrecruzamento é indispensável e quais conclusões podem ser extraídas sem confundir equivalência de diagramas com isotopia ambiente.

Trabalhamos com diagramas regulares de enlaces tame em \(\mathbb R^3\), projetados genericamente em \(\mathbb R^2\). Um diagrama regular tem apenas cruzamentos duplos transversais, em número finito, e nenhum ponto triplo ou tangência. Em cada cruzamento, registra-se qual ramo passa por cima.

A discussão não pretende substituir a demonstração global do teorema. A suficiência — toda isotopia ambiente produz uma sequência finita desses movimentos — depende do argumento de posição geral e das hipóteses explicitadas no capítulo anterior.

## 2. Dados locais de um diagrama

Um diagrama pode ser visto como um grafo imerso no plano, acrescido de dados de emparelhamento dos quatro semirramos em cada vértice e de uma escolha de ramo superior. Os vértices são os cruzamentos; os pontos que não são vértices pertencem a arcos regulares.

Para estudar um movimento, escolhemos um disco fechado \(D\subset\mathbb R^2\) tal que:
- a fronteira \(\partial D\) não contém cruzamentos;
- o diagrama intersecta \(\partial D\) transversalmente em um número finito de pontos;
- a alteração ocorre no interior de \(D\);
- o diagrama permanece fixo fora de \(D\).

A descrição local só é válida quando os dados de sobre/baixo podem ser realizados por arcos espaciais disjuntos. Uma igualdade entre desenhos sem esses dados não é uma equivalência de diagramas de nós.

## 3. Movimento I: criação ou remoção de uma volta

O movimento I substitui, dentro de um disco, um arco simples por um arco que contém uma pequena volta com um único cruzamento, ou realiza a operação inversa. Há duas variantes espelhadas, de acordo com a orientação da volta e a escolha do ramo superior.

**Lema 3.1 (preservação local no tipo I).** A alteração de tipo I preserva o tipo de enlace quando interpretada com a informação de sobre/baixo e realizada dentro de uma bola espacial cuja fronteira fixa os pontos de entrada e saída do arco.

**Demonstração.** Considere uma bola \(B\subset\mathbb R^3\) que contém a porção do arco modificada e não intersecta o restante do enlace. O arco inicial e o arco final têm os mesmos extremos em \(\partial B\). A pequena volta pode ser introduzida ou desfeita por uma isotopia do arco no interior de \(B\), mantendo os extremos fixos. A escolha de altura no cruzamento é precisamente a que corresponde a essa realização espacial sem auto-interseção. Estendendo a isotopia pela identidade fora de \(B\), obtemos uma isotopia ambiente do enlace. \(\square\)

**Observação.** O movimento I altera o número de cruzamentos em uma unidade. Por isso, o número de cruzamentos de um diagrama não é, em geral, um invariante do tipo de enlace. O número mínimo de cruzamentos entre todos os diagramas de um tipo de enlace é outra definição e requer uma minimização global.

## 4. Movimento II: nascimento ou cancelamento de dois cruzamentos

O movimento II substitui dois arcos disjuntos no disco por dois arcos que se cruzam transversalmente em dois pontos, ou desfaz essa configuração. Os dois cruzamentos devem ter dados de sobre/baixo compatíveis com dois ramos espaciais que permanecem disjuntos.

Há duas variantes geométricas usuais, relacionadas por reflexão ou troca dos papéis superior/inferior. A condição essencial não é a aparência do traço plano isolado, mas a possibilidade de levantar os dois ramos a arcos disjuntos em \(B\). Na convenção ilustrada na Figura 4.1, ambas as componentes são orientadas da esquerda para a direita; o ramo horizontal passa por cima nos dois cruzamentos. Como o ramo inferior atravessa o traço horizontal em sentidos transversais opostos nos dois pontos, os sinais dos cruzamentos são opostos.\n\n**Figura 4.1 (movimento II).** [Diagrama vetorial](../../diagramas/reidemeister-II.svg): dois arcos sem cruzamentos e a configuração com dois cruzamentos transversais, com dados de sobre/baixo explícitos. O desenho é um esquema de trabalho e ainda aguarda revisão matemática independente.

**Lema 4.1 (preservação local no tipo II).** Um movimento II admissível preserva o tipo de enlace.

**Demonstração.** Dentro de uma bola \(B\), os dois arcos espaciais são disjuntos antes e depois da alteração. A projeção apresenta dois cruzamentos porque a direção de projeção deixa de separar os pontos correspondentes dos arcos. A deformação pode ser realizada por uma isotopia dos dois arcos, relativa aos pontos em que encontram \(\partial B\), mantendo-os disjuntos em todo instante. Fora de \(B\), o enlace permanece fixo. A extensão pela identidade fornece uma isotopia ambiente. \(\square\)

**Consequência combinatória.** O movimento II altera o número de cruzamentos em duas unidades. Assim, a paridade do número de cruzamentos de um diagrama é preservada por II, mas não por I. Não se pode inferir daí um invariante do enlace, pois a operação I está incluída na equivalência de Reidemeister.

## 5. Movimento III: passagem de um ramo por um cruzamento

O movimento III envolve três ramos, cada par dos quais participa de um cruzamento. Um dos ramos é deslocado através do cruzamento formado pelos outros dois. A configuração inicial e a final têm três cruzamentos; muda a disposição local, não o número de cruzamentos.

A admissibilidade exige que os três ramos tenham uma ordem de altura coerente. Em particular, o ramo que passa pela região do cruzamento deve permanecer acima ou abaixo dos outros dois de maneira compatível com a realização espacial. Um desenho com alturas contraditórias não representa um movimento III de diagramas de enlaces.

**Figura 5.1 (movimento III).** [Diagrama vetorial](../../diagramas/reidemeister-III.svg): três ramos A, B e C com ordem total de altura A acima de B acima de C nos dois estados. As lacunas indicam os subpassantes. O ponto triplo aparece somente na projeção crítica intermediária. A versão corrigida separa as pontas de seta nos dois painéis, preservando os cruzamentos e a ordem de altura. O desenho é provisório e aguarda revisão matemática independente.\n\n**Lema 5.1 (preservação local no tipo III).** Um movimento III admissível preserva o tipo de enlace.

**Demonstração.** Escolha uma bola \(B\) que contenha os três segmentos envolvidos e nenhum outro trecho do enlace. A configuração espacial inicial pode ser deformada continuamente para a configuração final deslocando o ramo designado, sem permitir interseção entre os ramos espaciais. O cruzamento triplo ocorre apenas na projeção crítica intermediária; não é um ponto triplo do enlace em \(\mathbb R^3\). A deformação é relativa à fronteira da bola e, estendida pela identidade fora dela, define uma isotopia ambiente. \(\square\)

**Observação.** O movimento III não altera o número de cruzamentos. Isso não significa que ele seja dispensável: a equivalência de diagramas que representam o mesmo enlace requer, em geral, os três tipos de movimentos.

## 6. Isotopia planar e suporte local

Além dos três movimentos, permite-se deformar o diagrama no plano sem criar tangências, pontos triplos ou mudanças nos dados de cruzamento. Essa operação é chamada isotopia planar do diagrama.

A isotopia planar não é um quarto movimento de Reidemeister. Ela apenas muda a posição geométrica do desenho mantendo sua estrutura combinatória e os dados de sobre/baixo.

A formulação “um movimento ocorre em um disco” é uma convenção de localização. Para transformar a descrição projetada em uma isotopia ambiente, é necessário escolher uma bola espacial sobre esse disco e verificar que:
1. a porção do enlace dentro da bola é exatamente a porção envolvida;
2. os pontos de encontro com a fronteira são mantidos;
3. os arcos espaciais continuam embutidos e disjuntos;
4. a isotopia local pode ser estendida pela identidade fora da bola.

Essas condições são a razão pela qual os dados de cruzamento não podem ser omitidos.

## 7. O que os movimentos permitem concluir

**Proposição 7.1.** Se dois diagramas regulares estão relacionados por uma sequência finita de isotopias planares e movimentos I, II e III admissíveis, então representam enlaces ambient-isotópicos.

**Demonstração.** Cada isotopia planar preserva a classe do enlace representado. Pelos Lemas 3.1, 4.1 e 5.1, cada movimento local admissível também preserva o tipo de enlace. A composição finita de isotopias ambientes é uma isotopia ambiente. \(\square\)

A recíproca é a parte global do teorema de Reidemeister. Ela não decorre dos três lemas locais: exige mostrar que uma isotopia ambiente pode ser posta em posição geral relativamente à projeção, de modo que o filme de diagramas atravesse apenas eventos locais dos tipos I, II e III, em quantidade finita.

## 8. Quadro comparativo

| Movimento | Configuração local | Variação no número de cruzamentos | Evento no filme genérico |
|---|---|---:|---|
| I | nascimento/remoção de uma volta | \(+1\) ou \(-1\) | singularidade de um ramo projetado |
| II | nascimento/cancelamento de um par | \(+2\) ou \(-2\) | tangência entre dois ramos |
| III | passagem de um ramo pelo cruzamento de outros dois | \(0\) | ponto triplo transversal |

O quadro resume os tipos de evento; não substitui a classificação de singularidades nem a verificação das alturas.

## 9. Erros de interpretação a evitar

1. **Ignorar sobre/baixo.** Um desenho plano sem informação de altura não determina um enlace.
2. **Tratar o cruzamento triplo como interseção espacial.** No movimento III, o ponto triplo é da projeção crítica; os três ramos espaciais continuam disjuntos.
3. **Afirmar que o número de cruzamentos é invariante.** O movimento I o altera.
4. **Confundir necessidade e suficiência.** A preservação local é direta; a recíproca depende do argumento global de genericidade.
5. **Prometer algoritmo eficiente.** O teorema garante existência de uma sequência finita, mas não fornece por si só um limite eficiente para encontrá-la.

## 10. Estado epistemológico e dependências

- **Resultados clássicos utilizados:** movimentos I, II e III preservam o tipo de enlace; a equivalência por esses movimentos caracteriza isotopia ambiente para diagramas regulares de enlaces tame, sob as hipóteses do teorema de Reidemeister.
- **Demonstração apresentada aqui:** direção de preservação, por argumentos locais em bolas espaciais.
- **Dependência global:** posição geral, transversalidade e classificação dos eventos excepcionais do filme de diagramas, conforme o capítulo anterior.
- **Não reivindicado:** uma nova prova do teorema clássico, uma classificação autônoma de todas as singularidades ou um algoritmo eficiente de decisão.

## Referências

- K. Reidemeister, *Knotentheorie*, Ergebnisse der Mathematik und ihrer Grenzgebiete, Springer, 1932. A edição, os dados editoriais e a paginação devem ser conferidos contra o exemplar efetivamente consultado.
- C. C. Adams, *The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots*, edição consultada a especificar, capítulo sobre diagramas e movimentos de Reidemeister.
- A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser, 1996, Apêndice A.

As referências acima são indicações de consulta; a edição e a paginação exatas devem ser verificadas antes de uma versão bibliográfica final.
