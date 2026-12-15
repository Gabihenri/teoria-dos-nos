# Etapa 171 — Fundamentos dos diagramas de nós — 14/12/2026

## 1. Objetivo

Iniciar a trilha de diagramas de nós e enlaces, fixando a distinção entre objeto espacial, projeção e diagrama. Esta etapa prepara a formulação dos movimentos de Reidemeister, que será desenvolvida na etapa seguinte.

## 2. Nó e enlace: objeto espacial

Um nó tame é uma cópia embutida da circunferência no espaço tridimensional:
\[
K:S^1\hookrightarrow \mathbb R^3
\]
(ou em \(S^3\)). A palavra embedding é essencial: a curva não tem autointerseções no espaço. Um enlace com \(r\) componentes é a união disjunta de \(r\) circunferências embutidas:
\[
L=K_1\sqcup\cdots\sqcup K_r\subset S^3.
\]

Neste estudo, equivalência de nós e enlaces significa equivalência por isotopia ambiente, preservando a orientação ambiente. Quando as componentes forem orientadas, indicaremos também se a orientação de cada componente é preservada.

A restrição a nós tame evita patologias de embeddings selvagens e é a convenção usual em teoria combinatória dos nós.

## 3. Projeção e projeção regular

Escolhida uma direção genérica, projetamos o enlace sobre um plano:
\[
\pi:\mathbb R^3\longrightarrow\mathbb R^2.
\]

Uma projeção é regular quando:
1. tem apenas um número finito de pontos múltiplos;
2. todos os pontos múltiplos são duplos;
3. os dois ramos que se encontram em cada ponto duplo são transversais;
4. não há tangências, pontos triplos nem coincidências de arcos.

Para nós e enlaces tame, uma pequena perturbação da posição ou da direção de projeção permite obter uma projeção regular. A regularidade é uma condição genérica, não uma propriedade de toda projeção escolhida arbitrariamente.

## 4. Diagrama: informação de cruzamento

A projeção regular, sozinha, não determina o nó. Em cada ponto duplo há dois pontos distintos da curva espacial com a mesma imagem. O diagrama acrescenta a informação de qual ramo está acima e qual está abaixo.

A convenção gráfica usual interrompe o ramo inferior junto ao cruzamento; o ramo superior permanece contínuo. A interrupção é apenas um símbolo gráfico, não uma lacuna na curva espacial.

Portanto, um diagrama é:
- a imagem de uma projeção regular;
- com a informação sobre/por baixo especificada em cada cruzamento;
- e, quando pertinente, com orientação das componentes indicada por setas.

Um diagrama é uma representação combinatória de um enlace espacial, não o próprio enlace. Diagramas diferentes podem representar o mesmo tipo de nó.

## 5. Estrutura combinatória

Em um diagrama genérico, cada cruzamento é um vértice de valência quatro do grafo planar subjacente. Os trechos entre cruzamentos são arestas ou segmentos do diagrama; a informação sobre/por baixo é uma decoração adicional que não está contida no grafo planar simples.

Definimos:
- \(c(D)\): número de cruzamentos do diagrama \(D\);
- \(c(K)\): número de cruzamentos do nó \(K\), isto é, o mínimo de \(c(D)\) entre todos os diagramas de \(K\).

Assim,
\[
c(K)=\min\{c(D):D\text{ é um diagrama de }K\}.
\]
O mínimo existe porque o conjunto de números de cruzamentos é um subconjunto não vazio dos inteiros não negativos.

Para enlaces, a mesma definição pode ser feita minimizando sobre diagramas do enlace, e deve-se indicar se o objeto é nó ou enlace ao usar a notação.

Atenção: o número de cruzamentos de um diagrama não é, em geral, um invariante do nó. O número mínimo \(c(K)\), sim, é definido por classe de equivalência.

## 6. O que a projeção permite recuperar

A informação de cruzamento permite reconstruir o enlace espacial até isotopia ambiente: ao longo dos arcos projetados, a altura pode ser escolhida continuamente; perto de cada cruzamento, a indicação de sobre/por baixo determina a ordem local das alturas. A escolha de alturas pode ser ajustada sem alterar a classe representada.

A recíproca diagramática é expressa pelo teorema de Reidemeister: dois diagramas representam enlaces ambientemente isotópicos se, e somente se, estão relacionados por isotopias planares e uma sequência finita dos três movimentos de Reidemeister. O teorema será enunciado e estudado com suas hipóteses na etapa 172.

## 7. Distinções que não podem ser confundidas

1. **Curva espacial:** embedding em \(\mathbb R^3\) ou \(S^3\).
2. **Projeção:** imagem planar da curva; pode perder informação sobre a altura.
3. **Projeção regular:** projeção com apenas cruzamentos duplos transversais e finitos.
4. **Diagrama:** projeção regular acrescida da informação sobre/por baixo.
5. **Tipo de nó/enlace:** classe de equivalência por isotopia ambiente.
6. **Número de cruzamentos do diagrama:** depende da representação.
7. **Número de cruzamentos do nó:** mínimo sobre todos os diagramas da classe.

## 8. Resultados e classificação

- **Definições fixadas:** nó tame, enlace, projeção regular, diagrama, \(c(D)\) e \(c(K)\).
- **Fato padrão utilizado:** projeções regulares são genéricas para nós e enlaces tame.
- **Fato padrão preparado:** diagramas com informação sobre/por baixo representam o enlace espacial até isotopia ambiente.
- **Teorema anunciado, não demonstrado nesta etapa:** teorema de Reidemeister.
- **Não se afirma novidade:** o conteúdo é introdutório e segue a literatura padrão.

## 9. Referências preliminares consultadas

- Encyclopedia of Mathematics, “Reidemeister theorem”, para a formulação diagramática da equivalência por isotopia ambiente. https://encyclopediaofmath.org/wiki/Reidemeister_theorem
- C. Livingston, *Knot Theory*, Carus Mathematical Monographs 24, 1993, capítulos iniciais sobre projeções, diagramas e movimentos.
- *Knot Projections*, capítulo 1, Proposição 1.12, para a abertura e densidade das projeções regulares. https://api.pageplace.de/preview/DT0400.9783110198034_A19083999/preview-9783110198034_A19083999.pdf
- S. Friedl, *Algebraic Topology I*, seção sobre teoria dos nós, Teorema 18.11, para a equivalência entre isotopia suave e movimentos de Reidemeister. https://friedl.app.uni-regensburg.de/2018_algebraic_topology-iv.pdf
- Stanford, *Knot Theory*, notas de aula, Teorema 1.1.3, para a passagem de enlaces espaciais a grafos planares 4-regulares decorados com dados de cruzamento. https://stanford.edu/~sfh/knot.pdf

A bibliografia é preliminar e não exaustiva. Esta etapa não reivindica originalidade ou prioridade.

## 10. Próxima etapa

Etapa 172 — Teorema de Reidemeister: enunciado preciso, isotopia planar, movimentos I, II e III, hipóteses e demonstração da suficiência e necessidade em nível introdutório. Os exemplos concretos serão mantidos para a etapa seguinte, evitando misturar definições com simplificações diagramáticas.
