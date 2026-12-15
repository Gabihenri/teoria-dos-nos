# Etapa 126 — Da direção de Sakuma ao extremo apontado de KWZ — 14/12/2026

## 1. Pergunta

A direção de um nó fortemente invertível, no sentido de Sakuma, pode fornecer o extremo distinguido (*) exigido para construir os invariantes de tangle apontado de Kotelskiy–Watson–Zibrowius (KWZ)?

A pergunta exige distinguir:
- o par não dirigido (K,h);
- a direção adicional;
- o tangle quociente de quatro extremidades;
- a escolha de um único extremo (*).

## 2. Definição original de Sakuma

M. Sakuma, “On Strongly Invertible Knots”, seção 1, p. 177, introduz uma direção para resolver as ambiguidades da soma conexa equivariante. Ela consiste em:
1. uma orientação de \(\operatorname{Fix}(h)\);
2. um ponto-base \(\infty\) situado em uma das duas componentes de \(\operatorname{Fix}(h)-K\).

A orientação do círculo fixo orienta a componente escolhida. A Figura 1.1 representa a direção com o rótulo \(\infty\) e uma seta no eixo.

Na terminologia moderna, a mesma estrutura é descrita como escolha de um dos dois half-axes, com orientação. Boyle–Issa, Definition 2.1 e Remark 2.3, explicitam que a direção também ordena os dois pontos \(K\cap\operatorname{Fix}(h)\): o primeiro é o ponto inicial do half-axis escolhido e o segundo é o ponto final.

Fontes:
- Sakuma, PDF do autor, §1, p. 177: https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- Boyle–Issa, “Equivariant algebraic concordance of strongly invertible knots”, §2.1: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.70006

## 3. Geometria do tangle quociente

Seja \(M=S^3\setminus\operatorname{int}\nu(K)\) o exterior do nó. A involução \(h\) restringe-se a \(M\), e seu conjunto fixo consiste em dois arcos próprios, com quatro extremos em \(\partial M\).

KWZ21b, §1, pp. 225–226, descreve precisamente essa construção:
\[
B^3=M/h,\qquad
T=(B^3,\tau),\qquad
\tau=\operatorname{Im}(\operatorname{Fix}(h)\cap M).
\]
Assim, os dois half-axes de \(\operatorname{Fix}(h)\setminus K\), depois de remover a vizinhança tubular de K, descem aos dois arcos do tangle de quatro extremidades.

Fonte: Kotelskiy–Watson–Zibrowius, “Khovanov homology and strong inversions”, §1, pp. 225–226, https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf.

## 4. Construção de um extremo distinguido a partir da direção

Fixe uma direção \(d\) de Sakuma. Seja \(H_d\) o half-axis escolhido, com sua orientação. No exterior \(M\), sua parte remanescente é um dos dois arcos fixos. Seja \(\bar H_d\) sua imagem no tangle quociente.

A orientação de \(H_d\) induz uma orientação de \(\bar H_d\). Definimos:
\[
\boxed{*_{d}:=\text{extremo inicial de }\bar H_d.}
\]

Essa definição converte uma direção em um extremo apontado do tangle. O extremo final da mesma corda não é escolhido; ele é o extremo oposto do arco orientado.

A construção depende apenas:
- da involução e do quociente fixados;
- da escolha do half-axis;
- da orientação desse half-axis;
- da convenção explícita de que o extremo inicial será o (*).

Não é uma identificação automática imposta pela notação de Sakuma ou por KWZ. É uma regra geométrica natural de tradução entre as duas estruturas marcadas.

## 5. As quatro direções e os quatro extremos

Para uma involução fixa (K,h), há duas escolhas de half-axis e duas orientações possíveis do eixo. Isso produz quatro direções. No tangle quociente há dois arcos e quatro extremos.

A correspondência construída acima é bijetiva:
| Direção | Arco do tangle selecionado | Extremo distinguido |
|---|---|---|
| Half-axis H₁, orientação positiva | primeiro arco | inicial de τ₁ |
| H₁, orientação oposta | primeiro arco | final de τ₁ |
| Half-axis H₂, orientação positiva | segundo arco | inicial de τ₂ |
| H₂, orientação oposta | segundo arco | final de τ₂ |

A tabela é relativa à orientação escolhida para o círculo fixo e à identificação concreta do quociente. Não atribui nomes como NW, NE, SW ou SE aos extremos sem uma figura marcada.

As operações usuais sobre direções têm uma leitura imediata:
- **axis-inverse**: mantém o mesmo half-axis e inverte sua orientação; portanto, troca o extremo inicial pelo final do mesmo arco;
- **antipode**: escolhe o half-axis complementar, com orientação coerente; portanto, passa ao extremo inicial do outro arco;
- a combinação das duas operações leva ao extremo final do outro arco.

