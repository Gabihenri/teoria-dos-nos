# Marco de síntese — estado da pesquisa, literatura, conjecturas e fechamento da trilha

**Data:** 16/12/2026  
**Repositório:** Gabihenri/teoria-dos-nos  
**Branch:** main  
**Escopo:** teoria dos nós, enlaces e tangles; trilha de investigação dos Borromeanos e do sistema matricial CC.  
**Separação de projetos:** este documento pertence exclusivamente a este repositório. Não incorpora resultados nem etapas do projeto Espaço Nano-Oscilante ou da pesquisa Trajetórias Poligonais de Cruzamento Máximo.

## 1. Resumo executivo

A pesquisa percorreu três frentes relacionadas, mas conceitualmente distintas:

1. fundamentos topológicos e diagramáticos: nós, enlaces, isotopia ambiente, diagramas regulares, movimentos de Reidemeister, arcos relativos e tangles;
2. ferramentas de invariantes e decomposição: multicurvas para tangles, ações de tranças, apresentações de Wirtinger, grupos, longitudes, cirurgias e estruturas de Seifert;
3. investigação computacional da construção matricial associada ao estudo dos Borromeanos: equações de gauge acopladas sobre \(\mathbb F_5\), matriz esparsa, grafo bipartido rotulado, postos, classes de componentes e ciclos C8 com holonomia.

A conclusão mais forte da trilha matricial é uma classificação computacional exata, reproduzível e auditada de 40.709 componentes não triviais em 26 classes de isomorfismo bipartido rotulado. Também foram certificados o déficit de posto de 56.514 e a distribuição de holonomias C8 em 35.294 componentes com caminhos relevantes.

**Limite fundamental:** esses resultados são propriedades da matriz e do grafo de incidência derivados das equações CC. Ainda não foi demonstrado que sejam invariantes do enlace de Borromeu sob isotopia ambiente, nem que determinem um invariante de Floer, Khovanov, Alexander, Jones ou do grupo fundamental do complemento. Não há alegação de originalidade ou prioridade.

## 2. O que foi demonstrado e auditado — percurso cronológico por blocos de etapas

O repositório contém centenas de etapas e verificadores. Para evitar uma lista artificial de commits sem contexto, o percurso abaixo agrupa etapas por objetivo matemático e registra marcos representativos. “Demonstrado” significa prova matemática no texto indicado; “homologado” significa cálculo finito exato com código/certificado e escopo explicitado.

### 2.1 Fundamentos: nós, enlaces, isotopia e diagramas

- **Fundamentos I–IV:** definições de nó, enlace, equivalência por isotopia ambiente, diagramas regulares, arcos relativos e tangles. Foi estabelecida a distinção entre componentes fechadas e fios abertos, e entre isotopia absoluta e isotopia relativa à fronteira.
- **Fundamentos II–III:** duas provas separadas do Teorema de Reidemeister, uma na categoria suave e outra na categoria PL. A prova PL usa subdivisões e movimentos triangulares; o texto registra dependências e lacunas diagramáticas ainda a ilustrar.
- **Fundamentos V–X:** estabilidade local de arcos e tangles sob perturbações, com hipóteses quantitativas de regularidade e separação; o escopo não é estendido a embeddings selvagens.
- **Fundamentos XI–XIV:** ação de tranças esféricas em tangles racionais, estabilizadores de inclinações e restrições homológicas.
- **Fundamentos XV–XLIII:** estudo de estabilizadores e multicurvas de Conway, incluindo critérios de rigidez, Dehn twists, componentes especiais, graduações e correções de escopo. O trabalho separa cuidadosamente simetria de um invariante de multicurvas e isotopia efetiva do tangle: igualdade de um invariante não é automaticamente uma classificação completa.

### 2.2 Trilha dos Borromeanos e estruturas de grupos

