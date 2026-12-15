# Etapa 127 — Direções, quatro extremos e limite de recuperação no atlas kht++ — 14/12/2026

## 1. Objetivo

Consolidar a correspondência geométrica construída na Etapa 126 e testar se ela identifica o puncture especial usado na apresentação de KWZ/kht++ para o tangle do figure-eight.

A distinção central é entre:
- existência de uma correspondência quando a inversão, o eixo, sua orientação e o quociente estão marcados;
- recuperação dessa marcação a partir de uma palavra de Morse do atlas, que é uma pergunta diferente.

## 2. Dados geométricos da inversão

Seja \((K,h)\) uma strong inversion. O eixo fixo \(A=\operatorname{Fix}(h)\cong S^1\) encontra K em dois pontos. Esses pontos dividem A em dois half-axes, digamos \(H_0,H_1\).

No exterior \(M=S^3\setminus\operatorname{int}\nu(K)\), o conjunto fixo é formado por dois arcos próprios. Ao tomar o quociente:
\[
B^3=M/h,\qquad T=(B^3,\tau),\qquad
\tau=\operatorname{Im}(\operatorname{Fix}(h)\cap M),
\]
esses dois arcos descem aos dois arcos do tangle de quatro extremidades.

KWZ21b, §1, pp. 225–226, declara explicitamente que o conjunto fixo no exterior é um par de arcos e que seu quociente é um tangle de quatro extremidades. Fonte: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf.

## 3. Conjunto de direções e conjunto de extremos

Uma direção de Sakuma é a escolha de:
1. uma orientação do eixo A;
2. um dos dois half-axes.

Essa definição é repetida em Di Prisa, §2.1, e Boyle–Issa, Definition 2.1. Boyle–Issa, Remark 2.3, observa que a direção ordena os dois pontos de \(K\cap A\): o primeiro é o ponto inicial do half-axis escolhido e o segundo é o ponto final.

Fontes:
- Sakuma, §1: https://math.cs.kitami-itami.ac.jp/~kouno/paper/Sakuma1985.pdf
- Di Prisa, “Equivariant algebraic concordance of strongly invertible knots”, §2.1: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.70006
- Boyle–Issa, Definitions 2.1, 2.5 e Remark 2.3: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.70006

Seja \(E(T)\) o conjunto dos quatro extremos dos dois arcos do tangle. Fixadas a involução, a vizinhança tubular removida, o quociente e a identificação da fronteira, temos uma aplicação:
\[
\Phi:\operatorname{Dir}(K,h)\longrightarrow E(T).
\]
Para uma direção \(d=(o,H_i)\), a imagem \(\Phi(d)\) é o extremo inicial do arco quociente correspondente ao half-axis \(H_i\), com orientação induzida por o.

A aplicação é bijetiva:
- há duas escolhas de half-axis;
- para cada half-axis, as duas orientações do eixo escolhem, alternadamente, seus dois extremos como inicial;
- portanto, há quatro direções e quatro extremos.

A bijeção não é uma identificação de conjuntos abstratos sem dados: ela é definida relativamente ao quociente e à identificação concreta da fronteira. Uma mudança dessa identificação pode permutar os nomes dos extremos.

## 4. Ações de axis-inverse e antipode

A definição de Boyle–Issa (Definition 2.5) dá:
- axis-inverse: conserva o half-axis e inverte sua orientação;
- antipode: escolhe o half-axis complementar, preservando a orientação do eixo.

Sob \(\Phi\):
- axis-inverse troca o extremo inicial pelo outro extremo do mesmo arco;
- antipode passa ao extremo inicial do outro arco;
- a composição troca para o extremo final do outro arco.

Logo, as duas involuções que geram as alterações de direção atuam como duas trocas independentes no conjunto de quatro extremos. O conjunto das direções é um torsor para \(\mathbb Z_2\times\mathbb Z_2\), e a bijeção \(\Phi\) transporta essa ação para os quatro extremos.

## 5. O que isso diz — e o que não diz — sobre o puncture especial de KWZ

KWZ19, Definition 1.11, define um tangle apontado pela escolha de um extremo distinguido (*). A esfera \(S^2_{4,*}\) tem três punctures não especiais e um puncture especial. Essa escolha integra os dados do objeto matemático; não é consequência apenas do tangle não apontado.

Portanto, uma direção de Sakuma fornece exatamente o dado adicional necessário para apontar um dos quatro extremos, desde que se escolha a convenção:
\[
*:=\Phi(d).
\]

