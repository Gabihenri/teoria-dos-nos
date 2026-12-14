# Fundamentos III — Teorema de Reidemeister na categoria PL

**Estado:** demonstração por movimentos triangulares, com redução local documentada e pontos que exigem figuras explicitados.  
**Autor:** Leandro Sabino dos Santos.

## 1. Objetivo e hipóteses

Provaremos a versão PL (linear por partes) do teorema para enlaces tame em \(S^3\). Um enlace PL é uma união finita de polígonos simples, disjuntos entre si. Um diagrama regular é uma projeção na qual os únicos pontos múltiplos são cruzamentos duplos transversais, sem vértices projetados em cruzamentos.

O resultado a demonstrar é:

**Teorema.** Dois diagramas regulares de enlaces PL ambient-isotópicos podem ser relacionados por uma sequência finita de isotopias planares e movimentos de Reidemeister I, II e III. Reciprocamente, cada movimento de Reidemeister e cada isotopia planar preserva o tipo PL do enlace.

A prova será construída em duas reduções:
1. substituir a isotopia ambiente PL por uma sequência finita de subdivisões e movimentos triangulares;
2. mostrar que a projeção de cada movimento triangular se decompõe em movimentos de Reidemeister e isotopias planares.

## 2. Movimentos triangulares

Sejam \(a,b,c\) três pontos e \(T=[a,b,c]\) o triângulo PL preenchido por eles. Suponha que o interior de \(T\) não encontre o enlace e que \(T\) encontre o enlace exatamente no lado \([a,b]\). O movimento triangular substitui o lado \([a,b]\) pelos lados \([a,c]\cup[c,b]\), ou realiza a operação inversa.

Também permitimos subdivisão: inserir um vértice no interior de uma aresta ou remover um vértice entre duas arestas colineares.

A redução clássica da categoria PL afirma que dois enlaces PL ambient-isotópicos podem ser relacionados por uma sequência finita desses movimentos e subdivisões. Esta etapa é uma equivalência combinatória fundamental, não uma consequência imediata da definição de isotopia. A fonte consultada a enuncia como Teorema 2.2.9 e remete a uma prova externa (Cattabriga–Francaviglia, §2.2, com referência a [10, Appendix A]). Portanto, adotamos essa equivalência como lema auxiliar clássico e registramos a dependência, em vez de ocultar a etapa.

**Lema auxiliar (equivalência por movimentos triangulares).** Para enlaces PL tame em \(S^3\), ambient-isotopia equivale a equivalência gerada por subdivisões e movimentos triangulares admissíveis.

## 3. Redução a um movimento triangular

Pelo lema auxiliar, basta estudar um único movimento triangular. Seja \(T\) o triângulo associado. Por subdivisão finita, podemos decompor \(T\) em triângulos menores de modo que cada peça seja suficientemente pequena para que a projeção de seu interior encontre o diagrama em uma configuração local simples.

Escolhemos a direção de projeção em posição geral, e ajustamos ligeiramente os vértices se necessário, sem alterar o tipo PL. Assim:
- a projeção de \(T\) é um triângulo não degenerado;
- antes e depois do movimento, as projeções são regulares;
- nenhum vértice relevante do enlace coincide com um cruzamento da projeção;
- as interseções do diagrama com a fronteira projetada de cada peça são transversais.

Como o triângulo espacial \(T\) não é atravessado pelo enlace, todo ramo do enlace que aparece projetado sobre o interior de \(T\) está, no espaço, de um mesmo lado de \(T\) ao longo de cada trecho pertinente. Essa informação determina a convenção sobre/baixo dos cruzamentos que surgem na fronteira da região.

Após subdividir, a análise local reduz-se aos seis tipos de configuração listados abaixo. A lista é a classificação combinatória usada na prova de Cattabriga–Francaviglia, Teorema 2.4.1.

## 4. Análise dos casos locais

Considere o diagrama projetado da peça triangular e os ramos que atravessam sua região.

| Caso | Configuração no interior da região triangular | Alteração diagramática |
|---|---|---|
| 1 | Interior sem interseção com o diagrama | Isotopia planar |
| 2 | Um único segmento atravessa a região, sem cruzar vértices da fronteira | Isotopia planar ou movimento II |
| 3 | Um segmento atravessa a região e cruza um vértice da fronteira | Movimento I |
| 4 | Um vértice do enlace está no interior da região | Isotopia planar ou movimento II |
| 5 | Um cruzamento está no interior e seus dois ramos alcançam os três lados da região | Movimento III, ou composição de II e III |
| 6 | Um cruzamento está no interior e seus ramos alcançam apenas dois lados da região | Movimento III, ou composição de dois II e um III |