- **Etapas 313 e 337:** construção e verificação de caminhos celulares para o núcleo e cúspides; posteriormente, certificação de quocientes finitos, incluindo \(A_4\), por CI. São resultados de modelos e apresentações específicas, não uma classificação geral de todos os grupos de enlaces.
- **Etapa 375:** comparação de apresentações candidatas e apresentação de Wirtinger. Foram comparados relatores livres/conjugados; a ausência de conjugação livre entre listas não foi usada como prova de não isomorfismo abstrato dos grupos.
- **Etapa 393:** cálculo de resíduos de filtração até grau seis, com dimensões graduadas e interseção certificadas.
- **Etapa 417:** transporte de candidatos a longitude por marcações cíclicas e automorfismos de \(S_3\); as 18 tentativas registradas não levaram as classes candidatas à classe marcada desejada. A conclusão vale para as marcações e automorfismos testados.
- **Etapa 452:** abertura da teoria diagramática formal, com definições de diagramas orientados, verificadores, certificados e diário. A sequência posterior incluiu exemplos e testes de estabilização.
- **Etapas 479–495:** trilhas experimentais e de homologação sobre apresentações, movimentos de Markov e profundidade de relações. Foram preservadas ressalvas quando um parâmetro computacional se mostrou não topologicamente invariante.
- **Etapa 509:** invariância certificada de um vetor de Massey orientado sob a troca de árvore geradora testada.
- **Etapa 549:** fechamento e homologação de uma trilha de estudo, com CI aprovada. O passo seguinte proposto era testar suficiência de uma órbita de mesmo sinal para classificar grupos hiperbólicos totais; essa suficiência permaneceu uma pergunta, não um teorema.
- **Etapas 553–559:** auditoria de cirurgias de Dehn, fibragens de Seifert, invariantes normalizados e extensões centrais, com atenção explícita às convenções de meridiano/longitude e ao sinal do número racional de Euler.
- **Etapas 568–570:** análises de compatibilidade de orientação, levantamento de longitudes e conjugação de meridianos para apresentações marcadas. As conclusões foram limitadas às apresentações, marcações e transformações efetivamente verificadas.

### 2.3 Trilha matricial CC e grafo bipartido — Etapas 583-CA a 583-CZ.3-AE

**Construção e auditoria do sistema.**
- **583-CA–CC:** foi identificada a necessidade de dados esparsos completos; o catálogo determinístico de colunas e a exportação das equações CC foram homologados. O sistema contém 1.629.156 linhas escalares, 791.676 incógnitas/colunas compartilhadas e 2.984.225 coeficientes não nulos.
- A equação de origem é, para \(G\in\{X,Y\}\),
  \[
  G[T,S]+\sum_U G[T,U]N[U,S]-\sum_U N[T,U]G[U,S]=0
  \quad\text{sobre }\mathbb F_5.
  \]
- **583-CD–CF:** auditorias independentes, decomposição em componentes e reduções exatas sobre \(\mathbb F_5\). O sistema linear global exportado foi considerado consistente: posto 695.304, nulidade 96.372 e nenhuma linha contraditória nas reduções homologadas.
- **583-CG:** redução esparsa global reproduzida, posto 695.304 e nulidade 96.372.
- **583-CH–CK:** sensibilidade das coordenadas livres à ordem de pivoteamento, terceira ordem determinística e interseção de cartas de coordenadas livres. Esses resultados descrevem parametrizações do sistema linear, não uma base canônica de soluções não lineares.
- **583-CL–CO:** graus de incidência, interseção de cartas, posto estrutural por emparelhamento e alocação por componente. O posto estrutural global é 751.818; o posto algébrico em \(\mathbb F_5\) é 695.304.
- **583-CP:** déficit algébrico total exato
  \[
  751.818-695.304=56.514,
  \]
  distribuído pelos 40.709 componentes não triviais. Duas ordens de pivoteamento produziram vetores de postos por componente iguais; nenhuma contradição foi encontrada.
