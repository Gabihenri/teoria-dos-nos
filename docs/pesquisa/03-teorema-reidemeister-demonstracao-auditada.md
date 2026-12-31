# Teorema de Reidemeister: demonstração, mecanismos locais e auditoria

## 1. Enunciado e convenções

Seja $L\subset\mathbb R^3$ um enlace tame, suave ou PL, compacto e sem fronteira. Um **diagrama regular** de $L$ é uma projeção genérica em um plano, com informação de sobre/baixo em cada ponto duplo. Dois diagramas são **R-equivalentes** quando se relacionam por uma sequência finita de isotopias planares e movimentos de Reidemeister dos tipos I, II e III.

**Teorema de Reidemeister.** Dois diagramas regulares representam enlaces ambient-isotópicos se, e somente se, são R-equivalentes.

A afirmação deve ser lida na categoria e sob as hipóteses declaradas. A exposição abaixo separa a direção local, a direção global e as dependências técnicas. Não se afirma uma prova para embeddings selvagens.

## 2. Direção necessária: cada movimento preserva o tipo de enlace

A direção “R-equivalência implica isotopia ambiente” é local. Em cada movimento, escolhe-se uma bola $B\subset\mathbb R^3$ cuja interseção com o enlace consiste apenas nos arcos envolvidos. Fora de $B$, o enlace permanece fixo.

- **Tipo I.** O arco é deformado dentro de $B$ para criar ou remover uma pequena volta. A informação de sobre/baixo determina a realização espacial sem auto-interseção.
- **Tipo II.** Dois arcos são reposicionados de modo que a projeção crie ou elimine dois pontos duplos. No espaço, os arcos permanecem disjuntos; a passagem aparente é apenas da projeção.
- **Tipo III.** Três arcos são deformados localmente, fazendo um ramo atravessar na projeção o cruzamento dos outros dois. A ordem espacial dos ramos é preservada.

Cada realização local pode ser escolhida como uma isotopia de arcos embutidos relativa à região de fronteira de $B$. Estendendo-a pela identidade fora de $B$, obtemos uma isotopia ambiente do enlace. Uma isotopia planar do diagrama também não altera o enlace, pois apenas muda a representação projetada e preserva os dados de cruzamento.

Logo, uma sequência finita desses movimentos preserva o tipo de enlace.

## 3. Direção suficiente: de uma isotopia ambiente a movimentos locais

Suponha que $L_0$ e $L_1$ sejam ambient-isotópicos. Seja $H_t$ uma isotopia ambiente, $t\in[0,1]$, com $H_0=\mathrm{id}$ e $H_1(L_0)=L_1$. A família de enlaces é $L_t=H_t(L_0)$.

Fixe uma projeção $\pi:\mathbb R^3\to\mathbb R^2$. A família projetada $\pi(L_t)$ é um filme de diagramas. Para valores genéricos de $t$, a projeção é regular. Os valores excepcionais correspondem a degenerações da projeção e, após uma perturbação genérica relativa aos extremos, são isolados e de tipos locais controlados.

A prova completa depende de um teorema de posição geral para famílias a um parâmetro. A simples continuidade de $H_t$ não garante que os eventos sejam genéricos; essa etapa é uma dependência matemática, não uma formalidade.

### 3.1. Formulação da família projetada

Parametrize cada componente de $L_0$ por um círculo e escreva sua imagem durante a isotopia como
$$
F:[0,1]\times\coprod_{j=1}^m S^1\longrightarrow\mathbb R^3,
\qquad F(t,\cdot)=H_t\circ K_j.
$$
A projeção é
$$
G(t,s)=\pi(F(t,s)).
$$
Para cada $t$, a aplicação $s\mapsto G(t,s)$ é uma curva plana imersa em posição regular, exceto nos parâmetros excepcionais.

A família pode ser perturbada genericamente, mantendo os diagramas extremos regulares e preservando o fato de que cada $F(t,\cdot)$ é um enlace espacial. A genericidade aqui é relativa à classe de famílias admissíveis: não se pode perturbar livremente a projeção ignorando a condição de que os enlaces espaciais permaneçam embeddings.

### 3.2. Eventos locais

A classificação de codimensão um para um filme genérico de curvas planas fornece três mudanças essenciais no diagrama:

