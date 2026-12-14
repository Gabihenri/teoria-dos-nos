# Fundamentos III — Teorema de Reidemeister na categoria PL

**Estado:** exposição da prova PL de Akio Kawauchi, com hipóteses, equivalências e dependências explicitadas.  
**Autor desta exposição:** Leandro Sabino dos Santos.

## 1. Enunciado preciso

Trabalhamos com enlaces poligonais tame em \(\mathbb R^3\), considerados também em \(S^3=\mathbb R^3\cup\{\infty\}\). Um diagrama regular é a projeção de um enlace em posição regular: não há tangências, cruzamentos múltiplos ou vértices projetados em cruzamentos; em cada cruzamento registra-se qual ramo passa por cima.

**Teorema de Reidemeister — versão PL.** Sejam \(L,L'\) enlaces poligonais em posição regular relativamente ao plano de projeção. Então seus diagramas regulares são relacionados por uma sequência finita de movimentos de Reidemeister I, II e III e isotopias planares se, e somente se, os enlaces são ambient-isotópicos (com suporte compacto em \(\mathbb R^3\)).

A versão de Kawauchi é um pouco mais abrangente: o Teorema A.4 do Apêndice A mostra a equivalência de cinco condições, incluindo tipo topológico, tipo combinatório, R-isotopia dos diagramas e isotopia ambiente com suporte compacto.

## 2. Vocabulário auxiliar: movimentos em discos

Seja \(M=S^3\) ou \(\mathbb R^3\). Considere um enlace \(L\) e um disco embutido \(D\subset M\) tal que \(L\cap D=L\cap\partial D\) seja um arco. O *disk move* substitui esse arco de \(L\) pelo outro arco da fronteira de \(D\), mantendo o restante do enlace. A orientação é transportada de modo compatível na parte que não é alterada.

Dois enlaces têm o mesmo *tipo combinatório* quando podem ser ligados por uma sequência finita de disk moves.

O uso desses movimentos é importante: eles permitem transformar uma equivalência global entre enlaces em uma sequência finita de operações locais em discos. No caso PL, cada disco utilizado pode ser triangulado em um número finito de 2-símplices.

## 3. Teorema A.3 de Kawauchi: equivalências espaciais

Para enlaces \(L,L'\subset S^3\), Kawauchi demonstra que são equivalentes as condições:

1. existe um homeomorfismo preservador de orientação de \(S^3\) que leva \(L\) a \(L'\), respeitando as orientações das componentes;
2. os enlaces têm o mesmo tipo (na convenção topológica adotada no livro);
3. existe uma sequência finita de disk moves entre eles;
4. existe uma isotopia ambiente entre eles.

A prova usa aproximação PL de homeomorfismos e vizinhanças regulares dos enlaces para passar do tipo topológico ao PL. Para obter a equivalência combinatória, considera-se uma isotopia radial/por níveis dentro de uma região entre duas esferas concêntricas. A família é dividida em um número finito de intervalos nos quais a imagem do enlace forma uma superfície PL; em cada intervalo a alteração é realizada por um número finito de disk moves.

**Dependência técnica.** A passagem de homeomorfismo topológico a PL usa resultados de aproximação PL atribuídos a Bing (1954) e Moise (1952), além de fatos sobre vizinhanças regulares e toros. A prova não é elementar e não deve ser apresentada como se decorresse apenas da definição de isotopia.

## 4. Teorema A.4: passagem dos disk moves aos diagramas

Kawauchi considera enlaces poligonais em posição regular relativamente ao plano \(\mathbb R^2\) e prova que são equivalentes as condições:

1. mesmo tipo topológico;
2. mesmo tipo;
3. mesmo tipo combinatório, isto é, ligados por uma sequência finita de disk moves;
4. as projeções regulares são R-isotópicas, isto é, relacionadas por uma sequência finita de movimentos I, II e III;
5. isotopia ambiente com suporte compacto em \(\mathbb R^3\).

O argumento da implicação central (3) \(\Rightarrow\) (4) é o seguinte:

**Passo 1 — Triangulação dos discos.**  
Suponha que \(L\) seja transformado em \(L'\) por uma sequência finita de disk moves. Triangulamos cada disco usado na sequência. Assim, cada disk move pode ser decomposto em movimentos sobre os 2-símplices dessa triangulação.

**Passo 2 — Ajuste da projeção.**  
Inclina-se ligeiramente o plano de projeção. Essa pequena alteração mantém os diagramas regulares inicial e final iguais aos diagramas originais, até isotopia planar, e permite que o enlace obtido após cada movimento sobre um 2-simplexo também tenha projeção regular.

**Passo 3 — Análise local.**  
Para cada 2-simplexo, a alteração do enlace é local. A inspeção da projeção regular antes e depois mostra que os diagramas são relacionados por movimentos de Reidemeister. Como há um número finito de discos e cada triangulação tem um número finito de 2-símplices, a sequência total de movimentos diagramáticos é finita.

Isso prova (3) \(\Rightarrow\) (4). A implicação (4) \(\Rightarrow\) (5) é obtida realizando cada movimento de Reidemeister por uma isotopia local no espaço, com suporte em uma pequena bola. A implicação (5) \(\Rightarrow\) (1) é imediata, e as demais decorrem do Teorema A.3.

## 5. Auditoria lógica da prova

É importante distinguir o que a fonte demonstra de forma explícita e o que deixa em forma de inspeção local.

- A equivalência entre tipo topológico, tipo combinatório e isotopia ambiente está demonstrada no Teorema A.3, com dependências em aproximação PL e vizinhanças regulares.
- A passagem de disk moves para movimentos sobre 2-símplices está explicitada no início da prova do Teorema A.4.
- A passagem de cada 2-simplexo a uma sequência de movimentos de Reidemeister é descrita por Kawauchi como uma verificação local (“easy to check”), sem decompor no texto todas as configurações possíveis em desenhos.
- A finitude decorre da sequência finita de disk moves e da triangulação finita de cada disco.
- A prova cobre enlaces poligonais tame em posição regular; não se estende a embeddings selvagens.

**Conclusão de rigor:** a prova publicada está identificada e seu encadeamento lógico foi reconstituído. Nossa exposição ainda não é uma prova visual autônoma de todos os casos locais: para isso, será necessário produzir figuras próprias e verificar explicitamente as variantes de sobre/baixo de cada 2-simplexo. Não esconderemos essa dependência sob a expressão “é fácil ver”.

## 6. Relação com a abordagem por movimentos triangulares

A abordagem de Cattabriga–Francaviglia utiliza subdivisões e \(\Delta\)-moves para formular a equivalência PL e depois classifica seis configurações da projeção de um \(\Delta\)-move. Kawauchi utiliza disk moves e, em seguida, triangula os discos em 2-símplices.

As duas abordagens são compatíveis em espírito — ambas reduzem uma alteração espacial a operações PL locais —, mas não são idênticas na formulação. A demonstração aqui adotada segue diretamente o Teorema A.4 de Kawauchi e não depende do lema de equivalência por \(\Delta\)-moves do Teorema 2.2.9 de Cattabriga–Francaviglia.

## 7. Referências

- A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser Verlag, Basel, Boston, Berlin, 1996, Appendix A, “The equivalence of several notions of ‘link equivalence’”, pp. 221–223, especialmente Theorems A.3 e A.4. DOI: [10.1007/978-3-0348-9227-8](https://doi.org/10.1007/978-3-0348-9227-8).
- A. Cattabriga e S. Francaviglia, *Knot Theory and Applications: Lecture Notes*, 21 jun. 2022, §§2.2 e 2.4. O Teorema 2.2.9 remete ao Apêndice A de Kawauchi; o Teorema 2.4.1 desenvolve a abordagem via \(\Delta\)-moves.