- **583-CQ:** 26 perfis completos distintos, 22 repetidos, cobrindo os 40.709 componentes. O perfil inclui linhas, colunas, arestas, posto estrutural, posto algébrico em \(\mathbb F_5\), nulidade estrutural e déficit algébrico.
- **583-CR–CT:** refinamento 1-WL rotulado; a partição estabilizou na rodada 16, com 288.351 cores finais. Fingerprints distintos separaram 26 perfis, com 22 coortes repetidas.
- **583-CU:** comparação exata por VF2/GraphMatcher dentro das coortes repetidas, preservando lados bipartidos, cores estáveis e rótulos em \(\mathbb F_5\). Foram verificadas 40.683 bijeções/testemunhas positivas. Resultado: 22 classes repetidas mais quatro singletons, totalizando 26 classes exatas.
- **583-CV–CW:** histogramas de grau do lado-coluna distinguem as 26 classes; o par (número de colunas, número de arestas) também separa as 26 classes nesta instância. São fingerprints suficientes para este conjunto finito, não classificadores universais de grafos.
- **583-CX–CY:** classificação por tipo de componente: 19.800 árvores, 1.505 unicíclos e 19.404 componentes multicíclicos; dimensão do espaço de ciclos 1.210.834, confirmada por \(E-V+C\).
- **583-CZ.1–CZ.2:** censos exatos de 13.564.794 ciclos simples de comprimento quatro e 1.221.937.183 ciclos simples de comprimento seis, confirmados por verificações bipartidas independentes.
- **583-CZ.3-A–D:** viabilidade, construção e auditoria de algoritmos para ciclos C8; 188.735.227 caminhos simples de comprimento três, 41.436.748 pares de extremos e 747.421.394 junções candidatas. A enumeração direta inicial foi abandonada por custo; identidades de decomposição e inclusão-exclusão foram testadas em grafos pequenos e depois na matriz integral.
- **583-CZ.3-E–K:** quatro decomposições válidas por ciclo C8, correção por interseção e auditorias em grafos pequenos; a implementação esparsa reproduziu os totais globais.
- **583-CZ.3-L–P:** validação de pares disjuntos, materialização por componente e censo exato de ciclos C8. Total homologado: 157.435.838.818 ciclos simples C8 na matriz rotulada.
- **583-CZ.3-Q–U:** definição de holonomia alternada em \(\mathbb F_5^\times\), invariância sob reescala diagonal, lema das quatro decomposições e censo ponderado. Totais:
  \[
  C_{8,\{1,4\}}=98.306.121.241,\qquad
  C_{8,\{2,3\}}=59.129.717.577.
  \]
- **583-CZ.3-V–Z:** distribuição componente a componente, concentração e distribuição conjunta. Entre 35.294 componentes com caminhos relevantes, 20.909 têm dominância estrita de \(\{1,4\}\), nenhum tem dominância de \(\{2,3\}\), e 14.385 empatam em \((0,0)\). Há 22 pares conjuntos distintos; a correlação de Pearson é aproximadamente 0,999987525.
- **583-CZ.3-AA–AB:** proveniência dos componentes nos pares C8 e censo independente de invariantes. As raízes DSU são identificadores operacionais de junção, não nomes canônicos de classes.
- **583-CZ.3-AC:** invariância do par C8 por assinatura estrutural. 25 assinaturas globais estão representadas no subconjunto com caminhos; cada uma tem um único par C8. A primeira execução CI 49768698463 e a reprodução independente 49770146782 terminaram com sucesso. Os certificados coincidem em todos os campos substantivos, exceto métricas de tempo e memória.
- **583-CZ.3-AD:** fatoração exata do coeficiente de uma incógnita \(N[A,B]_{a,b}\) em uma linha CC:
  \[
  L_{(T,S,t,s),(A,B,a,b)}
  =\mathbf 1_{S=B}\mathbf 1_{s=b}G[T,A]_{t,a}
  -\mathbf 1_{T=A}\mathbf 1_{t=a}G[B,S]_{b,s}.
  \]
  Portanto, cada rótulo é uma contribuição matricial de \(X\) ou \(Y\), seu negativo, ou a soma de até duas contribuições. Isso dá proveniência algébrica aos rótulos, mas não prova positividade do caráter quadrático.
- **583-CZ.3-AE:** censo independente do suporte das linhas CC. Foram confirmadas 602.382 linhas de suporte vazio, 1.026.774 de suporte não vazio, 901.868 linhas com exatamente dois coeficientes finais não nulos e máximo de 56 coeficientes por linha. A execução CI ampliada 49771723979 foi aprovada e o certificado inspecionado: nenhuma linha de suporte vazio tem termo independente não nulo; os 310 termos independentes de X e 741 de Y ocorrem em linhas de suporte não vazio. Isso exclui contradições escalares imediatas \(0=c\ne0\), não prova consistência por si só (a consistência global foi estabelecida nas etapas 583-CF/CG).

## 3. Padrões quantitativos e conjecturas

As conjecturas formais, com evidência, refutadores e testes, estão em [Conjecturas sobre a matriz de incidência CC e seus componentes](../problemas_abertos/conjecturas-matriz-incidencia-borromeana.md). Aqui se fixa o quadro quantitativo.

### 3.1 Classificação das 26 classes

