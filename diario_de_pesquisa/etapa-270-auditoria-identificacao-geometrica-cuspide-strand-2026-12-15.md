# Etapa 270 — Auditoria da identificação geométrica da cúspide strand — 15/12/2026

## 1. Pergunta

A cúspide de 24 triângulos reconstruída nas Etapas 259–268 é a cúspide do componente chamado *knot strand* por Ibarra–Mathews–Purcell. Falta determinar se esse componente corresponde especificamente a (K_1,K_2) ou (K_3), isto é, a qual meridiano (m_i) do sistema de Meilhan.

## 2. Fonte primária: o que Ibarra–Mathews–Purcell realmente fixa

A Seção 2 do artigo *On Geometric Triangulations of Double Twist Knots* descreve o diagrama dos Borromeanos como dois *crossing circles* delimitando discos sombreados e uma *knot strand* no plano de projeção. A Figura 2.1(a) mostra essa decomposição geométrica.

Na página impressa 4, os autores explicam que a triangulação é obtida removendo uma aresta entre dois vértices ideais da cúspide correspondente à *knot strand* e fazendo uma stellation. Em seguida afirmam que as três cúspides herdam as triangulações mostradas na Figura 2.3. A Figura 2.3(b) é explicitamente intitulada *Labeled and triangulated knot strand cusp neighborhood* e traz as setas (mu) e (lambda).

A Tabela 2.2 e a Figura 2.3(b) fixam, portanto, os dados combinatórios e a marcação periférica da cúspide da *knot strand*. A identificação da cúspide strand com a componente física da *knot strand* está sustentada diretamente pela fonte, não é uma inferência baseada apenas no número de triângulos.

## 3. Fonte diagramática independente: o que Meilhan fixa

O Exemplo 3.6 de Meilhan apresenta os três componentes dos Borromeanos rotulados (1,2,3), meridianos (m_1,m_2,m_3), arcos auxiliares (n_1,n_2,n_3), a apresentação de Wirtinger e as palavras das longitudes. A nota de rodapé especifica a convenção dos pequenos laços meridianos.

Essa fonte fixa os rótulos algébricos (m_i) no seu próprio diagrama. Entretanto, o texto não identifica o diagrama de Meilhan com a representação de Ibarra–Mathews–Purcell por uma isotopia marcada que preserve os rótulos das componentes. Tampouco fornece uma tabela de correspondência entre os três componentes de seu diagrama e as três cúspides da triangulação de oito tetraedros.

A semelhança topológica dos dois desenhos representa o mesmo enlace, mas não é, por si só, um mapa marcado entre as componentes. A identificação visual isolada também não certifica o transporte de orientações, pontos-base e caminhos periféricos.

## 4. Conclusão da auditoria

**Identificação estabelecida:**
- (C_s), a classe de vértices ideais que produz o toro com 24 triângulos, é a cúspide do componente *knot strand* na construção de Ibarra–Mathews–Purcell.
- As duas outras cúspides correspondem aos dois *crossing circles*.
- Os ciclos (mu_s,lambda_s) reconstruídos na Etapa 268 pertencem à periferia da *knot strand* na convenção da Figura 2.3(b).

**Identificação ainda não estabelecida:**
- qual dos rótulos (K_1,K_2,K_3) e (m_1,m_2,m_3) de Meilhan corresponde à *knot strand*;
- qual permutação leva a ordenação de componentes da Figura 2.1(a) à ordenação do diagrama de Meilhan;
- a compatibilidade de orientações e pontos-base entre os dois sistemas.

Assim, a cúspide está identificada geometricamente como *knot strand*, mas não pode ainda ser chamada de (T_1,T_2) ou (T_3) na ordem de Meilhan.

## 5. Consequência para a Etapa 269

A conclusão da Etapa 269 deve ser lida com esta precisão: o vetor de avaliação do meridiano (mu_s) é um vetor unitário, mas sua posição entre as três coordenadas (m_1,m_2,m_3) permanece indeterminada. A avaliação nula de todas as classes meridianas na longitude preferida permanece válida, pois os números de ligação par a par dos Borromeanos são zero.

Não se alteram as matrizes abstratas (R_j); apenas não se atribui ainda um índice numérico à cúspide strand.

## 6. Próxima construção necessária

Para resolver a permutação sem adivinhação, é necessário produzir uma identificação marcada entre os dois diagramas. Um procedimento verificável é:
1. reconstruir os três componentes como curvas orientadas em diagramas combinatórios;
2. registrar, para cada componente, os cruzamentos em que passa por cima e por baixo e a ordem cíclica dos arcos;
3. construir uma bijeção entre os arcos/complementos de regiões dos dois diagramas que preserve incidências e sinais de cruzamento;
4. verificar que a bijeção leva os meridianos positivos e as longitudes preferidas às curvas correspondentes;
5. somente então transferir o rótulo (m_i) para a cúspide (C_s).

A mera equivalência não marcada dos enlaces não basta para fixar essa bijeção.

## 7. Classificação e fontes

**Resultado documental:** identificação de (C_s) com a *knot strand* na triangulação de Ibarra–Mathews–Purcell.

**Resultado negativo útil:** os dois artigos consultados não fornecem, nas passagens examinadas, uma correspondência explícita e marcada entre a *knot strand* e um índice específico (m_i) do diagrama de Meilhan.

**Não realizado:** não foi inferida uma permutação por aparência visual; não foram alterados os ciclos periféricos; não foram calculados valores de cochains por aresta.

Referências:
- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, Seção 2.1, Figura 2.1, Tabela 2.2 e Figura 2.3, especialmente pp. 3–5. PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf
- J.-B. Meilhan, “Linking number and Milnor invariants”, Exemplo 3.6 e nota 2, pp. 4–5 do PDF. https://arxiv.org/abs/1812.03319
- Etapas 235, 259, 268 e 269 deste diário.

Nenhuma alegação de novidade é feita.
