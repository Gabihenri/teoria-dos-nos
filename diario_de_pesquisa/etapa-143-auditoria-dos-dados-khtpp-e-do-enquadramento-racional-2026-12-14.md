# Etapa 143 — Auditoria dos dados kht++ e do enquadramento racional — 14/12/2026

## 1. Pergunta e método

A Etapa 142 concluiu que a convenção noroeste de Lewark–Zibrowius não pode ser transportada diretamente ao tangle quociente de uma strong inversion. Nesta etapa, voltamos à fonte computacional primária: as páginas HTML do atlas kht++ e a documentação de entrada e opções do próprio programa.

O objetivo é determinar exatamente quais dados os exemplos \(4_1^1\) e \(4_1^2\) registram, o que a opção de quociente fixa sobre o enquadramento e se algum desses dados marca um dos quatro extremos como \(*\).

## 2. Os dois arquivos de entrada do figure-eight

O atlas público kht++ apresenta dois exemplos separados na pasta de inversões fortes de nós 2-bridge:

### Exemplo \(4_1^1\)

A página 4_1-1 informa a palavra de Morse
\[
\texttt{s.l1.y0.y0.x1.u2}
\]
com a linha de orientação
\[
\texttt{,1}.
\]
O comentário identifica o exemplo como “Symmetry 1” do nó 2-bridge associado à fração \(5/2=[2,2]\), seguindo Sakuma, Proposição 3.6, simetria 1.

### Exemplo \(4_1^2\)

A página 4_1-2 informa
\[
\texttt{s.l1.x0.x0.y1.u2}
\]
também com a linha
\[
\texttt{,1}.
\]
O comentário identifica “Symmetry 2” para a mesma fração \(5/2=[2,2]\), seguindo Sakuma, Proposição 3.6, Caso (1), simetria 2.

Portanto, o atlas não apresenta um único diagrama genérico de \(4_1\): fornece entradas distintas para as duas inversões fortes. A distinção coincide com a convenção de sobrescritos \(1,2\) usada por Kotelskiy–Watson–Zibrowius.

## 3. O que a palavra de entrada e a linha ,1 significam

A documentação docs/Input.md do kht++ explica o formato especial de inversões fortes:

- o prefixo s. indica que o diagrama deve ser interpretado como um nó fortemente invertível;
- o desenho mostra o eixo de simetria como uma linha vertical pontilhada e apenas uma metade do diagrama;
- a outra metade é obtida por rotação de \(180^\circ\) em torno do eixo vertical;
- apenas uma orientação deve ser especificada, por 0 ou 1.

A mesma documentação explica que a linha após a vírgula registra a orientação de uma extremidade superior do tangle de entrada, com convenção \(1=\uparrow\) e \(0=\downarrow\). Assim, o ,1 dos dois arquivos é dado de orientação do diagrama de entrada.

**Não é**:
- uma escolha entre os quatro extremos do tangle quociente;
- uma indicação do extremo superior esquerdo;
- uma marca de puncture especial \(*\);
- uma numeração dos quatro pontos de ramificação.

A palavra de Morse e a orientação permitem reconstruir a entrada diagramática usada pelo programa, mas não constituem, por si, uma parametrização pontual da esfera de fronteira do tangle quociente.

## 4. O que a opção -q fixa: o enquadramento racional

A documentação docs/Options.md, seção “Quotients of strongly invertible knots”, afirma que a opção -q calcula os invariantes do tangle quociente da inversão forte especificada pelo diagrama simétrico.

Ela fixa o enquadramento do tangle de modo que:
- o fechamento racional de inclinação \(\infty\) seja o unknot;
- o fechamento racional de inclinação \(0\) corresponda à cirurgia pela longitude do nó.

A seção 1 do artigo KWZ 2022, pp. 225–226, dá a mesma convenção e explica que esses fechamentos são usados para selecionar o representante preferido do tangle associado à inversão forte.

Esse é um resultado importante: o atlas não calcula um tangle com enquadramento arbitrário. O representante racionalmente enquadrado é fixado por duas condições topológicas.

Mas a condição de enquadramento não equivale a fixar ponto a ponto a identificação de \(\partial B^3\) com uma esfera padrão. Em particular, as condições \(0\) e \(\infty\) selecionam classes de fechamentos racionais; não fornecem, sem dados adicionais, uma bijeção entre os quatro extremos do desenho e os quatro pontos \(\pi(Q_0),\pi(Q_2),\pi(m_4),\pi(m_{11})\).

## 5. O que as páginas do atlas mostram

As páginas HTML dos dois exemplos apresentam:
- a entrada simétrica do nó;
- a palavra de Morse;
- a orientação indicada;
- os invariantes Bar–Natan e Khovanov do tangle quociente calculado com -q.

Para \(4_1^1\), a página registra uma componente racional \(r(\infty)\) e duas componentes especiais \(s_2(0)\) no resultado de Khovanov exibido. Para \(4_1^2\), também aparece uma componente racional \(r(\infty)\) e duas componentes especiais \(s_2(0)\), com graduações distintas.