- 40.709 componentes não triviais.
- 26 classes exatas de isomorfismo bipartido rotulado.
- 22 classes com multiplicidade maior que um, quatro singletons.
- Oito coortes têm multiplicidade 35.
- Multiplicidades completas:
  - quatro classes de tamanho 1;
  - oito classes de tamanho 35;
  - uma de 45;
  - uma de 1.365;
  - duas de 1.505;
  - três de 2.485;
  - duas de 2.870;
  - uma de 3.010;
  - uma de 3.735;
  - uma de 5.235;
  - duas de 5.415.
  A soma é exatamente 40.709.
- O histograma de graus do lado-coluna distingue as 26 classes nesta instância.
- O conjunto C8-ativo tem 35.294 componentes e representa 25 das 26 assinaturas globais. A assinatura ausente tem histograma de graus-coluna [(1,2)] e 5.415 componentes sem os caminhos necessários. Há outra assinatura distinta, também com multiplicidade 5.415, dentro do subconjunto com caminhos e com par C8 (0,0). Multiplicidade igual não identifica classe.

### 3.2 Dominância de holonomias

Se \(\chi\) é o caráter quadrático de Legendre em \(\mathbb F_5^\times\), então \(\chi(1)=\chi(4)=+1\) e \(\chi(2)=\chi(3)=-1\). A diferença dos contadores é a soma normalizada do caráter sobre as decomposições C8 válidas. A orientação reversa substitui \(h\) por \(h^{-1}\), mas \(\chi(h^{-1})=\chi(h)\); portanto, rotação e reversão do mesmo ciclo não fornecem uma involução sinal-reversora.

A desigualdade observada não vale para grafos arbitrários: um C8 isolado com sete rótulos 1 e um rótulo 2 tem \(C_{14}=0\), \(C_{23}=1\). A hipótese precisa, portanto, usar a origem CC dos rótulos.

### 3.3 Déficit algébrico — decomposição exata

A distribuição certificada é:
- déficit 0: 19.845 componentes;
- déficit 1: 20.580;
- déficit 69: 35;
- déficit 87: 105;
- déficit 92: 105;
- déficit 105: 35;
- déficit 2.686: 3;
- déficit 2.991: 1.

A soma ponderada é 56.514. A decomposição em escalas é:
\[
56.514
=20.580
+35(69+3\cdot87+3\cdot92+105)
+(3\cdot2.686+2.991).
\]
Assim, os oito perfis de multiplicidade 35 contribuem 24.885; os quatro componentes macroscópicos contribuem 11.049; e 20.580 componentes contribuem uma unidade cada. A coincidência \(2.991=2.686+305\) motiva a hipótese de núcleo comum de déficit, mas ainda não existe certificado canônico que realize esse “núcleo” como objeto linear.

## 4. O que já era conhecido na literatura — atribuição e limites da comparação

Esta seção separa resultados publicados de padrões do projeto. A lista é uma auditoria direcionada, não uma revisão exaustiva.

### 4.1 Kotelskiy–Watson–Zibrowius (KWZ)

1. **A. Kotelskiy, L. Watson e C. Zibrowius, “Immersed curves in Khovanov homology”, preprint arXiv:1910.14584 (2019).** Os autores associam a tangles de quatro pontas multicurvas imersas com sistemas locais na esfera com quatro furos; estabelecem teoremas de colagem que recuperam homologias de Bar–Natan/Khovanov de enlaces a partir de dados dos tangles. Também aplicam a construção à mutação de Conway.
2. **A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov multicurves are linear”, arXiv:2202.01460 (2022).** Mostram restrições geométricas fortes: cada componente do invariante admite levantamento homotópico a uma reta no recobrimento planar apropriado. Isso é uma afirmação sobre multicurvas de Khovanov, não sobre a matriz CC desta pesquisa.
3. **A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, Compositio Mathematica 160 (2024), no. 7, 1467–1524, DOI 10.1112/S0010437X24007152.** Desenvolvem thinness relativa para tangles e caracterizam thinness de enlaces via decomposições por esferas de Conway, usando invariantes de multicurvas de Heegaard Floer e Khovanov.
4. **A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, Mathematische Annalen 389 (2024), 2903–2930, DOI 10.1007/s00208-023-02697-5.** Aplicam multicurvas de Khovanov a operações cosméticas e mostram, entre outros resultados, que os invariantes \(\widetilde{Kh}\) e \(\widetilde{BN}\) detectam se um tangle de Conway é split.

