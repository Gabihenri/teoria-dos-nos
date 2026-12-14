# Fundamentos I — Nós, enlaces e equivalência

**Estado:** notas introdutórias em desenvolvimento.  
**Autor:** Leandro Sabino dos Santos.

## 1. Ambiente e convenções

Trabalharemos inicialmente no espaço tridimensional orientado \(S^3\), a 3-esfera, que pode ser pensado como a compactificação de \(\mathbb{R}^3\) por um ponto no infinito. Essa escolha evita tratar o infinito como uma fronteira especial. Em muitos exemplos, pode-se trabalhar em \(\mathbb{R}^3\), desde que se mantenha a convenção de que os objetos estudados são compactos e não passam pelo ponto no infinito.

Um **nó** é, neste texto, a imagem de uma aplicação embedding
\[
K:S^1\hookrightarrow S^3.
\]
Isto é, \(K\) é contínua, injetiva e é um homeomorfismo de \(S^1\) sobre sua imagem. Quando necessário para trabalhar com diagramas e movimentos locais, assumiremos que o embedding é suave ou PL (linear por partes). Essas categorias usuais evitam patologias de embeddings selvagens; qualquer mudança de categoria deverá ser explicitada.

A imagem \(K(S^1)\) é uma curva fechada sem auto-interseções no espaço tridimensional. A parametrização não é, em geral, parte do objeto: dois embeddings que diferem apenas por uma reparametrização de \(S^1\) representam a mesma curva geométrica.

Um **enlace** com \(m\) componentes é a imagem de uma união disjunta de \(m\) círculos,
\[
L=K_1(S^1)\cup\cdots\cup K_m(S^1),
\]
em que as imagens das componentes são duas a duas disjuntas. Um nó é, portanto, um enlace com uma componente. As componentes podem ser orientadas ou não; a orientação será declarada quando importar.

## 2. Equivalência por isotopia ambiente

Não basta comparar os desenhos espaciais ponto a ponto. O conceito central de equivalência será a **isotopia ambiente**.

Dois enlaces \(L_0,L_1\subset S^3\) são ambient-isotópicos se existe uma família contínua de homeomorfismos
\[
H_t:S^3\longrightarrow S^3,\qquad 0\leq t\leq 1,
\]
tal que:
- \(H_0\) é a identidade;
- cada \(H_t\) é um homeomorfismo;
- \(H_1(L_0)=L_1\).

Intuitivamente, o espaço inteiro é deformado continuamente, sem cortes, colagens ou passagens de uma parte da curva através de outra. A deformação pode mover e deformar o enlace, mas preserva sua classe topológica.

**Convenção importante.** Neste estudo, “mesmo nó” significará ambient-isotopia, salvo indicação expressa em contrário. Isotopia de curvas como mapas, equivalência por homeomorfismo abstrato e equivalência de diagramas são noções relacionadas, mas não devem ser confundidas sem justificativa.

O **nó trivial** (ou unknot) é aquele ambient-isotópico a um círculo padrão contido em uma bola 3-dimensional. Um enlace trivial de \(m\) componentes é ambient-isotópico a \(m\) círculos não encadeados e separáveis por bolas disjuntas.

## 3. Diagramas de nós

Um diagrama é obtido por uma projeção genérica do enlace sobre um plano, acompanhada, em cada cruzamento, da informação de qual ramo passa por cima e qual passa por baixo.

Para os diagramas regulares considerados aqui, a projeção deve ter:
1. apenas um número finito de pontos múltiplos;
2. somente pontos duplos, transversais, como singularidades da projeção;
3. nenhuma tangência entre ramos projetados;
4. nenhuma tripla interseção.

A curva espacial não tem auto-interseções: os cruzamentos aparecem apenas na projeção. A informação sobre/baixo reconstrói a separação espacial local perdida pela projeção.

O **número de cruzamentos** \(c(D)\) de um diagrama \(D\) é a quantidade de cruzamentos duplos nele. O **número de cruzamentos do nó** \(c(K)\) é o mínimo de \(c(D)\) entre todos os diagramas regulares que representam \(K\):
\[
c(K)=\min\{c(D):D\text{ é um diagrama de }K\}.
\]
Assim, \(c(D)\) depende do desenho; \(c(K)\) é um invariante. A existência desse mínimo decorre de que o conjunto de números de cruzamentos de diagramas de \(K\) é um subconjunto não vazio dos inteiros não negativos.

## 4. Movimentos de Reidemeister

Os três movimentos de Reidemeister são alterações locais de um diagrama que preservam o tipo de enlace representado, dentro da teoria usual de diagramas regulares.

- **Tipo I:** introduz ou remove uma volta com um cruzamento.
- **Tipo II:** introduz ou remove um par de cruzamentos por passagem de um arco sobre outro.
- **Tipo III:** desloca um ramo através de um cruzamento formado por dois outros ramos, preservando os três cruzamentos locais.

Esses movimentos são locais: fora de uma pequena região do diagrama, nada muda. As imagens devem ser acompanhadas da convenção sobre/baixo em cada cruzamento; um desenho sem essa informação é insuficiente para especificar o diagrama de um nó.

### Teorema de Reidemeister — enunciado

Dois diagramas regulares representam enlaces ambient-isotópicos se, e somente se, podem ser relacionados por uma sequência finita de movimentos de Reidemeister dos tipos I, II e III, além de isotopias planares do diagrama.

**Escopo.** O enunciado é para diagramas regulares de enlaces tame na categoria usual de nós em \(S^3\) (ou, equivalentemente sob as convenções usuais, em \(\mathbb{R}^3\)). A formulação precisa de “isotopia planar” e as hipóteses técnicas serão desenvolvidas com a bibliografia. Este arquivo registra o enunciado de trabalho, não uma demonstração.

## 5. Exemplos e testes básicos a desenvolver

1. Desenhar diagramas distintos do nó trivial e relacioná-los por movimentos de Reidemeister.
2. Comparar o enlace de duas componentes não encadeadas com o enlace de Hopf.
3. Distinguir número de cruzamentos de um diagrama e número mínimo do tipo de nó.
4. Verificar como a orientação das componentes altera convenções de sinais, sem alterar a definição não orientada do tipo de enlace adotada acima.

## 6. O que ainda não está demonstrado neste arquivo

- Não foi apresentada uma demonstração do teorema de Reidemeister.
- Não foi construída uma tabela de classificação de nós.
- Não foi provado aqui nenhum valor específico de número de cruzamentos mínimo.
- Não se afirma que os movimentos de Reidemeister sejam, por si só, um algoritmo eficiente para decidir equivalência.

## Referências preliminares

As referências abaixo são pontos de partida para estudo e conferência, não uma bibliografia exaustiva nem uma auditoria de prioridade:

- C. C. Adams, *The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots*. American Mathematical Society, edição/reimpressão de 2004.
- D. Rolfsen, *Knots and Links*. Publish or Perish, 1976.
- W. B. R. Lickorish, *An Introduction to Knot Theory*. Graduate Texts in Mathematics 175, Springer, 1997.

Os dados editoriais e as edições deverão ser conferidos antes da versão bibliográfica final.
