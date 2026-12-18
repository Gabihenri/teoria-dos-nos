# AH.7.623 — critérios formais para reindexação de cubos de sombras

**Data:** 17/12/2026  
**Projeto:** Teoria dos Nós — auditoria independente de G2  
**Base:** definições de shadow e cube em Carmi–Cohen, arXiv:2606.22410v1, §2; análise G2/G5 nas etapas AH.7.620–AH.7.622.

## 1. Objetivo

Formalizar três noções distintas que não devem ser confundidas:

1. reindexação combinatória de coordenadas de um cubo;
2. isomorfismo de sombras planares marcadas;
3. equivalência geométrica por isotopia relativa à fronteira.

A distinção determina exatamente o que foi demonstrado no caso L=3 e o que continua desconhecido.

## 2. Cubo de estados e reindexação combinatória

Seja S uma sombra plana finita, com conjunto de crossings C(S). Seu conjunto de estados é
\[
Q(S)=\{\varepsilon:C(S)\longrightarrow\{-1,+1\}\}.
\]

Uma reindexação combinatória entre S e T é simplesmente uma bijeção
\[
\phi:C(S)\longrightarrow C(T).
\]
Ela induz a bijeção de cubos
\[
\phi_*:Q(S)\longrightarrow Q(T),\qquad
(\phi_*\varepsilon)(c)=\varepsilon(\phi^{-1}(c)).
\]

Essa aplicação preserva o número de coordenadas positivas e negativas. Também preserva a estrutura abstrata de hipercubo: dois vértices diferem em uma coordenada antes da aplicação se, e somente se, suas imagens diferem em uma coordenada.

**Importante:** nenhuma informação sobre incidência planar, ordem dos ramos, orientação ou relação over/under aparece nessa definição. Logo, toda permutação de coordenadas é uma equivalência de cubos abstratos, mas não necessariamente uma equivalência de diagramas.

## 3. Sombra planar marcada

Para comparar diagramas, usamos uma estrutura mais rica. Uma sombra marcada S deve incluir, no mínimo:

- o grafo planar 4-valente dos crossings;
- a rotação cíclica dos quatro darts em cada vértice;
- o emparelhamento dos darts em arestas/arcos;
- os componentes e suas orientações;
- os portos de fronteira, com rótulos e ordem cíclica, quando houver uma região local;
- a identificação de quais trechos pertencem a quais strands.

Um isomorfismo marcado F:S→T deve ser um isomorfismo de mapas planares que preserva incidência e adjacência e transporta os dados de marcação. Para uma comparação relativa à fronteira, deve também fixar cada porto rotulado (ou respeitar exatamente a identificação de fronteira previamente especificada).

Para preservar sinais de crossings sem correções, exigimos que o isomorfismo seja compatível com a orientação do plano e com as orientações das strands. Se for permitido inverter a orientação global do plano, a transformação correspondente dos sinais deve ser explicitada; não se pode silenciosamente tratar reflexão como preservação de sinais.

## 4. Diagrama completo: dados over/under

Uma sombra não determina sozinha um diagrama de nós. É necessário acrescentar, em cada crossing, qual ramo passa por cima e qual passa por baixo. Denote esse dado por o_S.

Um isomorfismo de diagramas marcados deve preservar o_S, além da estrutura da sombra. Com orientações de strands e orientação do plano fixadas, isso permite comparar os sinais dos crossings de maneira coerente.

Assim, uma bijeção de coordenadas φ só é promovida a isomorfismo marcado se existir um isomorfismo planar F cuja aplicação nos vértices de crossing seja precisamente φ e que preserve todas as marcações exigidas.

## 5. Três níveis e implicações

**Nível C — combinatório.**  
Existe uma bijeção φ entre conjuntos de crossings e os vetores de sinais são transportados por φ. Não exige grafo planar comum.

**Nível P — planar marcado.**  
Existe um isomorfismo de mapas planares marcados que induz φ, preservando incidências, rotação cíclica, strands, orientações e portos.

**Nível D — diagrama relativo à fronteira.**  
Além do nível P, o isomorfismo preserva os dados over/under e sinais e é realizado por uma equivalência admissível no disco, fixa na fronteira. Se a afirmação desejada for uma isotopia, deve-se fornecer a isotopia ou um teorema que a produza; um isomorfismo abstrato de grafos não a substitui automaticamente.

As implicações relevantes são:
\[
D\Longrightarrow P\Longrightarrow C,
\]
mas as recíprocas não valem em geral.