A razão estrutural para a lista ser finita é a subdivisão: cada peça pode ser escolhida para conter no máximo um vértice ou um cruzamento relevante. Configurações com mais interseções são separadas em peças menores e tratadas sucessivamente.

Em cada caso, a substituição de um lado do triângulo pelos outros dois lados altera somente a porção do diagrama contida na região projetada. A informação de sobre/baixo, determinada pela posição espacial do enlace em relação ao triângulo não atravessado, garante que a alteração é uma das operações listadas, e não uma troca arbitrária de cruzamentos.

**Limite de apresentação desta versão.** A tabela registra a classificação e o resultado local de cada caso, mas não substitui as figuras de todas as variantes de sobre/baixo. Para uma exposição didática totalmente autônoma, serão acrescentados diagramas antes/depois para os seis casos e suas subdivisões. A prova aqui é uma redução PL baseada na classificação publicada, com essa dependência visual declarada.

Conclui-se que a projeção de um movimento triangular corresponde a uma sequência finita de isotopias planares e movimentos I, II e III.

## 5. Conclusão da direção difícil

Uma isotopia PL entre os enlaces é, pelo lema auxiliar, uma sequência finita de subdivisões e movimentos triangulares. Subdivisões não alteram o diagrama como curva planar, salvo a inserção ou remoção de um vértice sem cruzamento, que é uma isotopia planar. Cada movimento triangular, pela análise da Seção 4, induz uma sequência finita de movimentos de Reidemeister e isotopias planares.

Como a sequência espacial tem comprimento finito e cada movimento triangular gera uma sequência diagramática finita, a concatenação também é finita. Logo, os diagramas inicial e final se relacionam por movimentos de Reidemeister I, II e III e isotopias planares.

## 6. Direção recíproca

Cada movimento de Reidemeister pode ser realizado dentro de uma pequena bola em \(S^3\), mantendo o enlace fixo fora dela. Em categoria PL, as deformações locais podem ser trianguladas e decompostas em movimentos triangulares admissíveis. A isotopia planar levanta-se a uma isotopia do enlace espacial preservando a informação de sobre/baixo.

Assim, uma sequência finita de movimentos diagramáticos corresponde a uma equivalência PL do enlace. Com isso, conclui-se o teorema na categoria PL, sob o lema auxiliar da Seção 2.

## 7. Comparação entre as provas suave e PL

| Aspecto | Prova suave | Prova PL |
|---|---|---|
| Objeto intermediário | Família suave de projeções | Sequência finita de movimentos triangulares |
| Ferramenta central | Transversalidade e singularidades de Whitney | Subdivisão e análise combinatória local |
| Eventos | Singularidade de Whitney, tangência dupla, ponto triplo | Seis configurações locais após subdivisão |
| Finitude | Genericidade e compacidade | Sequência finita do lema auxiliar e subdivisão finita |
| Principal dependência | Teoremas de singularidades | Equivalência PL por movimentos triangulares |
| Vantagem | Classificação conceitual dos eventos | Argumento construtivo e combinatório |
| Cuidado | Não é prova elementar | Não omitir a prova do lema auxiliar nem os diagramas dos casos |

## 8. Auditoria: o que foi e o que não foi provado aqui

**Demonstrado/reduzido neste texto**
- a prova do teorema PL reduz-se à equivalência por movimentos triangulares;
- a projeção de um movimento triangular admite a classificação local de seis casos publicada;
- cada caso produz isotopia planar e/ou movimentos I, II e III;
- a concatenação finita produz a sequência diagramática requerida.

**Dependências externas**
- lema de equivalência entre ambient-isotopia PL e sequência de subdivisões/movimentos triangulares;
- classificação local dos seis casos, cuja verificação completa depende das figuras e variantes de sobre/baixo da fonte.

**Não afirmado**
- prova independente do lema auxiliar;
- prova de todos os subcasos sem apoio das figuras da fonte;
- extensão a enlaces selvagens;
- algoritmo eficiente para decidir equivalência de enlaces.

## 9. Referência principal

A. Cattabriga e S. Francaviglia, *Knot Theory and Applications: Lecture Notes*, versão datada de 21 de junho de 2022, §§2.2 e 2.4, especialmente Teoremas 2.2.9 e 2.4.1. A Seção 2.4 apresenta a prova PL por movimentos triangulares e a classificação dos seis casos. A Seção 2.2 enuncia a equivalência entre ambient-isotopia PL e movimentos triangulares, remetendo a uma prova anterior; essa dependência foi mantida explícita neste texto.

Referência de apoio: T. Ciurca, K. Lau, A. Cahill e D. Leung, *Knot for Knovices*, Imperial College London, 17 jun. 2019, §§1.3 e 2.1. Apresenta a isotopia elementar poligonal e uma redução diagramática por subdivisão, mas deixa os casos locais como exercício; por isso, não foi usada como única fonte da classificação.