### 4.2 Lewark–Zibrowius

**L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, Journal für die reine und angewandte Mathematik 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061; preprint arXiv:2208.13612.** Os autores obtêm fórmulas para invariantes de Rasmussen sobre \(\mathbb F_2\) de satélites com padrões de número de enrolamento 2, usando a tecnologia de multicurvas para homologia de Khovanov e Bar–Natan desenvolvida por KWZ. Introduzem também um homomorfismo de concordância que desempenha papel nas fórmulas.

### 4.3 Invariantes clássicos e o enlace de Borromeu

- **K. Reidemeister (1932):** teoria diagramática e movimentos de Reidemeister; o teorema estabelece que diagramas representam enlaces isotópicos se e somente se relacionados por uma sequência finita desses movimentos.
- **J. W. Alexander (1928):** invariantes polinomiais de nós e enlaces; **R. H. Fox (1953, 1960):** cálculo diferencial livre e matrizes de Alexander/Fox.
- **V. F. R. Jones (1985):** polinômio de Jones via álgebras e teoria de tranças; **L. H. Kauffman (1987):** modelo de estados do colchete e normalização do polinômio de Jones.
- Para os Borromeanos, a literatura registra que os números de enlace entre pares de componentes são zero, embora o enlace de três componentes seja não trivial; a forma multivariável do polinômio de Alexander é, a menos de unidades e convenções,
  \[
  \Delta_L(t_1,t_2,t_3)=(t_1-1)(t_2-1)(t_3-1).
  \]
  A apresentação de Wirtinger e o cálculo de Fox devem ser acompanhados das convenções de orientação e normalização. O polinômio de Jones será calculado no roteiro de fechamento, com convenção explicitada.
- **Milnor:** invariantes \(\bar\mu\) fornecem informação de ligação de ordem superior; para os Borromeanos, o primeiro invariante tricomponente relevante é não nulo (com sinal dependente das orientações). Isso é um fato topológico clássico, distinto da holonomia C8 sobre \(\mathbb F_5\).

### 4.4 Comparação explícita: o que a literatura não permite concluir

Nos trabalhos KWZ e Lewark–Zibrowius examinados, o objeto é um invariante topológico/homológico de tangles ou satélites, com comportamento de colagem e restrições geométricas próprias. Não foi localizado nesses trabalhos um resultado que afirme:
- que uma matriz CC sobre \(\mathbb F_5\) tenha exatamente 26 classes de componentes bipartidos rotulados;
- que os histogramas de graus-coluna classifiquem essas 26 classes;
- que exista dominância de caráter quadrático \(\{1,4\}\) sobre \(\{2,3\}\) em ciclos C8 dessa matriz;
- que o déficit 56.514 tenha a decomposição por componentes observada.

Isso é apenas uma constatação de busca direcionada. Não é alegação de que tais afirmações sejam inéditas, nem de prioridade. Para conectá-las à topologia, será necessário construir um mapa demonstrado entre a estrutura CC e um objeto topológico/homológico invariável.

## 5. O que pode ser novo e o que ainda não está localizado

**Candidato a contribuição interna, já certificado:** o conjunto de dados e os certificados reproduzíveis para a matriz CC: decomposição em 40.709 componentes, classificação em 26 classes, déficit 56.514 e censo de 157.435.838.818 ciclos C8 com holonomia em \(\mathbb F_5^\times\). A novidade bibliográfica desses cálculos não foi estabelecida.

**Padrões que merecem investigação:**
1. as oito coortes de multiplicidade 35 podem refletir uma ação de ordem 35 nos índices originais;
2. a dominância quadrática pode decorrer de restrições da proveniência CC, e não de uma propriedade geral de grafos rotulados;
3. os quatro déficits macroscópicos podem compartilhar um mecanismo de dimensão 2.686, com resíduo 305 no maior bloco.

**Não localizado até agora:** uma correspondência publicada direta entre esses três padrões específicos e os invariantes de multicurvas KWZ ou as fórmulas de satélites Lewark–Zibrowius. A ausência de localização não equivale a prova de inexistência na literatura.

## 6. Questões em aberto

