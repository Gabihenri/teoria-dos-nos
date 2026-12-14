# Fundamentos III — Teorema de Reidemeister na categoria PL

**Estado:** exposição da prova PL de Akio Kawauchi, com hipóteses, equivalências e dependências explicitadas.  
**Autor desta exposição:** Leandro Sabino dos Santos.

## 1. Enunciado preciso

Trabalhamos com enlaces poligonais tame em \(\mathbb R^3\), considerados também em \(S^3=\mathbb R^3\cup\{\infty\}\). Um diagrama regular é a projeção de um enlace em posição regular: não há tangências, cruzamentos múltiplos ou vértices projetados em cruzamentos; em cada cruzamento registra-se qual ramo passa por cima.

**Teorema de Reidemeister — versão PL.** Sejam \(L,L'\) enlaces poligonais em posição regular relativamente ao plano de projeção. Então seus diagramas regulares são relacionados por uma sequência finita de movimentos de Reidemeister I, II e III e isotopias planares se, e somente se, os enlaces são ambient-isotópicos (com suporte compacto em \(\mathbb R^3\)).

A versão de Kawauchi é um pouco mais abrangente: o Teorema A.4 do Apêndice A mostra a equivalência de cinco condições, incluindo tipo topológico, tipo combinatório, R-isotopia dos diagramas e isotopia ambiente com suporte compacto.

## 2. Vocabulário auxiliar: movimentos em discos

Seja \(M=S^3\) ou \(\mathbb R^3\). Considere um enlace \(L\) e um disco embutido \(D\subset M\) tal que \(L\cap D=L\cap\partial D\) seja um arco. O *disk move* é definido por Kawauchi da seguinte forma: se \(L\cap D=L\cap\partial D\) é um arco, substitui-se esse arco pelo arco complementar de \(\partial D\), obtendo \(L'=\operatorname{cl}(L-(L\cap D))\cup(\partial D-(L\cap D))\). A orientação em \(L'\) é escolhida para coincidir com a orientação de \(L\) fora de \(D\). Em particular, o interior de \(D\) não encontra o enlace.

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
Suponha que \(L\) seja transformado em \(L'\) por uma sequência finita de disk moves. Triangulamos cada disco usado na sequência. Kawauchi afirma então que o movimento pode ser decomposto em uma sequência finita de disk moves sobre os 2-símplices da triangulação. Essa decomposição pressupõe uma triangulação compatível com a estrutura PL do disco e com o arco de fronteira usado no movimento.

**Passo 2 — Ajuste da projeção.**  
Inclina-se ligeiramente o plano de projeção. Essa pequena alteração mantém os diagramas regulares inicial e final iguais aos diagramas originais, até isotopia planar, e permite que o enlace obtido após cada movimento sobre um 2-simplexo também tenha projeção regular.

**Passo 3 — Análise local e o que ainda precisa ser demonstrado.**  
Para cada 2-simplexo, a alteração do enlace é local. Kawauchi afirma que, após a inclinação do plano, é fácil verificar que os diagramas regulares inicial e final são R-isotópicos. O livro não enumera nem desenha nesse ponto todas as configurações locais. Logo, não podemos atribuir à fonte uma classificação exaustiva de seis casos, nem afirmar que já reconstruímos todos os subcasos. A finitude da sequência global decorre do número finito de disk moves e do número finito de 2-símplices em cada triangulação.

Isso prova (3) \(\Rightarrow\) (4). A implicação (4) \(\Rightarrow\) (5) é obtida realizando cada movimento de Reidemeister por uma isotopia local no espaço, com suporte em uma pequena bola. A implicação (5) \(\Rightarrow\) (1) é imediata, e as demais decorrem do Teorema A.3.

**Precisão posterior:** o quadro acima é um roteiro geral para filmes de diagramas e não deve ser confundido com a classificação do movimento triangular elementar. Na reconstrução PL por triângulos (Seção 11), os quatro tipos interiores produzem \(\Omega_3\), \(\Omega_2\) ou isotopia planar. O movimento \(\Omega_1\) pode surgir antes, ao eliminar uma aresta adjacente que entra no triângulo. Portanto, o nascimento/desaparecimento de alça não foi identificado como um quinto tipo interior na classificação de Prasolov–Sossinsky.

## 5.1. Quadro de análise local: eventos que precisam ser controlados

Uma forma de reconstruir a verificação omitida é estudar a projeção como um filme de diagramas durante a substituição de um arco por outro sobre um 2-simplexo. Depois de uma perturbação genérica, os diagramas intermediários devem permanecer regulares exceto em parâmetros isolados. Os eventos singulares esperados são:

1. **Nascimento ou desaparecimento de uma pequena alça projetada:** candidato ao movimento I.
2. **Tangência transversal entre dois ramos projetados:** candidato ao movimento II.
3. **Passagem de um ramo projetado por um cruzamento de outros dois:** candidato ao movimento III.
4. **Mudança sem singularidade do diagrama:** isotopia planar.

Esse quadro é uma ferramenta de auditoria, não uma prova pronta. Para transformá-lo em demonstração, é necessário provar que a família PL associada a cada movimento sobre 2-simplexo admite perturbação genérica relativa aos extremos, que não há outros eventos degenerados e que a informação de sobre/baixo em cada evento produz exatamente os movimentos I–III. Também é necessário tratar os casos em que o arco substituído encontra vértices da triangulação e garantir compatibilidade nas fronteiras entre 2-símplices.

Não contamos ainda quantas configurações combinatórias distintas existem: isso depende da posição relativa do 2-simplexo e das arestas do enlace, e não foi estabelecido pela fonte nem por uma enumeração independente neste estudo.

## 5.2. Separação entre duas abordagens

A classificação em seis configurações apresentada por Cattabriga–Francaviglia pertence à análise de projeções de \(\Delta\)-moves. Ela não é, sem uma correspondência demonstrada, uma classificação dos disk moves triangulados de Kawauchi. As duas provas podem ser comparadas, mas seus casos não devem ser identificados por semelhança verbal.

## 5. Auditoria lógica da prova

É importante distinguir o que a fonte demonstra de forma explícita e o que deixa em forma de inspeção local.

- A equivalência entre tipo topológico, tipo combinatório e isotopia ambiente está demonstrada no Teorema A.3, com dependências em aproximação PL e vizinhanças regulares.
- A passagem de disk moves para movimentos sobre 2-símplices está explicitada no início da prova do Teorema A.4.
- A passagem de cada 2-simplexo a uma sequência de movimentos de Reidemeister é descrita por Kawauchi como uma verificação local (“easy to check”), sem decompor no texto todas as configurações possíveis em desenhos. O quadro de eventos da Seção 5.1 organiza as obrigações para uma reconstrução, mas ainda não as prova.
- A finitude decorre da sequência finita de disk moves e da triangulação finita de cada disco.
- A prova cobre enlaces poligonais tame em posição regular; não se estende a embeddings selvagens.

**Conclusão de rigor:** a prova publicada está identificada e seu encadeamento lógico foi reconstituído. Nossa exposição ainda não é uma prova visual autônoma de todos os casos locais: para isso, será necessário produzir figuras próprias e verificar explicitamente as variantes de sobre/baixo de cada 2-simplexo. Não esconderemos essa dependência sob a expressão “é fácil ver”.

## 6. Relação com a abordagem por movimentos triangulares

A abordagem de Cattabriga–Francaviglia utiliza subdivisões e \(\Delta\)-moves para formular a equivalência PL e depois classifica seis configurações da projeção de um \(\Delta\)-move. Kawauchi utiliza disk moves e, em seguida, triangula os discos em 2-símplices.

As duas abordagens são compatíveis em espírito — ambas reduzem uma alteração espacial a operações PL locais —, mas não são idênticas na formulação. A demonstração aqui adotada segue diretamente o Teorema A.4 de Kawauchi e não depende do lema de equivalência por \(\Delta\)-moves do Teorema 2.2.9 de Cattabriga–Francaviglia.

## 8. Comparação com a prova suave por transversalidade

Queffelec apresenta uma prova de Reidemeister por transversalidade multijatos para famílias suaves \(f_t:S^1\hookrightarrow\mathbb R^3\). O argumento organiza as falhas de regularidade da projeção em três tipos:

- falha de imersão da projeção em um ponto simples, que produz localmente uma cúspide e, ao atravessar o parâmetro excepcional, o movimento I;
- ponto triplo da projeção, isolado no parâmetro, que produz o movimento III após controlar as alturas das três ramas;
- tangência de dois ramos em um ponto duplo, que produz o movimento II.

Fora desses parâmetros excepcionais, a projeção permanece um diagrama regular e varia por isotopia planar. O texto também verifica que não há outros tipos genéricos de evento: pontos duplos transversais apenas se transportam; pontos simples sem falha de imersão também; multiplicidades maiores são excluídas por codimensão.

**Limite da comparação:** Queffelec trabalha com mapas suaves e usa transversalidade de multijatos. Não se pode aplicar diretamente esse teorema a uma família PL sem justificar uma suavização ou uma aproximação relativa aos extremos que preserve a classe de isotopia e controle a projeção. Portanto, esta fonte fortalece a compreensão dos modelos locais e oferece um roteiro de prova, mas não fecha a reconstrução PL de Kawauchi.

Referência completa: H. Queffelec, “Reidemeister’s theorem using transversality”, *Bulletin of the Australian Mathematical Society* 111 (2025), no. 2, 356–367, DOI 10.1017/S0004972724000844; preprint arXiv:2406.18203.

## 9. Auditoria da possível ponte por suavização relativa

Uma alternativa seria tentar suavizar a família PL inteira e aplicar a prova suave de Queffelec. É necessário separar três afirmações:

1. **Suavizar um enlace poligonal isolado.** Os vértices de um enlace poligonal podem ser arredondados em pequenas vizinhanças disjuntas, desde que essas vizinhanças não encontrem arestas não incidentes. O arredondamento suficientemente pequeno preserva o tipo do enlace.
2. **Suavizar uma isotopia de enlaces.** Isso exige uma aproximação da família \(F:S^1\times I\to\mathbb R^3\), não apenas dos enlaces em \(t=0\) e \(t=1\). A aproximação deve manter cada fatia um embedding e controlar a condição de extremos.
3. **Preservar os diagramas regulares dos extremos.** Mesmo que a família espacial seja suavizada, é preciso assegurar que os diagramas dos extremos permaneçam os diagramas originais, ou ao menos sejam ligados a eles por isotopias planares explicitamente controladas.

A primeira afirmação é uma construção local padrão. Ela não implica automaticamente a segunda ou a terceira. Em particular, não usamos a expressão “suavização relativa” como se fosse um teorema já provado para a família específica de disk moves.

### Lema que seria suficiente

Seria suficiente estabelecer um lema com as seguintes hipóteses e conclusão:

Se \(F:S^1\times I\to\mathbb R^3\times I\) é uma concordância PL level-preserving entre dois enlaces poligonais tame \(L_0,L_1\), então existe uma família suave de embeddings \(G_t:S^1\to\mathbb R^3\), constante nos extremos após parametrizações adequadas, cujos extremos são suavizações locais de \(L_0,L_1\), e tal que cada \(G_t\) representa a mesma isotopia de enlaces.

**Estado:** esse lema não foi demonstrado nesta pesquisa, e ainda não foi localizada uma referência consultada que o enuncie exatamente com essas condições. Não o utilizamos como resultado.

### Decisão metodológica

Não forçaremos a ponte suave-PL. Para fechar a exposição PL, a rota mais segura é reconstruir diretamente o argumento de Kawauchi para cada disk move triangulado: definir uma família PL explícita no entorno de cada 2-simplexo, estudar sua projeção em posição geral por subdivisão e perturbação PL, e verificar os eventos e os dados de sobre/baixo. A prova suave de Queffelec ficará como comparação independente.

Uma fonte introdutória consultada, Manturov, *Knot Theory*, 2ª ed. (2018), §2.1, descreve a aproximação de nós suaves por linhas poligonais e ressalta que a aproximação precisa ser suficientemente boa para que um pequeno arredondamento preserve a classe de isotopia. Isso sustenta apenas a cautela sobre suavização de um objeto, não o lema relativo de famílias acima.

## 10. Rota direta por movimentos triangulares elementares

A auditoria encontrou uma alternativa à suavização relativa: decompor a isotopia PL em movimentos triangulares e estudar diretamente a projeção de cada movimento.

### 10.1. Movimento elementar

A operação básica substitui uma aresta \([A,B]\) de um enlace poligonal por duas arestas \([A,C]\cup[C,B]\), onde o triângulo \(\Delta=[A,B,C]\) satisfaz a condição de não encontrar as demais arestas do enlace (exceto nas incidências previstas na fronteira). A operação inversa remove o vértice \(C\).

A condição de disjunção é essencial: sem ela, a substituição pode não definir um movimento elementar admissível. Uma isotopia PL pode ser decomposta em um número finito de operações desse tipo, após subdivisões apropriadas; essa é a estrutura usada em exposições PL do teorema.

### 10.2. Projeção do triângulo

Fixe uma direção de projeção genérica para o enlace e para o triângulo do movimento. Há duas situações geométricas iniciais:

- a projeção do triângulo tem dimensão 2: sua imagem é um triângulo plano não degenerado;
- a projeção do triângulo tem dimensão menor: a imagem é um segmento ou ponto, caso degenerado que deve ser evitado por escolha genérica da direção, ou tratado por uma perturbação da direção.

No caso não degenerado, outras arestas do enlace podem projetar-se sobre o interior do triângulo, embora no espaço sejam disjuntas do triângulo. A ordem de altura determina quais ramos passam por cima e por baixo. A análise diagramática precisa subdividir o triângulo projetado de modo que cada região contenha apenas uma configuração simples de ramos projetados.

### 10.3. O que as fontes efetivamente dão

Yetter, *Functorial Knot Theory* (World Scientific, 2001), capítulo 2, discute a prova PL e a necessidade de subdividir movimentos triangulares para evitar projeções intermediárias não regulares; também descreve como escolher subdivisões próximas ao novo arco. A exposição consultada está em uma cópia digital do livro e deve ser conferida contra uma edição editorial antes de fixar paginação bibliográfica.

Ciurca et al., *Knot for Knovices* (2019), §2.1, apresenta uma prova para enlaces poligonais: reduz a isotopia a uma substituição de aresta por dois lados de triângulo e subdivide a região projetada em quatro tipos de peças; a fonte deixa os desenhos detalhados como exercício. Portanto, confirma a estratégia, mas não fornece uma classificação autônoma pronta para ser copiada.

Uma exposição de Manturov, *Knot Theory* (CRC Press, 2004), descreve o movimento elementar \([A,B]\mapsto[A,C]\cup[C,B]\) sob a condição de que o triângulo não intercepte outras arestas. A referência serve como confirmação da definição do movimento, não como prova completa da classificação diagramática.

### 10.4. Lema local que falta

Para cada movimento triangular admissível \(\Delta\), precisamos demonstrar:

1. existe uma subdivisão finita de \(\Delta\) e uma escolha genérica da direção de projeção para que os diagramas nos extremos de cada submovimento sejam regulares;
2. em cada submovimento, a mudança do diagrama é uma isotopia planar ou uma sequência finita de movimentos RI, RII e RIII;
3. as informações de sobre/baixo são determinadas pela posição espacial dos segmentos e não são perdidas na projeção;
4. as subdivisões escolhidas para movimentos triangulares consecutivos são compatíveis, ou podem ser refinadas a uma subdivisão comum.

**Cuidado lógico:** dizer que a projeção do triângulo tem quatro tipos de peças não é suficiente sem definir precisamente os tipos, mostrar que cobrem todas as configurações e desenhar as sequências de movimentos correspondentes. A enumeração ainda não foi feita nesta pesquisa.

### 10.5. Estado

A rota PL direta está melhor delimitada e apoiada por fontes independentes. Não fechamos o lema local nem a prova completa. A próxima tarefa é formalizar a posição relativa dos segmentos projetados em relação ao triângulo e produzir uma classificação finita verificável, com diagramas e dados de altura.

## 11. Reconstrução explícita dos quatro tipos de triângulos

Foi localizada uma exposição mais detalhada em V. V. Prasolov e A. B. Sossinsky, *Knots, Links, Braids and 3-Manifolds*, §1.7, pp. 11–12. Ela fornece precisamente a classificação que faltava no nosso texto. A formulação abaixo reconstrói o argumento com notação uniforme; não substitui as figuras da fonte.

### 11.1. Preparação nos extremos do triângulo

Considere o movimento elementar
\[
[AB]\longmapsto[AC]\cup[CB],
\]
com o interior do triângulo espacial \(\Delta=[ABC]\) disjunto do enlace. Sejam \(DA\) e \(BE\) as arestas adjacentes que chegam a \(A\) e partem de \(B\).

Podemos supor que as projeções de \(DA\) e \(BE\) não entram no interior do triângulo projetado. Se uma delas entra, escolhe-se um ponto \(A'\) (ou \(B'\)) suficientemente próximo sobre a aresta adjacente e aplica-se um movimento \(\Omega_1\) local, como na construção da fonte. Isso substitui o triângulo por um menor sem a aresta incidente entrando nele. A redução é importante: os quatro tipos abaixo classificam o interior do triângulo após essa preparação, e não dispensam o possível movimento I usado na preparação.

### 11.2. Ramos projetados e informação de altura

Projete o enlace no plano de \(\Delta\), em posição geral, e denote por \(L_0\) a projeção. Como \(\operatorname{int}\Delta\cap L=\varnothing\) no espaço, cada componente de \(L_0\cap\operatorname{int}\Delta\) corresponde a um ramo espacial que está inteiramente acima ou inteiramente abaixo do plano de \(\Delta\) enquanto sua projeção atravessa a região. Chamaremos esses ramos de **superiores** e **inferiores**.

A subdivisão do triângulo projetado é escolhida de modo que os lados dos pequenos triângulos não contenham vértices de \(L_0\) no interior da região. Cada peça pequena pode ser classificada por sua interseção com \(L_0\):

- **Tipo I — cruzamento:** a peça contém um único cruzamento transversal de \(L_0\); os dois ramos do cruzamento atravessam a peça e encontram apenas dois lados da peça.
- **Tipo II — vértice:** a peça contém exatamente um vértice de \(L_0\) e porções das duas arestas incidentes a esse vértice.
- **Tipo III — ramo simples:** a peça contém parte de uma única aresta de \(L_0\), sem vértices nem cruzamentos.
- **Tipo IV — vazio:** o interior da peça não encontra \(L_0\).

A existência de uma subdivisão finita desse tipo decorre de haver apenas finitos vértices e cruzamentos no diagrama poligonal: isolam-se primeiro, em interiores disjuntos, pequenas peças em torno de cada cruzamento e de cada vértice; triangula-se depois a região restante, que contém apenas arcos simples ou regiões vazias. A escolha deve ser genérica para evitar vértices sobre lados e coincidências de fronteira.

### 11.3. Efeito de cada tipo

Executamos o movimento através das peças pequenas, uma de cada vez. Em cada peça, a posição espacial do triângulo móvel relativamente aos ramos projetados determina se ele passa por cima ou por baixo. Essa escolha fixa os dados de sobre/baixo no diagrama resultante.

| Tipo | Conteúdo da peça | Efeito diagramático |
|---|---|---|
| I | Um cruzamento de dois ramos | Movimento \(\Omega_3\) |
| II | Um vértice de um ramo | Movimento \(\Omega_2\) ou isotopia planar |
| III | Um ramo sem vértice | Movimento \(\Omega_2\) ou isotopia planar |
| IV | Nenhum ramo | Isotopia planar |

A correspondência é a classificação explícita de Prasolov–Sossinsky, §1.7. A descrição em palavras não determina sozinha a orientação do movimento nem todas as variantes de sobre/baixo: estas são determinadas pelo fato de o triângulo móvel passar abaixo de todos os ramos superiores e acima de todos os inferiores. As figuras da fonte ilustram as variantes.

**Observação importante:** nessa decomposição, o movimento \(\Omega_1\) não é um quinto tipo de peça interior. Ele pode ser necessário na preparação para retirar uma aresta incidente que entra no triângulo. Os quatro tipos interiores produzem \(\Omega_3\), \(\Omega_2\) ou isotopia planar.

### 11.4. Controle de exaustividade e limites da reconstrução

A classificação é exaustiva sob as hipóteses de posição geral e da preparação dos extremos: uma peça pequena contém ou um cruzamento, ou um vértice, ou um trecho simples de aresta, ou nenhum trecho do diagrama. A finitude decorre da finitude combinatória do diagrama e da triangulação finita da região.

Ainda devemos conferir, em desenhos próprios, todas as variantes de altura e orientação dos tipos I–III e explicitar o refinamento quando a fronteira de uma peça encontra a fronteira do triângulo maior. A tabela resume o resultado publicado, mas não é apresentada como uma enumeração independente de todos os desenhos possíveis.

## 12. Auditoria local do Tipo I: o cruzamento e as três ordens de altura

Esta seção detalha o caso mais delicado da classificação triangular. O objetivo é explicitar por que uma peça que contém um cruzamento produz um movimento \(\Omega_3\), e quais são as possibilidades de altura.

### 12.1. Modelo coordenado

Escolha coordenadas afins no espaço de modo que o plano do triângulo seja \(z=0\), e que a projeção local seja a projeção \((x,y,z)\mapsto(x,y)\). Em uma vizinhança pequena do cruzamento projetado, os dois ramos podem ser escritos, após uma mudança de coordenadas no plano, como

\[
\gamma_1(s)=(s,0,h_1(s)),\qquad
\gamma_2(t)=(0,t,h_2(t)),
\]

com \(h_1(0)\ne h_2(0)\). A desigualdade é precisamente o dado de sobre/baixo no cruzamento. Como nenhum dos ramos encontra o disco triangular, os trechos que atravessam a peça permanecem de um lado ou do outro do plano \(z=0\). Assim, localmente, os sinais de \(h_1\) e \(h_2\) relativamente a zero são constantes.

O movimento elementar faz o arco móvel passar através da vizinhança do cruzamento. No filme projetado, o arco móvel e os dois ramos formam o evento de três ramos cuja projeção coincide num ponto. Esse é o modelo de Reidemeister III.

### 12.2. As três posições possíveis do arco móvel

Como \(h_1(0)\ne h_2(0)\), e ambos são não nulos, a altura do arco móvel \(z=0\) ocupa uma das três posições relativas à ordem vertical dos dois ramos:

1. **Arco móvel abaixo dos dois ramos:** \(0<h_1(0)<h_2(0)\), ou a desigualdade análoga após inverter a orientação vertical.
2. **Arco móvel entre os dois ramos:** \(h_1(0)<0<h_2(0)\), ou a ordem inversa.
3. **Arco móvel acima dos dois ramos:** \(h_1(0)<h_2(0)<0\), ou a desigualdade análoga com a orientação vertical invertida.

Em cada situação há uma ordem total das três alturas. O movimento de Reidemeister III admite exatamente essas três posições do terceiro ramo em relação ao par que já se cruza: ele pode ser o ramo inferior, intermediário ou superior. A ordem total é preservada durante a isotopia espacial; o que muda é a apresentação projetada antes e depois do evento.

### 12.3. O que esta verificação prova — e o que não prova

A análise mostra que não há uma quarta posição vertical qualitativamente distinta para o ramo móvel: como as três alturas são distintas, sua ordem é uma das seis permutações, equivalentes às três posições do ramo móvel após fixar qual dos dois ramos do cruzamento está acima. Isso controla o dado de sobre/baixo do evento RIII.

Ela não substitui a verificação completa da parametrização do movimento triangular: ainda é preciso escolher a direção do deslocamento do arco móvel, conferir a vizinhança na qual ocorre o evento e mostrar que fora dela o diagrama varia por isotopia planar. Tampouco classifica por si só as orientações dos três ramos; as orientações podem ser revertidas independentemente e não alteram o tipo não orientado do movimento, mas devem ser desenhadas se o material didático exigir todos os diagramas orientados.

**Resultado local registrado:** no Tipo I, o cruzamento dos dois ramos fornece o par cuja ordem de altura já está fixada; o arco móvel pode estar abaixo, entre ou acima deles. Cada uma dessas possibilidades é um dos três posicionamentos do terceiro ramo no movimento \(\Omega_3\). A conclusão é uma verificação local do dado de altura, não ainda uma prova global completa do lema triangular.

### 12.4. Modelo explícito de filme para o evento \(\Omega_3\)

Podemos tornar o evento projetado explícito, sem depender apenas de um desenho. No espaço \(\mathbb R^3\), considere três ramos locais parametrizados por

\[
\begin{aligned}
\gamma_1(s)&=(s,0,a),\\
\gamma_2(s)&=(0,s,b),\\
\gamma_3(s;t)&=(s,s-t,0),
\end{aligned}
\qquad a,b\in\mathbb R\setminus\{0\},\quad a\ne b.
\]

A projeção é \(\pi(x,y,z)=(x,y)\). Os ramos \(\gamma_1\) e \(\gamma_2\) têm um cruzamento projetado fixo na origem. Para \(t\ne0\), o ramo \(\gamma_3(\,\cdot\,;t)\) cruza a projeção de \(\gamma_1\) no ponto \((t,0)\) e a de \(\gamma_2\) no ponto \((0,-t)\). Em \(t=0\), os três cruzamentos projetados coincidem na origem: é o único instante singular do filme local.

No espaço, os três ramos permanecem disjuntos: \(\gamma_1\) tem altura \(a\), \(\gamma_2\) tem altura \(b\), e \(\gamma_3\) tem altura zero. Como \(a,b\) são não nulos e distintos, não há colisão espacial nem mudança de sobre/baixo durante o filme. Quando \(t\) muda de sinal, a ordem dos dois cruzamentos de \(\gamma_3\) com os ramos fixos se inverte ao longo de \(\gamma_3\); o cruzamento entre \(\gamma_1\) e \(\gamma_2\) permanece. Essa troca é exatamente a configuração local do movimento \(\Omega_3\).

Para manter o modelo dentro de uma peça triangular finita, basta restringir os parâmetros a intervalos compactos suficientemente grandes e escolher \(|t|\) pequeno, de modo que os três cruzamentos permaneçam no interior da peça. A construção é local; as extremidades dos ramos são mantidas fora da vizinhança crítica e ligadas ao restante do diagrama sem alteração.

### 12.5. As seis ordens de altura

O modelo não exige escolher previamente qual dos dois ramos fixos está acima. Há seis ordens possíveis para as alturas distintas \(0,a,b\):

\[
a<b<0,\quad a<0<b,\quad b<a<0,\quad
0<a<b,\quad 0<b<a,\quad b<0<a.
\]

Em cada caso, a informação de sobre/baixo é a ordem total das três alturas. A família parametrizada acima continua válida, pois só exige \(a\ne0\), \(b\ne0\) e \(a\ne b\). Assim, ela cobre as seis permutações, não apenas as três posições do ramo móvel em relação ao par fixo.

A distinção é útil: há três posições possíveis para o ramo móvel relativamente ao par (abaixo, entre, acima), mas, se também distinguirmos qual ramo fixo está acima do outro, obtemos seis ordens totais.

**Conclusão local:** o modelo fornece um filme explícito com um único instante de triplo ponto projetado, sem interseção espacial, e mostra a troca da ordem dos dois cruzamentos ao longo do terceiro ramo. Ele verifica o mecanismo geométrico do movimento RIII em todas as ordens estritas de altura. Não demonstra, por si só, que toda peça de Tipo I pode ser colocada nessa forma por isotopia planar relativa à fronteira; essa normalização é parte do lema de redução ainda pendente.

## 13. Normalização local do Tipo I e primeiro modelo do Tipo II

### 13.1. Normalização planar do cruzamento (Tipo I)

Seja \(p\) um cruzamento transversal isolado no interior de uma peça triangular. Em uma vizinhança suficientemente pequena de \(p\), o diagrama é a união de dois arcos suaves (ou segmentos poligonais após subdivisão) cujas tangentes são linearmente independentes.

No caso suave, o teorema da função inversa permite escolher coordenadas locais \((u,v)\) nas quais os dois arcos são os eixos \(u=0\) e \(v=0\). No caso PL, subdividem-se os dois arcos no ponto de cruzamento; como os segmentos são não paralelos, uma transformação linear invertível leva suas direções às direções coordenadas. Portanto, a configuração projetada de um cruzamento transversal isolado é localmente equivalente, por homeomorfismo (linear no caso PL), ao modelo de cruzamento de eixos usado na seção 12.

A informação de sobre/baixo não é alterada por essa mudança de coordenadas: ela é um dado independente, determinado pelas alturas espaciais dos dois ramos. A normalização planar, portanto, reduz a geometria projetada do Tipo I ao modelo local, preservando a informação de cruzamento.

**Limite:** essa normalização vale numa vizinhança do cruzamento. Para usá-la na peça triangular inteira, é necessário compatibilizar a vizinhança com os quatro pontos em que os ramos encontram a fronteira da peça. Não afirmamos ainda essa extensão relativa à fronteira.

### 13.2. Tipo II: modelo de tangência que gera dois cruzamentos

O modelo planar padrão para o nascimento ou desaparecimento de um par de cruzamentos é

\[
C_0(s)=(s,0,1),\qquad
C_1(s;t)=(s,s^2-t,0).
\]

A projeção \((x,y,z)\mapsto(x,y)\) produz a reta \(y=0\) e a parábola \(y=s^2-t\). Para \(t>0\), há dois cruzamentos, em \(s=\pm\sqrt t\); para \(t<0\), não há cruzamentos; em \(t=0\), ocorre uma tangência quadrática na origem.

No espaço, as duas curvas permanecem disjuntas porque suas alturas são respectivamente \(1\) e \(0\). Logo, a família descreve uma criação/aniquilação de dois cruzamentos sem colisão espacial: o evento é Reidemeister II. As duas interseções têm dados de sobre/baixo coerentes, pois o ramo \(C_0\) está acima do ramo \(C_1\) durante toda a família.

Esse modelo explica o mecanismo diagramático que pode aparecer numa peça do Tipo II quando a passagem do vértice e dos dois segmentos incidentes produz uma tangência entre dois ramos projetados. A alternativa de isotopia planar corresponde ao caso em que a passagem não cria nem elimina um par de interseções.

**Limite:** a parametrização é um modelo local genérico de tangência, não uma identificação automática de toda peça Tipo II com essa forma. Para concluir a classificação geométrica da peça, ainda é necessário relacionar os dois braços incidentes ao vértice e a trajetória do triângulo móvel, com a fronteira fixada. A fonte Prasolov–Sossinsky afirma \(\Omega_2\) ou isotopia planar; a redução detalhada da peça a esta parametrização permanece a demonstrar.

### 13.3. Distinção entre os tipos II e III

A diferença combinatória está no conteúdo da peça antes do movimento:

- Tipo II contém um vértice do diagrama e os dois trechos incidentes; a passagem pode alterar a maneira como esses dois trechos se encontram com o ramo que delimita a peça.
- Tipo III contém apenas um trecho interior de uma aresta, sem vértice; a passagem é ao longo de um ramo simples.

Ambos podem produzir um par de cruzamentos (RII) ou apenas uma deformação planar. A classificação da fonte não autoriza concluir que sempre ocorre RII: a escolha de altura e o modo como o arco móvel atravessa a peça distinguem os casos.

## 14. Tipo III: ramo simples e possibilidade de \(\Omega_2\)

### 14.1. Modelo local

Numa peça do Tipo III há um trecho de uma única aresta do diagrama projetado, sem vértice nem cruzamento. Escolhendo coordenadas no plano, podemos tomar esse trecho como o eixo \(y=0\). A passagem do arco do enlace que está sendo movido pode, em uma situação genérica, ser representada localmente pela família

\[
\eta_0(s)=(s,0,1),\qquad
\eta_1(s;t)=(s,s^2-t,0).
\]

A primeira curva representa o ramo simples já presente; a segunda, o ramo do enlace que atravessa a região durante o movimento. As alturas distintas garantem que os ramos espaciais não se encontrem. Na projeção, para \(t>0\) há dois cruzamentos transversais, para \(t=0\) há uma tangência quadrática e para \(t<0\) não há cruzamentos. A passagem pelo instante \(t=0\) é um movimento \(\Omega_2\).

A forma algébrica é a mesma do modelo da seção 13.2, mas a interpretação combinatória é diferente: no Tipo II, a peça contém um vértice do diagrama fixo; no Tipo III, contém apenas um trecho regular de uma aresta. O mesmo evento genérico de tangência pode aparecer em contextos distintos da subdivisão.

### 14.2. Quando ocorre apenas isotopia planar

Se, durante a passagem, o arco móvel não fica tangente à projeção do ramo simples, e as interseções projetadas não nascem nem desaparecem, a família de diagramas permanece regular nesse intervalo. Uma família contínua de curvas imersas com cruzamentos transversais persistentes e sem coincidência tripla fornece uma isotopia planar do diagrama; as informações de sobre/baixo permanecem constantes porque não há colisão espacial.

Portanto, a alternativa “\(\Omega_2\) ou isotopia planar” tem uma leitura local precisa:

- tangência quadrática entre dois ramos projetados, com nascimento/aniquilação de um par de cruzamentos: \(\Omega_2\);
- ausência de evento singular do mapa de projeção: isotopia planar.

### 14.3. Limite da redução

O modelo identifica os dois mecanismos possíveis, mas não prova ainda que a passagem de qualquer peça do Tipo III possa ser perturbada, relativamente à fronteira, para uma dessas duas situações sem introduzir outros eventos. Para fechar essa etapa será necessário explicitar a função de altura do arco móvel sobre a peça, controlar os pontos em que ele encontra a fronteira e demonstrar que a perturbação pode ser feita sem alterar os movimentos triangulares vizinhos.

## 15. Lema de subdivisão relativa à fronteira: separação das peças

A pendência comum aos Tipos I–III não é apenas desenhar os modelos locais: é garantir que a região triangular admite uma subdivisão finita que isole cruzamentos, vértices e ramos simples, sem perder o controle da fronteira externa. Nesta seção provamos essa parte combinatória da redução.

### 15.1. Hipóteses

Seja \(T\subset\mathbb R^2\) um triângulo compacto e seja \(G\subset T\) um grafo PL finito, obtido pela interseção do diagrama projetado com \(T\), depois de uma perturbação em posição geral. Supomos:

1. nenhum vértice de \(G\) está em \(\partial T\);
2. os cruzamentos interiores são duplos e transversais;
3. não há sobreposição de arestas nem coincidência de trechos;
4. \(G\cap\partial T\) é finito e transversal, e esses pontos são tratados como vértices da subdivisão da fronteira.

Os vértices de \(G\) incluem os vértices originais do diagrama, os cruzamentos projetados e os pontos de encontro com \(\partial T\).

### 15.2. Lema de isolamento

**Lema.** Sob as hipóteses acima, existe uma subdivisão PL finita de \(T\), relativa à sua fronteira, cujas peças triangulares têm interiores de um dos seguintes tipos:

- contêm exatamente um cruzamento de \(G\), com os dois ramos atravessando a peça;
- contêm exatamente um vértice ordinário de \(G\) e os dois trechos incidentes;
- encontram um único trecho aberto de uma aresta de \(G\), sem vértice ou cruzamento;
- não encontram \(G\).

**Demonstração.** Como \(G\) é um grafo PL finito, seu conjunto \(V\) de vértices e cruzamentos é finito. Escolhem-se em torno de cada ponto interior de \(V\) pequenos discos PL fechados, dois a dois disjuntos e contidos no interior de \(T\). Os discos em torno dos cruzamentos são escolhidos de modo que contenham somente os dois ramos incidentes; os discos em torno dos vértices ordinários contêm somente as arestas incidentes a esse vértice. Os raios podem ser escolhidos menores que a distância positiva entre os pontos distintos de \(V\), e menores que a distância dos vértices interiores à fronteira.

Após remover os interiores desses discos, os trechos restantes de \(G\) são uma união finita de arcos PL compactos, dois a dois disjuntos. De fato, quaisquer interseções entre ramos teriam de ser vértices ou cruzamentos, já removidos; a ausência de sobreposição exclui interseções ao longo de segmentos. Para cada arco restante escolhe-se uma vizinhança PL estreita, em forma de faixa, de modo que as faixas sejam duas a duas disjuntas e não encontrem os discos já escolhidos. Isso é possível porque há um número finito de arcos compactos disjuntos, logo a distância entre cada par é positiva.

Os discos em torno dos cruzamentos e vértices são mantidos como peças singulares triangulares, e não subdivididos em triângulos menores que poderiam separar o ponto singular da configuração que se quer isolar. Escolhem-se suas fronteiras de modo que cada cruzamento tenha exatamente quatro interseções com a fronteira da peça, duas por ramo, e cada vértice ordinário tenha apenas os dois trechos incidentes. Essas peças são triangulares por construção e contêm uma única configuração singular. O fecho da região restante é então cortado pelas faixas estreitas em torno dos arcos regulares. Cada faixa é subdividida em peças triangulares pequenas, cada uma encontrando somente um trecho simples do arco central correspondente. A região complementar às faixas e às peças singulares não contém pontos de \(G\) no interior e pode ser triangulada sem acrescentar pontos de \(G\). Refinamentos nas arestas comuns fazem coincidir as subdivisões adjacentes. Na fronteira externa, incluem-se como vértices todos os pontos de \(G\cap\partial T\) e preserva-se a subdivisão induzida. Como todas as operações são finitas, obtém-se uma subdivisão PL finita de \(T\), relativa à fronteira, com os quatro tipos descritos. \(\square\)

### 15.3. Alcance exato do lema

O lema demonstra a existência da subdivisão geométrica que separa os cruzamentos, os vértices e os ramos simples. Ele torna rigorosa a parte de exaustividade combinatória da construção dos quatro tipos, sob as hipóteses de posição geral.

Ele **não** demonstra que mover o triângulo através de cada peça produz, relativamente à sua fronteira, apenas a sequência local indicada na tabela de Prasolov–Sossinsky. Em particular, continuam pendentes:

1. a extensão de cada modelo local às bordas da peça, com os pontos de entrada e saída fixados;
2. a verificação de que a altura do triângulo móvel em relação aos ramos superiores e inferiores permanece compatível durante cada submovimento;
3. a compatibilidade temporal entre movimentos em peças adjacentes, sobretudo ao atravessar arestas comuns da triangulação;
4. o tratamento dos pontos \(G\cap\partial T\) e das arestas adjacentes ao triângulo maior, incluindo a preparação por \(\Omega_1\) quando necessária.

Portanto, a subdivisão finita e a cobertura pelos quatro tipos estão demonstradas; a passagem de cada peça a uma sequência de movimentos de Reidemeister ainda requer o lema local relativo à fronteira.

## 16. Tipo III: lema de filme relativo à fronteira

A seção estabelece uma redução **condicional**, formulada com as hipóteses que precisam ser verificadas quando a faixa de Tipo III é produzida pelo movimento triangular. A vantagem é separar a análise local do controle global das peças vizinhas.

### 16.1. Lema do filme regular de uma faixa

Seja \(Q\) um disco PL (uma faixa retangular é suficiente) e sejam \(a\subset Q\) um arco PL fixo e \(b_t\subset Q\), \(t\in[0,1]\), uma família de arcos PL móveis. Supomos:

1. os extremos de \(b_t\) são fixos em dois pequenos intervalos de \(\partial Q\), e a família é constante em colares desses extremos;
2. \(b_t\) não encontra \(\partial Q\) em outros pontos;
3. os levantamentos espaciais de \(a\) e \(b_t\) são disjuntos para todo \(t\), e a ordem de altura entre eles é constante;
4. para todo \(t\), exceto um conjunto finito de parâmetros, \(a\) e \(b_t\) são transversais nos cruzamentos projetados;
5. em cada parâmetro excepcional há exatamente uma tangência quadrática entre um trecho de \(a\) e um trecho de \(b_t\), sem vértices ou outros ramos na vizinhança crítica; não há tangências simultâneas.

Então os diagramas nos extremos \(t=0\) e \(t=1\) diferem por uma isotopia planar relativa aos colares da fronteira e por uma sequência finita de movimentos \(\Omega_2\). A sequência é finita porque há apenas um número finito de parâmetros excepcionais.

**Demonstração.** Nos intervalos de parâmetros sem tangências, a projeção é uma família de imersões com interseções transversais persistentes. Pela estabilidade local de interseções transversais, cada cruzamento se prolonga continuamente; como não há encontros com a fronteira, vértices ou tangências, a configuração combinatória não muda. A família fornece uma isotopia planar relativa aos colares fixos.

No modelo suave, uma tangência quadrática isolada pode ser escrita, após mudanças locais de coordenadas e reparametrização do parâmetro, como
\[
y_1(u)=0,\qquad y_2(u;t)=u^2-(t-t_0),
\]
ou com sinal invertido. Para um lado de \(t_0\) há dois cruzamentos transversais; no parâmetro crítico há tangência; no outro lado não há cruzamentos.

Para a categoria PL, a mesma mudança combinatória pode ser representada sem afirmar que a família é literalmente quadrática. Tome o ramo fixo \(a=\{(x,0):|x|\leq 1\}\) e um ramo móvel formado pelos dois segmentos que ligam o vértice \(v_t=(0,-t)\) aos pontos fixos \(p_-=(-1,1)\) e \(p_+=(1,1)\). Para \(t>0\), cada segmento cruza \(a\) uma vez; para \(t=0\), o vértice está sobre \(a\); para \(t<0\), o ramo móvel fica acima de \(a\) e não há cruzamentos. É o modelo PL de nascimento/aniquilação de um par. Elevando os dois ramos a alturas constantes distintas, por exemplo \(z=1\) para \(a\) e \(z=0\) para o ramo móvel, eles permanecem disjuntos no espaço e os dois cruzamentos têm a mesma informação de sobre/baixo.

Assim, no caso suave usa-se a forma quadrática; no caso PL usa-se a passagem de um vértice por uma aresta. Em ambos os casos, o evento diagramático é \(\Omega_2\). Como a ordem de altura dos levantamentos é constante, a informação de sobre/baixo é coerente. As vizinhanças críticas podem ser escolhidas disjuntas, pois os parâmetros excepcionais são finitos e isolados. Concatenando as isotopias regulares e os movimentos \(\Omega_2\), obtemos a sequência afirmada. \(\square\)

### 16.2. Aplicação possível à peça de Tipo III

Uma peça de Tipo III contém apenas um trecho regular do diagrama projetado. Se a passagem do triângulo pela peça puder ser expressa como uma família \(b_t\) que satisfaça todas as hipóteses do lema — em particular, fixação dos colares de fronteira, ausência de encontros adicionais com a fronteira e genericidade das tangências —, então a alteração do diagrama nessa faixa é uma sequência finita de isotopias planares e movimentos \(\Omega_2\).

O lema também explica o caso sem tangência: se não houver parâmetro excepcional, resta somente isotopia planar.

### 16.3. O que não foi deduzido

Não demonstramos ainda que a família geométrica induzida por **todo** movimento triangular de Tipo III satisfaz as hipóteses do lema. Em especial, falta construir a parametrização da passagem do triângulo que fixa os colares de fronteira e provar que uma perturbação genérica pode ser feita sem alterar as peças adjacentes. O lema não deve ser citado como se essa verificação já estivesse concluída.

## 17. Modelo PL de Tipo III com colares fixos

A parametrização anterior do evento RII foi útil para visualizar o nascimento de dois cruzamentos, mas seus segmentos junto aos extremos variavam com \(t\). Portanto, ela não satisfazia literalmente a hipótese de colares estacionários do lema da seção 16. Corrigimos isso aqui.

### 17.1. Construção explícita

No plano, tome o ramo fixo
\[
a=\{(x,0):-2\leq x\leq 2\}.
\]
Para cada \(t\in[-\tfrac12,\tfrac12]\), defina o ramo móvel \(b_t\) como a cadeia poligonal com vértices, nesta ordem,
\[
p_-=(-2,1),\quad r_-=(-1,1),\quad
v_t=(0,-t),\quad r_+=(1,1),\quad p_+=(2,1).
\]
Os segmentos \([p_-,r_-]\) e \([r_+,p_+]\) são independentes de \(t\). Assim, a família é literalmente constante em colares dos dois extremos. Além disso, \(b_t\) não encontra a fronteira do retângulo \(Q=[-2,2]\times[-1,1]\) em pontos adicionais, se os colares forem tomados em torno dos segmentos extremos e a faixa de movimento for considerada no interior apropriado de \(Q\).

Para \(t<0\), \(v_t\) está acima de \(a\), e \(b_t\) não cruza \(a\). Para \(t>0\), cada um dos segmentos \([r_-,v_t]\) e \([v_t,r_+]\) cruza \(a\) uma vez. Em \(t=0\), o vértice \(v_0\) está sobre \(a\). Portanto, ao atravessar \(t=0\), um par de cruzamentos aparece ou desaparece por uma passagem PL de vértice por aresta. Esse é o evento elementar PL correspondente a \(\Omega_2\).

Levantemos \(a\) ao plano espacial \(z=1\) e \(b_t\) ao plano \(z=0\). Como as alturas são distintas, os ramos espaciais são disjuntos para todo \(t\); nos dois cruzamentos, quando existem, \(a\) passa sempre por cima de \(b_t\). A informação de sobre/baixo é, assim, coerente.

### 17.2. O que o modelo prova — e o que não prova

O modelo prova diretamente que existe uma realização PL do evento RII com colares estacionários e alturas controladas. Ele elimina a lacuna específica do exemplo anterior quanto à fixação dos extremos.

Não prova, por si só, que a faixa obtida ao mover uma peça triangular de Tipo III possa ser identificada com este modelo por uma equivalência PL que preserve toda a fronteira da peça e as peças adjacentes. Essa identificação relativa continua sendo a obrigação geométrica pendente.

## 18. Lema de isotopia de arcos no disco, relativo à fronteira

A construção da seção 17 é um exemplo. Podemos formular um resultado mais geral para a faixa regular, sem exigir que a família dada originalmente já esteja em posição genérica.

### 18.1. Enunciado

Sejam \(Q\) um disco PL, \(a\subset Q\) um arco PL propriamente embutido e \(b_0,b_1\subset Q\) dois arcos PL propriamente embutidos, com os mesmos extremos \(q_-,q_+\in\partial Q\), distintos dos extremos de \(a\). Suponha que os arcos estejam em posição geral: interseções interiores finitas, transversais, sem vértices incidentes a \(a\), sem sobreposições e sem interseções na fronteira.

Então:

1. \(b_0\) e \(b_1\) são isotópicos em \(Q\) relativamente à fronteira;
2. a isotopia pode ser substituída por uma isotopia PL genérica relativa a uma vizinhança dos extremos;
3. durante essa isotopia genérica, a configuração de \(a\cap b_t\) só muda em um número finito de eventos locais de vértice-aresta ou aresta-aresta;
4. após uma perturbação local dos eventos PL, cada mudança de número de cruzamentos é um nascimento ou aniquilação de um par, isto é, um movimento \(\Omega_2\). Entre eventos, há isotopia planar.

### 18.2. Justificativa topológica do primeiro item

Um arco propriamente embutido divide o disco em duas regiões que são discos. Para dois arcos com os mesmos extremos, escolhe-se um homeomorfismo de cada uma das duas regiões complementares do primeiro arco para as regiões correspondentes do segundo, compatível nas fronteiras comuns. Colando os homeomorfismos obtém-se um homeomorfismo do disco que fixa \(\partial Q\) ponto a ponto e leva \(b_0\) em \(b_1\).

Pelo teorema de Alexander para o disco, um homeomorfismo do disco que fixa a fronteira ponto a ponto é isotópico à identidade relativamente à fronteira. Logo os arcos são isotópicos relativamente à fronteira. No contexto PL, as decomposições podem ser trianguladas e os mapas escolhidos PL após subdivisões finitas.

### 18.3. Generalidade da isotopia e eventos

A isotopia PL pode ser posta em posição geral relativamente ao arco fixo \(a\): subdividem-se os arcos e o parâmetro, preservam-se os colares dos extremos e perturbam-se os vértices interiores para evitar coincidências múltiplas, sobreposições e encontros com os vértices de \(a\). Como o complexo parâmetro-espaço é finito, há apenas um número finito de incidências críticas.

Em um evento elementar, um vértice de \(b_t\) passa transversalmente por uma aresta de \(a\), ou uma aresta de \(b_t\) passa por uma aresta de \(a\). Uma pequena alteração da parametrização local converte a descrição vértice-aresta em uma tangência PL padrão, sem modificar a configuração regular antes e depois do evento. Em ambos os lados, a diferença é a criação ou eliminação de dois pontos de interseção. Como os arcos são levantados em níveis distintos e a ordem de altura é mantida, o evento no diagrama é \(\Omega_2\). A ausência de eventos na fronteira decorre da fixação dos colares.

### 18.4. Limite de aplicação ao argumento triangular

O lema é aplicável quando a região regular do movimento triangular pode ser isolada como um disco \(Q\), com um arco fixo \(a\), um arco móvel \(b_t\), extremos comuns fixos e sem outras partes do diagrama entrando no interior. Ele fornece então a redução relativa à fronteira para essa faixa regular.

Não se conclui ainda que toda peça de Tipo III, com a sua configuração de altura e as peças adjacentes, satisfaz automaticamente essa hipótese de isolamento. Essa identificação deve ser feita na geometria tridimensional do movimento triangular, e não apenas no desenho plano.

## 19. Critério tridimensional de isolamento para a peça regular

A análise plana das seções 16–18 só representa um movimento de Reidemeister se a informação de altura nos cruzamentos for compatível. Esta seção explicita a condição tridimensional suficiente e separa o que decorre da disjunção do disco do que ainda precisa ser provado na decomposição global.

### 19.1. Lema local de lado constante

Seja \(D\) um disco PL propriamente embutido em uma bola \(B\), e seja \(\gamma\) um arco PL que não encontra \(D\). Suponha que uma subfaixa \(U\subset D\) tenha uma vizinhança produto \(N(U)\cong U\times[-\varepsilon,\varepsilon]\), com \(D\cap N(U)=U\times\{0\}\), e que a porção de \(\gamma\) relevante para a projeção esteja contida em \(N(U)\setminus D\), sem sair dessa vizinhança.

Como a porção considerada é conexa e não intersecta \(D\), ela está inteiramente em um dos dois lados:
\[
U\times(0,\varepsilon)\quad\text{ou}\quad U\times(-\varepsilon,0).
\]
Logo, ao longo de toda a porção, o sinal da coordenada normal ao disco é constante. Em qualquer projeção local que identifica \(U\) com o plano do disco, se a aresta móvel está em \(D\), o ramo fixo é sempre sobre ou sempre sob essa aresta. Se a família de arestas móveis é uma isotopia em \(D\) relativa aos colares e satisfaz o isolamento planar da seção 18, cada nascimento/aniquilação de um par de cruzamentos tem a informação de sobre/baixo coerente e é um movimento \(\Omega_2\).

**Observação.** A hipótese de confinamento em uma única vizinhança produto é essencial. A mera disjunção global \(\gamma\cap D=\varnothing\), sem controlar a porção relevante e a projeção, não autoriza concluir que toda a curva está num mesmo lado global do disco.

### 19.2. Aplicação condicional à peça de Tipo III

Para uma peça regular de Tipo III, o argumento desejado é:

1. escolher uma subfaixa \(U\) do disco triangular que contenha a região da projeção do ramo simples;
2. provar que o trecho espacial do ramo está contido numa vizinhança produto de \(U\), sem tocar o disco;
3. concluir pelo lema que o trecho permanece em um único lado do disco;
4. isolar a passagem da aresta móvel como isotopia de arcos no disco, fixa nos colares;
5. aplicar as seções 16 e 18 para obter apenas isotopias planares e movimentos \(\Omega_2\).

Os passos 2 e 4 são hipóteses geométricas a verificar para cada peça efetivamente produzida pela triangulação. Não são consequências automáticas do desenho projetado.

### 19.3. Condição de altura para o movimento \(\Omega_2\)

Em cada evento de nascimento/aniquilação, os dois cruzamentos devem ter a mesma relação de sobre/baixo. O lema 19.1 garante isso quando o ramo fixo permanece em um único lado da faixa do disco e o ramo móvel está contido no disco. Se o ramo fixo sair da vizinhança produto, atravessar o disco ou mudar de lado, o argumento não se aplica; tal situação exige subdivisão adicional ou análise de outro tipo.

### 19.4. Estado da prova

A condição tridimensional suficiente foi identificada e demonstrada localmente. Ainda não provamos que toda peça de Tipo III da construção de Prasolov–Sossinsky admite a subfaixa \(U\), a vizinhança produto e os colares fixos simultaneamente, nem que essas escolhas são compatíveis entre peças adjacentes. Portanto, a classificação de Tipo III segue **condicional** até a verificação dessas condições na geometria da triangulação específica.

## 20. Faixa tubular sobre um ramo simples: separação quantitativa

A hipótese abstrata de vizinhança produto da seção 19 pode ser obtida automaticamente no **núcleo compacto** de uma peça regular, desde que a projeção do ramo seja um arco simples e o levantamento não toque o disco. O cuidado com as extremidades é essencial.

### 20.1. Lema do núcleo afastado

Seja \(D\subset\mathbb R^3\) um disco PL contido no plano \(z=0\). Seja
\[
\gamma:[0,1]\longrightarrow\mathbb R^3,\qquad
\gamma(s)=(x(s),y(s),h(s)),
\]
um arco PL tal que:

1. a projeção \(p\circ\gamma(s)=(x(s),y(s))\) é um arco PL simples;
2. existe \(0<\eta<1/2\) tal que \(p\circ\gamma([\eta,1-\eta])\subset\operatorname{int}(D)\);
3. \(h(s)\ne0\) para todo \(s\in[\eta,1-\eta]\).

Então existe \(\delta>0\) tal que
\[
|h(s)|\geq\delta\qquad(\eta\leq s\leq1-\eta).
\]
Além disso, existe uma faixa PL estreita \(U\) em torno do arco projetado \(p\circ\gamma([\eta,1-\eta])\), contida em \(\operatorname{int}(D)\), e uma vizinhança produto \(U\times(-\delta/2,\delta/2)\) do plano \(z=0\) que não encontra o trecho espacial correspondente de \(\gamma\).

**Demonstração.** O intervalo \([\eta,1-\eta]\) é compacto e \(h\) é contínua e nunca nula nele. Logo \(|h|\) atinge um mínimo positivo \(\delta\). Como a projeção do trecho é um arco simples compacto contido no interior de \(D\), sua distância à fronteira de \(D\) é positiva. Escolhe-se uma faixa PL \(U\) suficientemente estreita, ainda contida no interior do disco. O trecho espacial tem coordenada vertical de módulo pelo menos \(\delta\), logo não encontra \(U\times(-\delta/2,\delta/2)\). O sinal de \(h\) é constante no intervalo conexo, portanto o ramo permanece de um único lado do disco. \(\square\)

### 20.2. Consequência para a peça regular

O lema fornece, sem hipótese adicional de confinamento, a vizinhança produto para o núcleo de qualquer ramo simples cuja projeção esteja propriamente no interior da peça e cujo levantamento seja disjunto do disco. A condição de lado constante decorre também diretamente do fato de que \(h\) é contínua e não se anula no intervalo conexo.

Assim, no núcleo afastado das extremidades, a aresta móvel pode ser estudada em uma faixa planar estreita e o ramo fixo conserva a mesma informação de sobre/baixo. Se o movimento da aresta móvel for uma isotopia PL relativa às extremidades dessa faixa, a análise de eventos da seção 18 produz apenas isotopias planares e movimentos \(\Omega_2\).

### 20.3. Limite nas extremidades

O lema não trata os intervalos \([0,\eta]\) e \([1-\eta,1]\). Neles, a projeção pode alcançar a fronteira do triângulo e a separação vertical pode tender a zero se o ramo espacial encontrar a borda do disco nos pontos de entrada e saída. Não se pode estender o \(\delta\) positivo ao arco completo sem uma hipótese adicional.

Para fechar a peça triangular, é necessário construir colares nas extremidades em que o movimento seja estacionário, ou provar que os encontros com a fronteira são exatamente os pontos permitidos pela definição da peça e que não geram cruzamentos adicionais. Também é necessário verificar que a faixa escolhida não encontra outros ramos projetados. Essas condições de fronteira e de compatibilidade não são provadas pelo lema do núcleo.

### 20.4. Resultado parcial auditado

Fica demonstrada a existência de uma faixa tubular separadora para todo núcleo compacto de ramo simples que satisfaça as três hipóteses do lema. Isso elimina a necessidade de postular uma vizinhança produto no interior da peça.

A classificação completa do Tipo III continua pendente apenas depois desse núcleo: colares de entrada e saída, incidências na fronteira do triângulo e compatibilidade com as peças adjacentes. Não se afirma ainda que o lema, sozinho, feche a redução de toda peça.

## 21. Extensão da separação às extremidades da peça regular

A seção 20 isolou deliberadamente um núcleo compacto. Para a peça triangular efetiva, é possível fortalecer o resultado quando o ramo espacial completo que atravessa a peça é disjunto do disco, inclusive nos pontos cuja projeção pertence à fronteira do triângulo.

### 21.1. Lema com extremidades transversais

Seja \(D\subset\{z=0\}\) um triângulo fechado e seja
\[
\gamma:[0,1]\to\mathbb R^3,\qquad
\gamma(s)=(x(s),y(s),h(s))
\]
um arco PL. Suponha que:

1. \(p\circ\gamma\) seja um arco PL simples;
2. \(p\circ\gamma((0,1))\subset\operatorname{int}(D)\), e os extremos projetados pertençam a \(\partial D\), transversalmente;
3. \(\gamma([0,1])\cap D=\varnothing\).

Então \(h(s)\ne0\) para todo \(s\in[0,1]\). Pela continuidade e conexidade do intervalo, \(h\) tem sinal constante; pela compacidade, existe \(\delta>0\) tal que
\[
|h(s)|\geq\delta\quad\text{para todo }s\in[0,1].
\]
Em particular, a separação vertical vale até os extremos projetados. Pode-se escolher uma faixa PL \(U\subset D\) contendo toda a projeção do arco e uma vizinhança \(U\times(-\delta/2,\delta/2)\) que não encontra \(\gamma\).

**Demonstração.** Como \(\gamma(s)\notin D\subset\{z=0\}\), não pode ocorrer \(h(s)=0\): se isso ocorresse, a projeção estaria em \(D\) e o ponto espacial pertenceria ao próprio disco. Portanto \(h\) é uma função contínua não nula no intervalo conexo compacto. Seu sinal é constante e seu módulo tem mínimo estritamente positivo. A escolha de \(U\) decorre da simplicidade e compacidade da projeção, com uma faixa PL suficientemente estreita no triângulo. \(\square\)

### 21.2. O que o lema realmente resolve

Sob essas hipóteses, a preocupação da seção 20 com uma possível perda de separação vertical nas extremidades desaparece: ela só ocorreria se o ramo espacial tocasse o disco, situação excluída pela hipótese 3. A transversalidade dos extremos projetados permite fixar colares de entrada e saída na fronteira do triângulo, desde que o movimento considerado mantenha esses colares estacionários.

O lema, contudo, não garante por si só que toda peça classificada como Tipo III satisfaz as hipóteses 1–3. Em particular, a classificação combinatória da projeção deve assegurar que o trecho é um único arco simples, e a construção tridimensional deve assegurar que o arco espacial não toca o disco nem em seus extremos.

### 21.3. Compatibilidade e fronteira lógica

Mesmo quando o lema se aplica a uma peça isolada, ainda é necessário verificar que:

- as escolhas dos colares coincidem com as escolhas nas peças adjacentes;
- nenhum outro ramo projetado entra na faixa escolhida;
- a isotopia da aresta móvel é fixa nesses colares;
- a sequência de isotopias locais pode ser concatenada sem alterar as configurações já tratadas.

Portanto, a separação tridimensional da peça regular fica resolvida **condicionalmente às hipóteses geométricas explícitas**. A passagem de todas as peças da triangulação para uma sequência global de movimentos de Reidemeister continua sendo uma etapa independente.

## 22. Aplicação do lema de separação às peças da subdivisão

A seção 21 foi formulada como um lema condicional. A descrição geométrica do movimento elementar em Prasolov–Sossinsky permite verificar suas hipóteses para cada peça regular, desde que se mantenha a subdivisão descrita na seção 15.

### 22.1. Plano do disco e coordenada normal

Seja \(\Delta=[ABC]\subset\mathbb R^3\) o disco triangular do movimento elementar, e seja \(P\) seu plano afim. Escolha uma coordenada normal assinada \(h:\mathbb R^3\to\mathbb R\), com \(P=h^{-1}(0)\). A projeção ortogonal sobre \(P\) será denotada por \(p\).

Por definição do movimento elementar, o interior de \(\Delta\) não contém pontos do enlace. Além disso, uma aresta do enlace distinta das arestas que compõem \(\partial\Delta\) não pode encontrar \(\partial\Delta\), pois o enlace é uma união de arcos espacialmente embutidos. Portanto, para qualquer trecho de ramo do enlace distinto da fronteira móvel, cuja projeção esteja em \(\Delta\), o levantamento espacial é disjunto de \(\Delta\).

Se \(\gamma:J\to\mathbb R^3\) é um trecho conexo desse ramo e \(p(\gamma(J))\subset\Delta\), segue que \(h(\gamma(s))\ne0\) para todo \(s\in J\). Como \(J\) é conexo, o sinal é constante. Se \(J\) é compacto, existe ainda uma separação positiva uniforme.

### 22.2. Verificação para as peças de Tipo III

Na subdivisão da seção 15, uma peça de Tipo III contém apenas um trecho de uma aresta do diagrama projetado, sem vértice e sem cruzamento. Esse trecho é um arco simples. Restringindo o ramo espacial correspondente ao intervalo que projeta nessa peça, obtemos um arco conexo cuja projeção está contida no triângulo fechado da peça.

Pelo argumento de 22.1, o ramo espacial não toca o disco triangular e permanece inteiramente de um lado do plano do disco. Quando a peça é percorrida pelo movimento, a aresta móvel está no próprio disco; logo sua relação de sobre/baixo com o ramo simples é constante em toda a peça. As extremidades podem ser mantidas fixas nos colares da subdivisão.

Assim, para uma peça de Tipo III efetivamente isolada pela subdivisão, a condição tridimensional de lado constante não é uma hipótese extra: decorre da disjunção espacial do disco e da conexidade do trecho. Aplicam-se então o modelo de nascimento/aniquilação de pares e o lema de filme relativo, obtendo-se \(\Omega_2\) ou isotopia planar.

### 22.3. O que não está incluído nessa conclusão

A conclusão anterior é local a cada peça regular. Ela não demonstra, por si só, que a sequência de movimentos de todas as peças é uma isotopia global relativa às fronteiras compartilhadas. Também não resolve as peças de Tipo I e II, nas quais há cruzamento ou vértice e a análise local exige, respectivamente, \(\Omega_3\) e \(\Omega_2\)/isotopia planar.

A aplicação depende ainda de que a subdivisão preserve as peças singulares e de que o movimento através de cada peça seja realizado com as arestas adjacentes preparadas como na seção 11.1. Não se deve substituir essas condições por uma afirmação genérica de que qualquer triangulação serve.

### 22.4. Estado atualizado

A lacuna específica da altura no Tipo III está fechada para cada peça regular que satisfaz a descrição combinatória da subdivisão: a separação e a coerência de sobre/baixo seguem da disjunção do disco e da conexidade do arco. Permanece aberta a auditoria da concatenação global e a verificação detalhada dos Tipos I e II relativamente às fronteiras compartilhadas.

## 7. Referências

- A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser Verlag, Basel, Boston, Berlin, 1996, Appendix A, “The equivalence of several notions of ‘link equivalence’”, pp. 221–223, especialmente Theorems A.3 e A.4. DOI: [10.1007/978-3-0348-9227-8](https://doi.org/10.1007/978-3-0348-9227-8).
- A. Cattabriga e S. Francaviglia, *Knot Theory and Applications: Lecture Notes*, 21 jun. 2022, §§2.2 e 2.4. O Teorema 2.2.9 remete ao Apêndice A de Kawauchi; o Teorema 2.4.1 desenvolve a abordagem via \(\Delta\)-moves.

