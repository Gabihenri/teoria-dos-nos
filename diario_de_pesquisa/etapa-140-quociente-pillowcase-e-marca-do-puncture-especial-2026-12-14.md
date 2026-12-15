# Etapa 140 — Quociente pillowcase e marca do puncture especial — 14/12/2026

## 1. Objetivo e resultado

A Etapa 139 localizou os quatro pontos fixos da involução \(H\) no toro periférico:
\[
\operatorname{Fix}(H)=\{Q_0,Q_2,m_4,m_{11}\}.
\]
Nesta etapa construímos o quociente celular e confrontamos sua interpretação com a definição original de KWZ.

Resultado principal: o quociente do toro pela involução é uma esfera com quatro pontos de ramificação. Esses quatro pontos são precisamente os quatro punctures do limite do tangle quociente. A estrela de KWZ não é um quinto puncture: ela distingue um dos quatro extremos já existentes. A construção do quociente, sem uma marcação adicional do extremo, não escolhe qual dos quatro recebe a estrela.

## 2. Quociente topológico

A involução \(H\) é uma involução não trivial, preservadora de orientação, do toro periférico. Seu conjunto de pontos fixos tem quatro elementos, determinados na Etapa 139.

Pelo teorema de Riemann–Hurwitz para a cobertura duplamente ramificada
\[
\pi:T^2\longrightarrow T^2/\langle H\rangle,
\]
temos
\[
\chi(T^2)=2\chi(T^2/\langle H\rangle)-4.
\]
Como \(\chi(T^2)=0\), segue:
\[
\chi(T^2/\langle H\rangle)=2.
\]
O quociente é orientável e fechado; portanto:
\[
\boxed{T^2/\langle H\rangle\cong S^2.}
\]
Os quatro pontos \(Q_0,Q_2,m_4,m_{11}\) são os quatro pontos de ramificação da aplicação \(\pi\).

Esta é a descrição topológica usual do pillowcase: o toro é a cobertura dupla da esfera ramificada em quatro pontos.

## 3. Verificação pela estrutura celular explícita

Na estrutura celular da Etapa 139, \(H\):
- fixa os vértices \(Q_0,Q_2\);
- permuta \(Q_1,Q_3\);
- fixa como conjuntos duas arestas laço, cujos pontos médios são \(m_4,m_{11}\), trocando os extremos de cada aresta;
- permuta em pares as outras dez arestas;
- permuta em pares as oito faces triangulares.

Para obter uma estrutura celular compatível com a ação, subdividimos cada uma das duas arestas invariantes em seu ponto médio. No quociente:
- os quatro vértices originais produzem três órbitas: \([Q_0]\), \([Q_2]\), \([Q_1,Q_3]\);
- os dois pontos médios acrescentam dois vértices de ramificação;
- as doze arestas subdivididas produzem sete órbitas de arestas: uma para cada metade identificada das duas arestas invariantes e cinco para os outros pares;
- as oito faces produzem quatro órbitas.

Assim, a estrutura celular quociente tem:
\[
(V,E,F)=(5,7,4)
\]
e
\[
\chi=5-7+4=2.
\]
A contagem celular confirma independentemente o resultado de Riemann–Hurwitz.

Os quatro pontos de ramificação são:
\[
\boxed{\pi(Q_0),\ \pi(Q_2),\ \pi(m_4),\ \pi(m_{11}).}
\]
Como cada um é fixo, sua órbita tem um elemento; os quatro pontos permanecem distintos no quociente.

## 4. Interpretação como os quatro extremos do tangle

Para uma strong inversion de um nó, o quociente do exterior pela involução é um tangle em uma bola. A restrição do quociente à fronteira periférica é a aplicação dupla ramificada acima. Os quatro pontos de ramificação são os quatro extremos do tangle na esfera de fronteira.

Portanto, a partir da marcação simplicial da Etapa 139, obtemos uma identificação do conjunto dos quatro extremos com:
\[
E(T)=\{\pi(Q_0),\pi(Q_2),\pi(m_4),\pi(m_{11})\}.
\]

O que ainda não está determinado é a identificação desses quatro elementos com posições diagramáticas específicas (superior esquerdo, superior direito, inferior esquerdo, inferior direito) em uma figura publicada. Para isso, é necessário um homeomorfismo de fronteira marcado, compatível com a parametrização do tangle, e não apenas a equivalência abstrata das esferas.