Essa descrição é compatível com as definições de axis-inverse e antipode em Boyle–Issa, Definition 2.5.

## 6. Relação com o puncture especial de KWZ

KWZ21b, p. 228, explica que os invariantes de curvas são construídos depois de escolher um extremo distinguido (*) do tangle. O espaço \(S^2_{4,*}\) é a esfera com quatro punctures, um deles distinguido. Essa escolha é adicional quando se dispõe apenas do par não dirigido (K,h).

A Etapa 126 refina, portanto, a conclusão da Etapa 107:
- para o par não dirigido (K,h), o extremo * não é determinado;
- para o nó dirigido (K,h,d), a regra \(*_d=\) extremo inicial do arco selecionado fornece um extremo distinguido;
- isso não prova que o extremo usado nos cálculos publicados de KWZ ou no atlas kht++ seja exatamente \(*_d\). Para essa identificação histórica é preciso recuperar a direção efetivamente adotada pelos autores e a identificação concreta da fronteira.

A distinção é importante: **uma direção pode fornecer uma escolha de puncture, mas não demonstra que essa escolha foi a convenção usada em uma fonte específica**.

## 7. Consequência para o atlas kht++

A auditoria da Etapa 119 permanece correta: a estrutura de dados Tangle do kht++ não armazena o puncture especial nem a direção de Sakuma.

A tradução da Etapa 126 é informação geométrica externa que pode ser acrescentada à entrada:
1. identificar qual dos dois arcos de Morse representa o half-axis escolhido;
2. recuperar a orientação desse arco;
3. apontar seu extremo inicial como (*);
4. transportar essa marcação ao identificar a fronteira do tangle com \(S^2_{4,*}\).

As palavras de Morse e os vetores de orientação superior, isoladamente, não identificam qual arco corresponde a qual half-axis de Sakuma. Logo, ainda não podemos declarar qual extremo concreto do registro KWZ21a de \(T_{4_1}\) é o (*).

## 8. Aplicação às duas inversões do figure-eight

Pela Etapa 124:
\[
I_1(2;1)\leftrightarrow4_1^1,
\qquad
I_1(-2;-1)\leftrightarrow4_1^2.
\]

Cada uma das duas inversões admite quatro direções, portanto a regra acima produz quatro escolhas apontadas para cada tangle quociente. Não se deve confundir:
- a escolha entre as duas strong inversions, que altera o tangle quociente;
- a escolha da direção, que aponta um extremo de um dos dois arcos do tangle;
- a identificação parametrizada da fronteira, que acrescenta o círculo orientado e os arcos usados na construção de KWZ.

Não foi encontrada na passagem de Sakuma nem em KWZ21b uma declaração que fixe a direção utilizada para cada uma das entradas computacionais específicas de \(4_1^1\) e \(4_1^2\). Assim, a correspondência concreta com o atlas continua pendente.

## 9. Resultado e classificação

- **Fato publicado:** direção de Sakuma = orientação de \(\operatorname{Fix}(h)\) + escolha de uma componente de \(\operatorname{Fix}(h)-K\).
- **Fato publicado:** o exterior do nó quocientado pela involução é uma bola com tangle de quatro extremos, cujos dois arcos são imagens dos dois componentes do conjunto fixo no exterior.
- **Construção geométrica estabelecida nesta etapa:** a direção seleciona e orienta um dos dois arcos do tangle; declarar seu extremo inicial como (*) converte a direção em um tangle apontado.
- **Bijeção:** as quatro direções de uma inversão fixa correspondem aos quatro extremos, relativamente à convenção inicial/final declarada.
- **Refinamento da Etapa 107:** o puncture não é determinado pelo par não dirigido (K,h), mas pode ser determinado por uma direção escolhida.
- **Não determinado:** qual direção e qual extremo foram efetivamente usados nas entradas publicadas de KWZ21a para \(4_1^1\) e \(4_1^2\).
- **Não determinado:** transporte dessa marcação pela rotação de \(\pi/2\) na construção de \(T_b\).
- **Sem alegação de originalidade ou prioridade.** Pesquisa em andamento; bibliografia preliminar.

## 10. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986, §1, pp. 177–178.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, §§1–2, especialmente pp. 225–228. DOI 10.2140/obs.2022.5.223.
- K. Boyle, A. Issa, “Equivariant algebraic concordance of strongly invertible knots”, §2.1, Definitions 2.1, 2.2, 2.5 e Remark 2.3. https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.70006
- KWZ19, “Immersed Curves in Khovanov Homology”, Definition 1.11 e §1.4.
- Diário de pesquisa, Etapas 107, 119, 124 e 125.