**Evento I — nascimento ou morte de uma alça.** Um ramo projetado desenvolve um ponto de retorno local com um cruzamento acompanhado da informação de altura. De um lado do parâmetro não há a pequena alça; do outro, ela aparece. As duas seções diferem por Reidemeister I.

**Evento II — tangência entre dois ramos projetados.** Dois ramos que antes não se cruzavam tornam-se tangentes e, em seguida, passam a ter dois cruzamentos transversais, ou o processo inverso. Como os ramos espaciais são disjuntos, a altura relativa determina a variante admissível do movimento II.

**Evento III — ponto triplo transversal.** Três ramos projetados passam pelo mesmo ponto, com as condições genéricas de transversalidade. Ao atravessar o parâmetro crítico, muda a ordem em que um ramo cruza os outros dois. As seções laterais são relacionadas por Reidemeister III.

Fora desses eventos, a projeção permanece regular e varia por isotopia planar. Degenerações simultâneas podem ser separadas por perturbação genérica, de modo que se atravesse um evento de cada vez.

### 3.3. Por que a sequência é finita

Sob as hipóteses de genericidade e compacidade, o conjunto de parâmetros excepcionais é discreto e fechado no intervalo compacto, após os extremos serem escolhidos regulares e a perturbação ser transversal aos estratos de degeneração. Portanto, é finito. Ordenando-os,
$$
0<t_1<\cdots<t_N<1,
$$
em cada intervalo aberto entre valores consecutivos o diagrama varia por isotopia planar. Em cada $t_i$, ocorre um dos três movimentos locais. A concatenação fornece uma sequência finita de isotopias planares e movimentos I, II e III que liga os diagramas extremos.

**Ponto de dependência:** a finitude não decorre apenas da compacidade do domínio. Ela usa a genericidade/transversalidade e a estrutura estratificada do conjunto de degenerações, que tornam os parâmetros excepcionais isolados. Sem essas hipóteses, uma família pode ter degenerações não isoladas.

## 4. O papel da teoria de singularidades

Uma maneira de organizar o argumento é considerar a aplicação do cilindro dos parâmetros ao espaço-tempo da projeção:
$$
\Phi:[0,1]\times\coprod_j S^1\longrightarrow[0,1]\times\mathbb R^2,
\qquad \Phi(t,s)=(t,G(t,s)).
$$
O domínio é uma superfície com bordo e o contradomínio é uma 3-variedade. Mapas genéricos de uma superfície em uma 3-variedade podem apresentar singularidades de dobra/cúspide do mapa e auto-interseções da imagem, incluindo curvas de pontos duplos e pontos triplos. A fatia $t=\mathrm{constante}$ converte esses fenômenos em degenerações de curvas planas.

A forma de guarda-chuva de Whitney, por exemplo,
$$
(x,y)\longmapsto(x^2,xy,y),
$$
é um modelo local relevante para uma singularidade de cross-cap de um mapa de superfície em 3-espaço. Contudo, **não é correto identificar automaticamente toda ocorrência de Reidemeister I com esse modelo sem explicitar a relação entre a singularidade do mapa espaço-temporal, a direção do parâmetro e a seção planar**. A classificação completa também precisa controlar as auto-interseções e os pontos triplos. Por isso, a forma de Whitney é uma ferramenta do argumento, não uma demonstração isolada do teorema.

## 5. Versão PL: disk moves e triangulação

Na categoria PL, a exposição existente no repositório segue o Teorema A.4 de Kawauchi. A estratégia é:

1. substituir a isotopia ambiente por uma sequência finita de disk moves, usando o resultado de equivalência de tipos e movimentos em discos;
2. triangular cada disco de movimento;
3. decompor a alteração em movimentos associados aos 2-símplices;
4. ajustar genericamente o plano de projeção para manter regulares os diagramas nos estágios considerados;
5. verificar que cada alteração local induz uma sequência de movimentos de Reidemeister.

A etapa 5 é o ponto que exige maior cuidado editorial. A fonte de Kawauchi descreve a verificação local de forma concisa; a exposição atual do repositório reconhece que ainda não reconstruiu todos os subcasos em figuras próprias. Não se deve converter a expressão “é fácil verificar” em uma classificação combinatória que não foi efetivamente produzida.