Mas isso não prova que o puncture especial escolhido pelos autores de KWZ em uma entrada particular seja o extremo correspondente a uma direção específica de Sakuma. Para essa afirmação histórica ainda seria necessário localizar:
1. a direção escolhida pelos autores para a strong inversion em questão;
2. a identificação da fronteira do quociente com o modelo-padrão de \(S^2_{4,*}\);
3. a imagem de \(\Phi(d)\) nessa identificação.

A escolha de direção resolve a existência de um apontamento geométrico, não identifica retroativamente a convenção de uma figura ou de uma execução computacional.

## 6. Auditoria do atlas kht++

A Etapa 119 examinou o repositório kht++ no commit a8be0afe9d8e80396449eeb891930b62f47a0cf8, incluindo Tangles.h, Tangles.cpp, Complex.h, Complex.cpp e docs/Input.md.

A classe Tangle guarda slices, cuts, orientações superior/inferior, um indicador de simetria e a opção de correção de orientações. Não há campo ou argumento que marque um dos quatro extremos como (*), nem campo que armazene a direção de Sakuma.

O prefixo s. registra a codificação de uma strong inversion em diagramas simétricos, mas não seleciona um dos quatro extremos. Além disso, as palavras do atlas \(T_{4_1}\) e \(T_b\) auditadas na Etapa 119 não começam por s.; seus vetores superiores \((1,0)\) e \((1,1)\) codificam orientações dos fios no corte superior, não uma direção de Sakuma nem o puncture especial.

Assim, não existe função que recupere \(\Phi(d)\) somente desses campos: a informação necessária não está na estrutura de dados. Isso é uma conclusão sobre a implementação auditada, não uma impossibilidade topológica de recuperar o dado quando se acrescenta uma descrição geométrica externa.

## 7. Separação de três escolhas que não devem ser confundidas

1. **Strong inversion:** escolhe a involução \(h\), e portanto o tangle quociente.
2. **Direção:** escolhe um half-axis e a orientação do eixo; por \(\Phi\), aponta um dos quatro extremos.
3. **Parametrização/framing do tangle:** identifica a fronteira com o modelo de quatro punctures, incluindo a ordem cíclica e os arcos parametrizadores.

A escolha 2 produz um extremo no tangle geométrico. A escolha 3 é necessária para dizer se esse extremo é, por exemplo, o superior esquerdo do desenho padrão. A palavra de Morse do kht++ não registra por si só as três camadas.

A Etapa 85 identifica visualmente o puncture especial como superior esquerdo na Figura 13(a) de KWZ24 para o exemplo ilustrativo ali apresentado. A Etapa 107 e a Etapa 98 explicam por que essa identificação não pode ser transferida automaticamente para o tangle \(T_{4_1}\) sem uma identificação marcada de sua fronteira.

## 8. Resultado e classificação

- **Fato publicado:** uma strong inversion produz no exterior dois arcos fixos, cujo quociente é um tangle de quatro extremidades (KWZ21b, §1).
- **Fato publicado:** uma direção consiste em orientação do eixo e escolha de um half-axis; ela ordena os dois pontos de interseção do eixo com o nó (Sakuma; Di Prisa; Boyle–Issa).
- **Construção demonstrada:** fixada a identificação geométrica do quociente, há uma bijeção entre as quatro direções e os quatro extremos; o extremo inicial do arco selecionado é o apontamento natural (*).
- **Verificado no código:** a implementação kht++ auditada não armazena a direção nem o extremo distinguido.
- **Não determinado:** qual direção e qual identificação marcada de fronteira foram usadas para o puncture especial do tangle de figure-eight nas entradas específicas de KWZ/kht++.
- **Não determinado:** a correspondência entre o puncture superior esquerdo da Figura 13(a) e um extremo de cada quociente de strong inversion de 4₁.
- **Sem alegação de originalidade ou prioridade.** Pesquisa em andamento; bibliografia preliminar.

## 9. Referências

- M. Sakuma, “On Strongly Invertible Knots”, §1, *Algebraic and Topological Theories* (1986), 176–196.
- A. Di Prisa, “Equivariant algebraic concordance of strongly invertible knots”, *Journal of Topology* (2024), §2.1. DOI 10.1112/topo.70006.
- K. Boyle e A. Issa, “Equivariant algebraic concordance of strongly invertible knots”, Definitions 2.1, 2.5 e Remark 2.3.
- A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, §1, pp. 225–226. DOI 10.2140/obs.2022.5.223.
- KWZ19, “Immersed Curves in Khovanov Homology”, Definition 1.11.
- Diário de pesquisa, Etapas 85, 98, 107, 119 e 126.