1. A ação de ordem 35 existe nos índices-fonte, preservando matrizes \(X,Y\), filtragem e proveniência?
2. A desigualdade \(C_{14}(C)\ge C_{23}(C)\) pode ser demonstrada para todos os componentes admissíveis da construção CC? Qual hipótese algébrica precisa é suficiente?
3. É possível construir uma involução ou identidade de caráter quadrático entre decomposições distintas, preservando multiplicidades e correções de interseção?
4. Qual é a origem exata do déficit 56.514? Há certificados locais de cancelamento dos menores máximos que expliquem os déficits 1, 69, 87, 92, 105, 2.686 e 2.991?
5. Os três componentes com déficit 2.686 compartilham certificados de perda de posto transportáveis? O quarto tem uma extensão residual de 305?
6. A classificação matricial sobrevive a mudanças de apresentação admissíveis, ou depende de uma escolha de base/representação?
7. Existe uma construção topológica/homológica que associe os dados CC a um invariante de tangle/enlace? Sem ela, os números C8 e os perfis permanecem dados matriciais.
8. Qual é a relação exata entre a trilha de apresentações/longitudes/grupos e os invariantes clássicos do enlace? A relação deve ser provada, não inferida de coincidências computacionais.

## 7. Plano de fechamento da trilha atual e critério de parada

O objetivo não é abrir indefinidamente novas etapas numéricas. A trilha atual será encerrada quando os resultados forem reproduzíveis, os limites lógicos estiverem claros e o roteiro topológico básico estiver completo.

### Fase A — fechar a proveniência CC

1. Reconstituir cada coeficiente como contribuição do termo esquerdo, direito ou soma dos dois.
2. Anotar essa proveniência nas arestas dos ciclos C8 e nas decomposições válidas.
3. Testar a conjectura de ação de ordem 35 nos índices originais.
4. Produzir certificados de posto/minores para os déficits unitários, das oito coortes de 35 e dos quatro blocos macroscópicos.
5. Testar a hipótese do núcleo comum de dimensão 2.686 e resíduo 305.
6. Manter o contraexemplo para grafos rotulados arbitrários como teste negativo obrigatório para qualquer alegação de positividade.

### Fase B — completar o roteiro diagramático mínimo

1. **Movimentos de Reidemeister I, II e III:** diagramas próprios, versões orientadas, convenções de sobre/por baixo, descrição local e explicação de como cada movimento corresponde a uma isotopia ambiente. Incluir a relação com a prova suave e PL já registrada.
2. **Nó trivial:** diagrama sem cruzamentos, redução de diagramas trivializáveis, grupo fundamental, polinômio de Alexander e polinômio de Jones com normalizações declaradas.
3. **Enlace de Hopf:** diagrama orientado, número de enlace \(\pm1\), apresentação de Wirtinger, complemento e invariantes de Alexander/Jones; usar como primeiro teste não trivial de enlace com duas componentes.
4. **Enlace de Borromeu:** diagrama regular, apresentações, números de enlace par a par nulos, invariante de Milnor tricomponente e polinômios multivariáveis de Alexander e Jones.
5. **Verificação independente:** comparar cálculo por apresentação de Wirtinger/Fox, cálculo diagramático e relações de skein/modelo de estados quando aplicáveis. Testar invariância sob os três movimentos de Reidemeister, sem substituir as provas gerais.

### Fase C — página de publicação com nós 3D interativos

O repositório ainda não contém uma aplicação pública de visualização 3D; a árvore atual não apresenta diretório docs/, site/ ou public/ com essa página. A publicação deverá ser uma etapa de implementação, não algo já concluído.

Escopo mínimo:
- página estática publicável por GitHub Pages;
- modelos 3D do nó trivial, trevo, enlace de Hopf e Borromeu;
- rotação, zoom, seleção de modelo e reinicialização da câmera;
- alternância entre visualização 3D e diagrama plano;
- legenda de componentes, cruzamentos e orientação;
- acessibilidade por teclado, texto alternativo e fallback estático quando WebGL não estiver disponível;
- fonte dos modelos, convenções e bibliografia visíveis; licenças compatíveis com os arquivos do repositório;
- testes de carregamento, navegação e consistência dos modelos com os diagramas documentados.

A visualização será didática: não será apresentada como prova de isotopia nem como calculadora de invariantes sem verificadores matemáticos independentes.

### Critério objetivo de parada

A trilha será considerada fechada quando todos os itens seguintes forem satisfeitos:

1. a proveniência dos rótulos CC estiver reconstruída ou a impossibilidade técnica estiver documentada com precisão;
2. as três conjecturas estiverem provadas, refutadas por contraexemplo admissível ou mantidas como problemas abertos com testes concluídos e evidência preservada;
3. os resultados 26 classes, dominância C8 e déficit 56.514 tiverem certificados e ressalvas consolidados;
4. os diagramas I/II/III, nó trivial, Hopf e Borromeu estiverem documentados;
5. Alexander e Jones estiverem calculados com convenções explícitas e checagens independentes;
6. a página 3D interativa estiver publicada, acessível e vinculada à bibliografia;
7. o índice-mestre, diário, problemas abertos e bibliografia estiverem coerentes;
8. não restar uma afirmação topológica sustentada apenas por um padrão de matriz ou por uma simulação.

Se uma conjectura permanecer aberta, isso não impede o fechamento editorial da trilha: ela deverá ser preservada como problema aberto, com hipótese, evidência, refutador e próximo teste bem definidos. O critério de parada impede que a pesquisa se prolongue por etapas repetitivas sem ganho matemático claro.

## 8. Referências bibliográficas principais

- Alexander, J. W. “Topological Invariants of Knots and Links.” Transactions of the AMS 30 (1928), 275–306. DOI: 10.2307/1989123.
- Fox, R. H. “Free Differential Calculus. I. Derivation in the Free Group Ring.” Annals of Mathematics 57 (1953), 547–560. DOI: 10.2307/1969736.
- Fox, R. H. “Free Differential Calculus. V. The Alexander Matrices Re-Examined.” Annals of Mathematics 71 (1960), 408–422.
- Jones, V. F. R. “A Polynomial Invariant for Knots via von Neumann Algebras.” Bulletin of the AMS 12 (1985), 103–111. DOI: 10.1090/S0273-0979-1985-15304-2.
- Kauffman, L. H. “State Models and the Jones Polynomial.” Topology 26 (1987), 395–407. DOI: 10.1016/0040-9383(87)90009-7.
- Kotelskiy, A., Watson, L. e Zibrowius, C. “Immersed curves in Khovanov homology.” arXiv:1910.14584 (2019).
- Kotelskiy, A., Watson, L. e Zibrowius, C. “Khovanov multicurves are linear.” arXiv:2202.01460 (2022).
- Kotelskiy, A., Watson, L. e Zibrowius, C. “Thin links and Conway spheres.” Compositio Mathematica 160 (2024), 1467–1524. DOI: 10.1112/S0010437X24007152.
- Kotelskiy, A., Lidman, T., Moore, A. H., Watson, L. e Zibrowius, C. “Cosmetic operations and Khovanov multicurves.” Mathematische Annalen 389 (2024), 2903–2930. DOI: 10.1007/s00208-023-02697-5.
- Lewark, L. e Zibrowius, C. “Rasmussen invariants of Whitehead doubles and other satellites.” Journal für die reine und angewandte Mathematik 816 (2024), 241–296. DOI: 10.1515/crelle-2024-0061; arXiv:2208.13612.
- Reidemeister, K. Knotentheorie. Springer, 1932.
- Meilhan, J.-B. “Linking number and Milnor invariants.” arXiv:1812.03319 (2018).

As referências clássicas e complementares, incluindo Kawauchi, Lickorish, Rolfsen, Ozsváth–Stipsicz–Szabó e fontes sobre o Borromeu, permanecem catalogadas em bibliografia/README.md.

## 10. Complemento — propostas de nome

As opções de título e suas justificativas foram registradas em [Propostas de nome para o estudo](propostas-de-nome-do-estudo-2026-12-16.md). A recomendação técnica é “Estrutura combinatório-algébrica das equações CC sobre \\(\\mathbb F_5\\): perfis de incidência, holonomias C8 e déficits de posto”, com subtítulo opcional que mencione a associação ao estudo do enlace de Borromeu. Nenhuma mudança de nome foi aplicada; a decisão pertence a Leandro.

## 9. Estado do marco

Esta síntese registra o estado da pesquisa em 16/12/2026. As conjecturas não são promovidas a teoremas. Os cálculos matriciais não são promovidos a invariantes topológicos. A próxima retomada deve obedecer ao roteiro e ao critério de parada acima, sem abrir uma trilha alheia a este repositório.
