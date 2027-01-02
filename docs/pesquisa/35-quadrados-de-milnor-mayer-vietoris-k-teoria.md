# 35. Quadrados de Milnor e sequências de Mayer–Vietoris em K-teoria

**Estado:** capítulo de trabalho criado a partir do plano editorial. Não havia documento-fonte numerado do Capítulo 35 em \`docs/pesquisa/\`; o único arquivo com prefixo \`35-\` encontrado na árvore é \`fundamentos/35-lei-de-comparacao-transversal-e-twist.md\`, de tema distinto. Este texto não o toma como fonte.

## 35.1. Motivação

Os capítulos 27–29 estudam unidades de Bass, imagens ciclotômicas e índices no contexto de \(\mathbb Z[C_7]\). O Capítulo 28 construiu explicitamente o quadrado de Milnor associado a
\[
\mathbb Z[C_7]\longrightarrow \mathbb Z\times\mathbb Z[\zeta_7].
\]
O passo conceitual seguinte é explicar por que um quadrado cartesiano de anéis pode produzir uma sequência exata em K-teoria, quais hipóteses são necessárias e o que essa sequência efetivamente permite concluir.

O objetivo deste capítulo é apresentar o mecanismo geral de colagem, e depois relê-lo no exemplo \(C_7\). A sequência não calcula automaticamente grupos de Whitehead, índices de subgrupos de unidades ou torções de aplicações específicas.

## 35.2. Contexto histórico e fontes

A K-teoria algébrica clássica organiza invariantes de anéis por meio dos grupos \(K_0\), \(K_1\) e \(K_2\). O tratamento de Milnor desenvolve os grupos baixos e as construções de colagem/patching relevantes para quadrados de anéis. A construção de Quillen ampliou o quadro para grupos \(K_i\) superiores e estabeleceu, entre outros resultados fundamentais, o cálculo dos grupos de K-teoria de corpos finitos usado no exemplo abaixo.

Referências bibliográficas identificadas:
- John Milnor, *Introduction to Algebraic K-Theory*, Annals of Mathematics Studies 72, Princeton University Press, 1971.
- Daniel Quillen, “Higher algebraic K-theory: I”, em *Algebraic K-Theory I: Higher K-Theories*, Lecture Notes in Mathematics 341, Springer, 1973, pp. 85–147.

Os metadados editoriais dessas duas obras foram cotejados com os catálogos da Princeton University Press e Springer e com registros bibliográficos independentes. Não são atribuídos números de teorema ou páginas específicas sem cotejo do texto integral. As afirmações usadas são citadas no nível da obra.

## 35.3. Definições

Um **quadrado cartesiano de anéis** é um diagrama comutativo
\[
\begin{array}{ccc}
R&\xrightarrow{f}&B\\
\downarrow&&\downarrow g\\
C&\xrightarrow{h}&D
\end{array}
\]
tal que o mapa induzido
\[
R\longrightarrow B\times_D C
=\{(b,c)\in B\times C:g(b)=h(c)\}
\]
é um isomorfismo.

Dizemos que o quadrado é um **quadrado de Milnor** quando, além de cartesiano, pelo menos um dos mapas verticais/horizontais para o anel do canto inferior direito é sobrejetivo. A hipótese de sobrejetividade é essencial para o teorema de colagem de módulos projetivos e para a sequência exata na forma usada neste capítulo.

Para um anel unital \(A\), \(K_1(A)\) é o quociente da estabilização do grupo linear geral pelo subgrupo elementar. \(K_2(A)\) é o segundo grupo de K-teoria algébrica. Para anel comutativo, o determinante fornece um mapa \(K_1(A)\to A^\times\), mas não se deve identificar \(K_1(A)\) com \(A^\times\) sem justificar o desaparecimento de \(SK_1(A)\).

## 35.4. Teorema de Mayer–Vietoris para um quadrado de Milnor

**Teorema 35.1 (sequência de Milnor, em graus baixos).** Seja
\[
R=B\times_D C
\]
um quadrado cartesiano de anéis unital, com pelo menos um dos mapas \(B\to D\) ou \(C\to D\) sobrejetivo. Então existe uma sequência exata
\[
K_2(B)\oplus K_2(C)\longrightarrow K_2(D)
\xrightarrow{\partial}K_1(R)
\longrightarrow K_1(B)\oplus K_1(C)
\xrightarrow{g_*-h_*}K_1(D).
\]
A sequência é natural em mapas de quadrados de Milnor. A convenção de sinal no último mapa é a diferença das duas aplicações induzidas.

**Referência:** teorema de patching/Milnor para K-teoria algébrica em Milnor (1971). A sequência deve ser aplicada somente depois de verificar a propriedade de produto fibrado e a hipótese de sobrejetividade. Não se presume que a sequência se estenda sem alterações a quadrados arbitrários sem essa hipótese.

**Consequência.** Se \(K_2(D)=0\), então
\[
K_1(R)\longrightarrow K_1(B)\oplus K_1(C)
\]
é injetivo, e sua imagem é
\[
\ker\bigl(K_1(B)\oplus K_1(C)\to K_1(D)\bigr).
\]

**Demonstração.** Pela exatidão no termo \(K_1(R)\), o núcleo do mapa de \(K_1(R)\) é a imagem de \(\partial:K_2(D)\to K_1(R)\). Se \(K_2(D)=0\), essa imagem é nula, logo o mapa é injetivo. Pela exatidão no termo \(K_1(B)\oplus K_1(C)\), a imagem de \(K_1(R)\) coincide com o núcleo do mapa diferença para \(K_1(D)\). \(\square\)

A demonstração da consequência é elementar uma vez estabelecida a sequência. A existência da sequência é o resultado estrutural citado, não uma consequência apenas da definição de produto fibrado.

## 35.5. Exemplo trabalhado: o quadrado de \(\mathbb Z[C_7]\)

Seja
\[
R=\mathbb Z[C_7]\cong\mathbb Z[t]/(t^7-1),\quad
O=\mathbb Z[\zeta_7],\quad
\Phi_7(t)=1+t+\cdots+t^6.
\]
A avaliação em \(1\) e \(\zeta_7\) dá
\[
R\cong \mathbb Z\times_{\mathbb F_7}O,
\qquad
O/(1-\zeta_7)\cong\mathbb F_7.
\]
O mapa \(O\to\mathbb F_7\) é sobrejetivo, pois é o mapa quociente. A prova direta de que o quadrado é cartesiano está no Capítulo 28: pares compatíveis são levantados por \(g(t)=f(t)+k\Phi_7(t)\), e a injetividade segue da divisibilidade por \((t-1)\Phi_7(t)=t^7-1\).

Aplicando o Teorema 35.1, obtemos
\[
K_2(\mathbb Z)\oplus K_2(O)\longrightarrow K_2(\mathbb F_7)
\longrightarrow K_1(R)
\longrightarrow K_1(\mathbb Z)\oplus K_1(O)
\longrightarrow K_1(\mathbb F_7).
\]
O teorema de Quillen para corpos finitos dá \(K_2(\mathbb F_q)=0\); em particular, \(K_2(\mathbb F_7)=0\). Além disso,
\[
K_1(\mathbb F_7)=\mathbb F_7^\times\cong C_6,
\qquad K_1(\mathbb Z)\cong\{\pm1\}.
\]
Portanto,
\[
K_1(\mathbb Z[C_7])\hookrightarrow
K_1(\mathbb Z)\oplus K_1(O)
\]
e a imagem é o núcleo da diferença das reduções a \(\mathbb F_7\).

Observe que o termo \(K_1(O)\) foi mantido. Substituí-lo por \(O^\times\) exige uma prova independente sobre \(SK_1(O)\) na convenção adotada. O quadrado, por si só, não fornece essa identificação.

## 35.6. Unidades e o teste de compatibilidade residual

Se uma unidade \(u\in R^\times\) é enviada pelas duas avaliações aos componentes \(u_{\mathbb Z}\in\mathbb Z^\times\) e \(u_O\in O^\times\), a compatibilidade do produto fibrado implica
\[
\overline{u_{\mathbb Z}}=\overline{u_O}\quad\text{em }\mathbb F_7^\times.
\]
Esse teste é necessário para um par de imagens vir do anel integral. Ele não é, isoladamente, uma prova de que uma família de unidades gere \(K_1(R)\), \(Wh(C_7)\), nem de que tenha determinado índice.

No caso das unidades de Bass \(u_{2,3}\) e \(u_{3,6}\) do Capítulo 28, os aumentos são \(1\) e as reduções ciclotômicas são \(8\equiv1\pmod7\) e \(3^6=729\equiv1\pmod7\). Assim elas satisfazem a condição residual. A conclusão é somente a compatibilidade exigida pelo quadrado.

## 35.7. Exemplo abstrato simples

Considere anéis \(B,C,D\) e mapas \(B\twoheadrightarrow D\), \(C\to D\). O produto fibrado
\[
R=\{(b,c):g(b)=h(c)\}
\]
é o anel de pares que concordam no quociente comum. O quadrado de Milnor permite reconstruir dados projetivos compatíveis nos dois lados, desde que a hipótese de sobrejetividade seja respeitada. A sequência de Mayer–Vietoris mede, em K-teoria, a obstrução à colagem: a aplicação diferença em \(K_1(D)\) testa compatibilidade, enquanto o termo \(K_2(D)\) controla a possível falha de injetividade de \(K_1(R)\) no produto dos \(K_1\).

Este exemplo é uma leitura estrutural do teorema; não atribui valores numéricos a \(K_i(B)\), \(K_i(C)\) ou \(K_i(D)\) sem especificar os anéis.

## 35.8. O que o método não conclui

1. A sequência não calcula automaticamente \(SK_1(O)\).
2. Não identifica automaticamente \(K_1(O)\) com \(O^\times\).
3. Não fornece, sem cálculos adicionais, o índice do subgrupo de Bass em \(Wh(C_7)\).
4. Não calcula a torção de uma equivalência celular específica entre espaços lens.
5. Não resolve a identificação topológica da colagem geométrica original \(C_{15}\) com qualquer modelo algébrico auxiliar, nem determina sua torção em \(Wh(C_{15})\).
6. A aplicação a outro grupo cíclico exige construir e verificar o quadrado correspondente; não se transfere o exemplo \(C_7\) por analogia formal.

## 35.9. Problemas abertos e próximos passos

- Determinar precisamente as imagens de redução em \(K_1(O)\) e justificar, se aplicável, a identificação com unidades.
- Controlar \(SK_1\) nos anéis de inteiros usados nos capítulos seguintes.
- Relacionar os índices de subgrupos de unidades a coordenadas integrais em grupos de Whitehead, sem confundir determinantes reais com bases integrais.
- Construir mapas celulares e complexos com bases explicitadas antes de calcular torções de aplicações concretas.
- Manter independente a questão geométrica da colagem \(C_{15}\), cuja identificação topológica e torção original permanecem em aberto.

## 35.10. Proveniência e classificação

Este capítulo foi criado como trabalho editorial porque o plano \`docs/livro-volume-I/chapter-map-pt.md\` reserva o tema “Quadrados de Milnor e Mayer–Vietoris em K-teoria”, mas não havia fonte numerada 35 em \`docs/pesquisa/\`. O Capítulo 28 é a fonte interna do exemplo específico \(C_7\), não um substituto para o desenvolvimento geral deste capítulo.

- **Demonstrado aqui:** a consequência de injetividade/imagem-núcleo sob a hipótese \(K_2(D)=0\), a partir da sequência exata citada; o levantamento de pares compatíveis no quadrado \(C_7\) permanece demonstrado no Capítulo 28.
- **Teoremas externos utilizados:** sequência de Milnor para quadrados de Milnor; \(K_2\) de corpos finitos nulo, de Quillen.
- **Verificado computacionalmente:** nenhum resultado computacional novo é reivindicado neste capítulo.
- **Condicional:** a aplicação da sequência depende de verificar o quadrado cartesiano e a sobrejetividade; no exemplo \(C_7\), ambas estão demonstradas no Capítulo 28.
- **Em aberto:** \(SK_1(O)\), índice global de Bass, coordenadas de torção específicas e colagem original \(C_{15}\).

### Referências

- Milnor, John. *Introduction to Algebraic K-Theory*. Annals of Mathematics Studies, 72. Princeton University Press, 1971.
- Quillen, Daniel. “Higher algebraic K-theory: I.” In *Algebraic K-Theory I: Higher K-Theories*, Lecture Notes in Mathematics, 341, 85–147. Springer, 1973.

Não foram inventados números de páginas para os resultados usados nem atribuídas afirmações a teoremas numerados sem conferência direta.