## 6. Aplicação ao caso G2, L=3

A etapa AH.7.621 estabeleceu, no nível C, que o vetor G2
\[
(s,s,-s)
\]
pode ser reordenado para exibir um par de sinais opostos e um singleton de sinal s, compatível com a contagem de G5.

A etapa AH.7.622 comparou os esquemas visuais e não encontrou identificadores comuns de crossings, portos ou arcos que forneçam o isomorfismo F do nível P.

Portanto:

- **Nível C:** demonstrado para L=3.
- **Nível P:** não demonstrado; a rotação cíclica, as incidências e a identidade dos crossings correspondentes não foram certificados.
- **Nível D:** não demonstrado; faltam ainda correspondência over/under, sinais geometricamente transportados e isotopia relativa à fronteira.

Não há contradição: a afirmação textual “after reindexing the residual coordinates” pode ser satisfeita por uma reindexação abstrata de coordenadas sem que isso, por si só, identifique geometricamente a figura de G5. Para decidir se os autores pretendem uma identificação mais forte, seria necessário um argumento adicional no texto ou uma reconstrução explícita.

## 7. Critério operacional para uma futura certificação

Uma futura transcrição independente deverá fornecer, para cada lado:

1. lista completa dos crossings e dos arcos;
2. incidência de cada arco nos crossings;
3. rotação cíclica dos darts em cada crossing;
4. decomposição em strands orientadas;
5. rótulos e ordem dos portos de fronteira;
6. dados over/under;
7. sinais recalculáveis a partir das orientações;
8. bijeção explícita φ e prova de que ela é induzida por um isomorfismo marcado;
9. para equivalência relativa à fronteira, disco e isotopia que fixem a fronteira e o exterior.

Campos não observados devem permanecer unknown; não se deve completar a transcrição por inferência baseada apenas na semelhança visual.

## 8. Veredito

A reindexação de coordenadas é uma operação combinatória bem definida e suficiente para transportar estados do cubo abstrato. Ela não é, por si só, um movimento de Reidemeister, um isomorfismo de sombras nem uma isotopia de diagramas.

No caso G2 com L=3, permanece demonstrada apenas a compatibilidade no nível C. Os níveis P e D continuam em aberto. G2 permanece **não homologada e não refutada**.

## 9. Próximo passo

Auditar a redação exata de “after reindexing the residual coordinates” e as definições do cubo no artigo: determinar se a prova usa apenas uma renomeação do conjunto de crossings ou se depende implicitamente de uma identificação entre sombras. Em seguida, formalizar um pequeno verificador de reindexação combinatória que não emita qualquer certificação geométrica.


## 10. Precisão após releitura da fonte primária

A releitura do §5.6 exige uma distinção adicional importante. O artigo não apresenta apenas a frase “after reindexing”: imediatamente antes, afirma explicitamente
\[
D([s,s;s,s];Z=\{s\}^{L-2})\simeq
D([s,s;s,s];Z=Z_s^{\mathrm{ne}})
\]
e declara que essa isotopia é relativa a \(\partial\Delta_s\) (linhas 2167–2178 do HTML oficial). Portanto, para a transformação **interna de G2**, a fonte reivindica uma isotopia relativa à fronteira entre os dois diagramas. A reindexação das coordenadas deve ser lida no contexto dessa identificação entre o twist residual e seu cubo de estados, não como uma alegação de que uma permutação arbitrária de crossings seja uma isotopia.

Isso não resolve, porém, a questão diferente levantada em AH.7.621–AH.7.622: se a identificação dos crossings induzida pela construção G2 coincide com o emparelhamento geométrico fixado separadamente em G5. G5 escolhe um padrão R2 próprio (linhas 2219–2224); a fonte não declara que esse padrão seja a imagem geométrica do par R2 inserido em G2.

Assim, a formulação correta é:
- G2 **afirma** uma isotopia relativa à fronteira para a sua própria conversão excepcional;
- a auditoria independente ainda não reconstruiu essa isotopia a partir dos painéis;
- não está demonstrada a identificação do par R2 de G2 com o emparelhamento fixo de G5;
- a objeção G2 continua sendo de certificação independente dos movimentos e da correspondência de coordenadas, não uma ausência de afirmação na fonte.

Essa precisão restringe o alcance do veredito das seções 6–8: o nível geométrico é afirmado pelos autores para a conversão G2, mas permanece não certificado independentemente nesta auditoria. A comparação G2–G5 permanece sem identificação geométrica.