A prova PL, portanto, tem uma cadeia de dependências diferente da exposição suave. A triangulação finita garante que há um número finito de operações elementares, mas a passagem de cada operação ao diagrama precisa ser justificada localmente, incluindo as variantes de sobre/baixo e os casos de incidência na fronteira dos simplexos.

## 6. Comparação das duas rotas

| Aspecto | Rota suave | Rota PL |
|---|---|---|
| Objeto | Isotopia suave de enlaces | Enlaces poligonais tame |
| Ferramenta central | Posição geral, transversalidade e singularidades | Disk moves, triangulação e movimentos locais |
| Controle de finitude | Parâmetros excepcionais isolados em família genérica compacta | Número finito de disk moves e simplexos |
| Ponto delicado | Classificação dos eventos do filme e genericidade relativa | Verificação de cada alteração sobre 2-simplexo |
| Limite atual da exposição | Dependência de resultados de transversalidade deve ser citada precisamente | Casos locais ainda precisam de figuras e enumeração explícita |

As duas rotas estabelecem o mesmo teorema dentro de seus respectivos quadros, mas não devem ser misturadas como se uma etapa da prova suave substituísse automaticamente uma etapa PL.

## 7. Corolários imediatos

**Corolário 7.1.** O tipo de enlace representado por um diagrama regular é invariante sob isotopia planar e movimentos de Reidemeister I, II e III.

*Demonstração.* É a concatenação das isotopias ambientes locais descritas na Seção 2. □

**Corolário 7.2.** Se dois diagramas regulares representam enlaces ambient-isotópicos no quadro tame e nas hipóteses do teorema, existe uma sequência finita de movimentos de Reidemeister e isotopias planares que transforma um no outro.

*Demonstração.* É a direção suficiente do teorema, pela análise do filme genérico na Seção 3 ou pela rota PL da Seção 5. □

Esses corolários não fornecem, por si só, um algoritmo eficiente para decidir equivalência. O teorema é uma caracterização por existência de sequência finita; não fornece um limite computável uniforme para o comprimento da sequência nem um procedimento de busca que termine em todos os casos.

## 8. Auditoria do texto-fonte do repositório

O arquivo `fundamentos/02-teorema-reidemeister-prova-suave.md` contém a estratégia via família projetada e singularidades de Whitney. O arquivo `fundamentos/03-teorema-reidemeister-prova-PL.md` apresenta a rota de Kawauchi e explicita que a inspeção de todos os casos locais ainda não foi reconstruída autonomamente.

Esta síntese melhora a separação entre:
- o argumento local que cada movimento preserva o enlace;
- a redução global a um filme genérico;
- as hipóteses que asseguram finitude;
- as dependências de teoria de singularidades;
- a lacuna de exposição na verificação PL por simplexos.

Ela **não** declara ter fechado a auditoria de todos os detalhes técnicos da genericidade suave nem a enumeração completa dos casos PL.

## 9. Referências

- A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser, 1996, Apêndice A, Teoremas A.3 e A.4. Conferir a edição e paginação na cópia bibliográfica do projeto antes da versão final.
- P. S. Ozsváth, A. I. Stipsicz e Z. Szabó, *Grid Homology for Knots and Links*, Apêndice B, §B.1, pp. 367–370, conforme a referência já registrada no arquivo de prova suave.
- A. Cattabriga e M. Mulazzani / referência Cattabriga–Francaviglia já registrada no corpus: a identificação bibliográfica exata e a relação entre a abordagem por $\Delta$-moves e disk moves devem ser mantidas distintas e conferidas antes de qualquer fusão dos argumentos.

## 10. Estado epistemológico

- **Teorema clássico:** estabelecido na teoria de nós tame, sob as hipóteses e referências citadas.
- **Direção local (movimentos preservam o tipo):** argumento geométrico explicitado nesta exposição.
- **Direção suave:** esquema de demonstração via posição geral e eventos locais; depende dos teoremas de transversalidade e classificação de singularidades.
- **Direção PL:** rota bibliográfica identificada; reconstrução visual exaustiva dos casos locais permanece pendente.
- **Algoritmo de decisão eficiente:** não afirmado.