Esses dados permitem conferir que as duas entradas são computacionalmente distintas e que o enquadramento de inclinação \(\infty\) está presente na saída. Entretanto, a notação \(r(\infty)\) ou \(s_2(0)\) descreve inclinações de curvas no espaço de multicurvas; não é uma etiqueta de um extremo da fronteira.

O SVG público de \(4_1^1\) confirma visualmente a metade do diagrama e o eixo vertical pontilhado. Ele não contém a marca \(*\), coordenadas dos quatro extremos após a remoção do bairro tubular, nem o mapa de fronteira para o modelo do toro cusp de Kang–Rubinstein. A documentação de entrada explica a construção por simetria, mas não fornece a identificação marcada que falta.

## 6. Confronto com as fontes KWZ

O artigo Khovanov homology and strong inversions, §1, distingue o tangle quociente associado à inversão forte e sua versão framed. O representante preferido é fixado pelos fechamentos racionais \(0\) e \(\infty\). Na §2, os autores afirmam que, depois de escolher um extremo distinguido \(*\), as multicurvas são consideradas em
\[
S^2_{4,*}=\partial B^3\setminus\partial T.
\]

A escolha de \(*\) é, portanto, um dado adicional da construção das multicurvas. A convenção de enquadramento racional da §1 e a escolha do puncture da §2 cumprem papéis diferentes:
- o enquadramento controla como os fechamentos racionais correspondem às cirurgias;
- o puncture distingue um dos quatro extremos para a parametrização do espaço de multicurvas.

A tabela de invariantes e a numeração \(4_1^1,4_1^2\) não substituem a escolha do puncture. A numeração identifica a inversão forte segundo Sakuma, não o extremo especial.

## 7. Resultado da etapa

- **Determinado:** o atlas kht++ contém entradas separadas para as duas strong inversions do figure-eight, \(4_1^1\) e \(4_1^2\).
- **Determinado:** as palavras de entrada são s.l1.y0.y0.x1.u2 e s.l1.x0.x0.y1.u2, respectivamente, ambas com orientação ,1.
- **Determinado:** s. codifica o diagrama de nó com simetria; a outra metade é obtida por rotação de \(180^\circ\) em torno do eixo vertical.
- **Determinado:** ,1 é orientação de uma extremidade superior na entrada, não uma marca de puncture.
- **Determinado:** a opção -q escolhe o enquadramento racional com fechamento \(\infty\) trivial e fechamento \(0\) correspondente à cirurgia pela longitude.
- **Não determinado:** qual dos quatro extremos da fronteira do tangle quociente é o puncture especial \(*\) na construção específica de KWZ para \(4_1^1\) ou \(4_1^2\).
- **Não determinado:** o mapa pontual da fronteira do tangle de kht++ para o pillowcase reconstruído nas Etapas 138–140.
- **Não determinado:** se a involução \(h\) de Kang–Rubinstein corresponde à simetria 1 ou à simetria 2 de Sakuma. A conjugação marcada da Etapa 139 identifica a ação no modelo de triangulação, mas ainda não ligou esse modelo a uma das duas entradas do atlas.

## 8. Consequência e próximo passo

A lacuna foi reduzida: agora conhecemos os diagramas de entrada e o enquadramento racional do tangle, e sabemos que a linha ,1 não escolhe o puncture.

A próxima etapa deve comparar as duas inversões fortes no nível do exterior hiperbólico e de sua triangulação marcada:
1. determinar qual das duas simetrias de Sakuma é realizada pelo automorfismo \(H\) de Kang–Rubinstein;
2. reconstruir o mapa entre os quatro pontos fixos do toro periférico e os quatro extremos do tangle quociente com a convenção de \(0\) e \(\infty\);
3. procurar no material KWZ/kht++ uma escolha explícita de extremo para a construção de \(\widetilde{\mathrm{Kh}}\).

Até essa comparação ser feita, não atribuímos \(*\) a \(Q_0,Q_2,m_4\) ou \(m_{11}\).

## 9. Referências

- C. Zibrowius, repositório kht++, página examples/strong_inversions/2-bridge_knots/4_1-1.html. https://cbz20.raspberryip.com/code/khtpp/examples/strong_inversions/2-bridge_knots/4_1-1.html
- C. Zibrowius, repositório kht++, página examples/strong_inversions/2-bridge_knots/4_1-2.html. https://cbz20.raspberryip.com/code/khtpp/examples/strong_inversions/2-bridge_knots/4_1-2.html
- C. Zibrowius, kht++, documentação Input.md, seção “Strongly invertible knots”. https://github.com/cbz20/khtpp/blob/main/docs/Input.md
- C. Zibrowius, kht++, documentação Options.md, seções “Quotients of strongly invertible knots” e “Defining strongly invertible 2-bridge knots”. https://github.com/cbz20/khtpp/blob/main/docs/Options.md
- A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov homology and strong inversions”, Open Book Series 5 (2022), §§1–2, pp. 225–228. https://doi.org/10.2140/obs.2022.5.223
- M. Sakuma, “On strongly invertible knots”, em Algebraic and topological theories (Kinosaki, 1984), 1986, pp. 176–196.
- Diário de pesquisa, Etapas 139–142.