Também não determinamos, nesta etapa, como os dois componentes de \(\operatorname{Fix}(H)\) no exterior conectam os quatro pontos no toro periférico. A ação no toro fornece os pontos de extremidade, mas a identificação dos arcos fixos no exterior requer a triangulação do exterior com a involução estendida, ou uma descrição equivalente do eixo.

## 5. O que significa exatamente o puncture especial de KWZ

A leitura direta de Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, §5.1, p. 1498, é decisiva:

> Um pointed Conway tangle é um Conway tangle de quatro extremos em \(B^3\), junto com a escolha de um extremo distinguido, marcado por \(*\).

Logo, \(S^2_{4,*}\) continua sendo a esfera com quatro punctures. O símbolo \(*\) marca um desses quatro punctures; não adiciona um quinto puncture.

A mesma seção afirma que as curvas invariantes vivem na fronteira da bola menos os quatro extremos. A parametrização da esfera pontuada é a indicada na Figura 13(a), e a estrela é parte dos dados do tangle apontado.

A distinção tem consequências estruturais:
- \(\operatorname{Mod}(S^2_{4,*})\) é o grupo de classes de mapeamentos que fixa o puncture especial;
- KWZ24 §5.1, Remark 5.3, explica que sobre \(\mathbb F_2\) a escolha de \(*\) só entra na segunda etapa da construção dos invariantes; fora da característica 2, ela também afeta os sinais na primeira etapa;
- o Theorem 5.2 expressa a equivariância dos invariantes sob a ação de \(\operatorname{Mod}(S^2_4)\), mas isso não escolhe, por si só, qual extremo foi apontado.

Assim, o problema restante é uma escolha de marcação entre quatro possibilidades:
\[
\pi(Q_0),\quad \pi(Q_2),\quad \pi(m_4),\quad \pi(m_{11}).
\]
Não existe um quinto ponto a localizar.

## 6. O que as orientações do atlas kht++ não resolvem

As orientações superior e inferior registradas no atlas kht++ são orientações dos fios no diagrama de tangle. Elas não constituem, sem uma regra adicional publicada, uma marcação de um dos quatro extremos como \(*\).

Para identificar o puncture especial precisamos de pelo menos um dos seguintes dados:
1. uma figura ou convenção do artigo KWZ que associe explicitamente o tangle \(T_{4_1}\) a um extremo marcado;
2. um arquivo-fonte do exemplo que registre a escolha de pointed tangle ou a parametrização da fronteira;
3. uma equivalência explícita entre o diagrama kht++ e a parametrização de KWZ, preservando o extremo distinguido;
4. uma convenção de orientação/basepoint que os autores declarem equivalente à escolha de \(*\).

Na ausência desse dado, as quatro escolhas são possíveis no nível da geometria do tangle não apontado. Não escolhemos uma por conveniência visual.

## 7. Conclusões classificadas

- **Demonstrado:** \(T^2/\langle H\rangle\cong S^2\), com quatro pontos de ramificação.
- **Demonstrado:** os quatro pontos de ramificação são as imagens de \(Q_0,Q_2,m_4,m_{11}\).
- **Demonstrado:** esses pontos são os quatro extremos do tangle quociente, como conjunto não ordenado.
- **Confirmado pela fonte primária KWZ24:** \(*\) marca um dos quatro extremos; não é um quinto puncture.
- **Não determinado:** qual dos quatro extremos é o escolhido por KWZ no exemplo associado ao figure-eight.
- **Não determinado:** a correspondência com os quatro cantos de um diagrama específico e a conexão dos extremos pelos arcos do eixo no exterior.

## 8. Próxima etapa

A Etapa 141 deve voltar às fontes primárias de KWZ19/KWZ21a e ao atlas kht++ para localizar uma escolha explícita de pointed end no exemplo do figure-eight. A busca deve distinguir rigorosamente:
- o tangle não apontado;
- o tangle orientado;
- o tangle apontado;
- a parametrização da esfera de quatro punctures.

Se nenhum registro explícito existir, o resultado correto será uma classe de quatro possíveis identificações relacionadas pela simetria, não uma escolha arbitrária.

## 9. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), §5.1, pp. 1498–1500, em particular Definition do pointed Conway tangle, Remark 5.3, Theorem 5.2 e Figure 13. https://doi.org/10.1112/S0010437X24007152
- A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), §2. https://doi.org/10.1007/s00208-023-02697-5
- Diário de pesquisa, Etapas 133–139.
