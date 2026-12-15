# Etapa 563 — mapa combinatório do diagrama de Hopf — 15/12/2026

## Objetivo

Formalizar a separação entre estrutura do grafo planar, continuidade dos fios e informação de cruzamento, usando como exemplo o diagrama do enlace de Hopf já estudado nas Etapas 453 e 513. A etapa aproveita a noção de sistema de rotação usada anteriormente na análise dos Borromeanos, mas constrói uma codificação pequena e independente para o Hopf.

## 1. Dados combinatórios

Seja \(D\) o conjunto de meias-arestas (*darts*). O modelo contém quatro aplicações/dados:

1. \(\alpha:D\to D\): involução sem pontos fixos que emparelha as extremidades de cada aresta;
2. \(\sigma:D\to D\): permutação cujos ciclos são as ordens cíclicas locais dos darts em cada vértice;
3. \(\tau:D\to D\): involução sem pontos fixos que emparelha os dois darts opostos pertencentes ao mesmo fio em cada cruzamento;
4. em cada cruzamento, uma das duas \(\tau\)-órbitas é marcada como ramo superior (*over*), ficando a outra como ramo inferior (*under*).

Esses dados têm papéis distintos. \(\alpha\) descreve a colagem das arestas; \(\sigma\), a orientação local da superfície; \(\tau\), a passagem contínua dos fios; a marcação over/under transforma o grafo imerso em diagrama de enlace. A informação de sobreposição não é consequência da planaridade.

Fixamos as convenções de permutação
\[
\phi=\sigma\circ\alpha,\qquad \rho=\tau\circ\alpha.
\]
Os ciclos de \(\phi\) são as faces da imersão celular. Os ciclos de \(\rho\) descrevem percursos orientados dos fios; a aplicação \(\alpha\) emparelha as duas orientações opostas de cada componente não orientada.

## 2. Codificação do Hopf

O diagrama é o fecho da trança positiva de duas cordas \(\widehat{\sigma_1^2}\). Os vértices de cruzamento são \(X,Y\), com darts
\[
D_X=(a,b,c,d),\qquad D_Y=(A,D,C,B).
\]
A involução de arestas é
\[
\alpha=(a\,A)(b\,B)(c\,C)(d\,D).
\]
As rotações locais são
\[
\sigma_X=(a\,b\,c\,d),\qquad
\sigma_Y=(A\,D\,C\,B).
\]
A continuidade dos fios é codificada por
\[
\tau=(a\,c)(b\,d)(A\,C)(B\,D).
\]
As órbitas \((a,c)\), \((b,d)\), \((A,C)\), \((B,D)\) são os dois ramos opostos em cada cruzamento. O ramo superior é \((a,c)\) em \(X\) e \((B,D)\) em \(Y\): portanto cada componente passa por cima em um cruzamento e por baixo no outro.

## 3. Faces, Euler e planaridade

A permutação facial \(\phi=\sigma\alpha\) tem quatro ciclos, todos de comprimento dois. Assim,
\[
V=2,\quad E=4,\quad F=4,\qquad
\chi=V-E+F=2-4+4=2.
\]
Para uma superfície fechada, conexa e orientável, \(\chi=2-2g\); logo \(g=0\). O sistema de rotação especificado representa uma imersão celular na esfera.

Isso certifica a planaridade do grafo 4-valente subjacente. Não certifica, isoladamente, o tipo de enlace: os dados over/under são necessários e a escolha de sinais exige também orientação das componentes e convenção de projeção.

## 4. Componentes e orientação

A permutação \(\rho=\tau\alpha\) possui quatro ciclos dirigidos. Eles aparecem em pares relacionados por \(\alpha\), que representam as duas orientações opostas do mesmo componente não orientado. Portanto há exatamente duas componentes. Os representantes orientados escolhidos são \((a,C)\) e \((b,D)\).

A validação verifica que cada representante é um ciclo de \(\rho\), que seu parceiro reverso também está presente e que os dois representantes não compartilham darts. A orientação é parte adicional da codificação, não é determinada apenas pelo sistema de rotação.

## 5. Relação com o número de enlace

A identificação com o fecho positivo \(\widehat{\sigma_1^2}\) fixa a convenção positiva já adotada na Etapa 513. Nessa convenção há dois cruzamentos mistos positivos e
\[
\operatorname{lk}(L_1,L_2)=\frac12(1+1)=1.
\]
Esse sinal não é deduzido de \(V-E+F\) nem da rotação não orientada; é herdado da orientação e calibração do diagrama de trança na Etapa 513.

## 6. Verificação computacional

O script \`scripts/hopf_combinatorial_map_stage563.py\` verifica:
- \(\alpha\) e \(\tau\) são involuções sem pontos fixos;
- \(\sigma\) é uma permutação com um ciclo de valência quatro por vértice;
- \(\tau\) emparelha exatamente os darts opostos;
- a marcação over seleciona exatamente um ramo em cada cruzamento;
- existem quatro arestas e quatro ciclos faciais;
- a característica de Euler é dois e o gênero calculado é zero;
- os ciclos de \(\rho\) agrupam-se em duas componentes não orientadas;
- dois representantes orientados cobrem as duas componentes.

A CI também verifica os campos principais do certificado JSON. O script não interpreta imagens nem classifica diagramas arbitrários.

## 7. Nó trivial sem cruzamentos

O diagrama mínimo do nó trivial é uma curva simples sem vértices de cruzamento. Ele deve ser representado como uma componente circular livre no modelo global de diagramas, não como um mapa 4-valente vazio artificialmente completado. Assim, a estrutura de cruzamentos pode ser vazia enquanto o número de componentes continua sendo um. A codificação atual da Etapa 563 é deliberadamente o caso não vazio do Hopf; a extensão a círculos livres será tratada na etapa seguinte.

## 8. Limites e conclusão

O modelo separa de modo explícito:
- grafo e emparelhamento de arestas (\(\alpha\));
- orientação planar local (\(\sigma\));
- continuidade dos fios (\(\tau\));
- informação over/under (marcação por cruzamento);
- orientação das componentes (representantes de ciclos).

O certificado demonstra consistência combinatória do diagrama de Hopf declarado e planaridade do grafo subjacente. Não é um algoritmo de isotopia, nem um parser visual, nem prova independente da identificação com \(\widehat{\sigma_1^2}\). Essa identificação é a especificação matemática do exemplo e se conecta às etapas anteriores.

## Próxima etapa

Etapa 564: generalizar o esquema para diagramas com componentes sem cruzamentos e criar verificações de consistência para o nó trivial, o Hopf e o unlink, incluindo orientação e dados de cruzamento ausentes/presentes.

## Homologação

CI aprovada: execução `49628076493`, job `verify` concluído com `success`. O log confirmou os oito darts, quatro arestas, quatro faces, característica de Euler 2, gênero zero e duas componentes orientadas em pares reversos.
