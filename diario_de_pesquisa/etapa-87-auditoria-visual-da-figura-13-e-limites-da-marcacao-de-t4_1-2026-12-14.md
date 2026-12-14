# Etapa 87 — Auditoria visual da Figura 13 e limites da marcação de T4_1 — 14/12/2026

## 1. Inspeção direta do PDF

Foi examinada a imagem da página impressa 1498 de KWZ24 (PDF, página zero-indexada 32), contendo a Figura 13. A figura tem cinco painéis:
- (a) o tangle pretzel \(P_{2,-3}\);
- (b) o invariante Bar–Natan;
- (c) o invariante Khovanov;
- (d) levantamento de Bar–Natan ao plano;
- (e) levantamento de Khovanov ao plano.

No painel (a), o endpoint distinguido \(*\) é indicado pelo quadrado com asterisco no alto à esquerda. O outro quadrado junto ao endpoint inferior esquerdo não é outro puncture especial: é uma marca gráfica diferente. A leitura textual da figura como contendo dois asteriscos era imprecisa; a inspeção da imagem resolve a ambiguidade.

O painel (c) exibe os dois arcos pontilhados que parametrizam \(S^2_{4,*}\). Os painéis (d) e (e) mostram o levantamento ao plano perfurado, com os punctures especiais representados por quadrados e os outros punctures por círculos.

Fonte primária: KWZ24, Figura 13, p. 1498, PDF:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf

## 2. Correção de escopo da Etapa 85

A Figura 13 é explicitamente a figura do pretzel \(P_{2,-3}\), e não de \(T_{4_1}\). Sua função é explicar a parametrização do invariante Khovanov e a identificação padrão de \(S^2_{4,*}\) com a esfera de fronteira do tangle.

A Tabela 1 de KWZ24 apresenta um diagrama separado para \(T_{4_1}\), mas não identifica nele o endpoint distinguido nem fornece a identificação dos seus quatro endpoints com a marcação da Figura 13. A própria nota da Tabela 1 remete aos dados brutos e às orientações de tangle em KWZ21a para fixar o grading absoluto.

Consequentemente, a correspondência visual \(*\leftrightarrow 1\) obtida ao comparar a posição superior esquerda com a numeração de outro diagrama só pode ser usada como uma convenção de coordenadas depois de uma identificação explícita dos quatro endpoints. Ela não prova que o endpoint especial da cópia de \(T_{4_1}\) girada em §7.8 seja aquele endpoint.

Fontes:
- KWZ24, Tabela 1 e nota sobre dados brutos/orientações, p. 1512:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf
- KWZ24, Figura 13 e texto de §5.1, p. 1497–1498, mesma fonte.

## 3. O que §7.8 realmente determina

A seção 7.8 afirma que \(T_b\) é a soma de duas cópias de \(T_{4_1}\), depois de girar uma delas por \(\pi/2\). O texto não especifica, nesse parágrafo:
- o eixo espacial da rotação;
- o centro/linha de rotação em relação à bola;
- a identificação dos quatro endpoints antes e depois da rotação;
- o transporte dos dois arcos parametrizadores de Khovanov;
- a posição do endpoint distinguido na cópia girada.

A Tabela 2 mostra o diagrama final de \(T_b\), mas não fornece, por si só, uma isotopia marcada entre os endpoints do tangle inicial, os endpoints do tangle girado e a parametrização apontada. Assim, a expressão “girar por \(\pi/2\)” não determina uma matriz de \(PSL(2,\mathbb Z)\) sem dados geométricos adicionais.

Fonte: KWZ24, §7.8, p. 1518, e Tabela 2, p. 1519:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf

## 4. Consequência para a hipótese \(J\)

O cálculo toroidal da Etapa 85 continua correto como cálculo abstrato: no chart padrão, \(J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) fixa a origem, permuta os outros dois pontos de meia-torção adjacentes e age nos slopes por \(s\mapsto-1/s\).

Mas não há, até aqui, uma identificação comprovada entre:
1. esse automorfismo abstrato do toro;
2. a rotação espacial descrita em KWZ24 §7.8;
3. a parametrização apontada específica da cópia de \(T_{4_1}\).

Logo, a hipótese não foi confirmada nem refutada; ela permanece condicional e não pode ser usada para interpretar os slopes da Tabela 2.

## 5. Próxima tarefa documental

O documento que pode fechar a lacuna é o conjunto de dados brutos/orientações de KWZ21a para \(T_{4_1}\) e \(T_b\), acompanhado dos diagramas do atlas kht++. Precisamos localizar a marcação efetiva do endpoint distinguido e estabelecer como ela é transportada na operação de rotação e na soma vertical. O código kht++ isoladamente reconstrói a conectividade retangular, mas não determina essa isotopia marcada.

## 6. Classificação

- **Confirmado por inspeção visual:** Figura 13 é \(P_{2,-3}\); o puncture especial está no alto à esquerda; os dois arcos de parametrização aparecem no painel (c).
- **Correção:** essa posição não pode ser atribuída diretamente ao puncture especial de \(T_{4_1}\).
- **Fato textual:** §7.8 especifica soma vertical e rotação por \(\pi/2\), sem detalhar no texto o eixo, a identificação dos endpoints ou o transporte dos arcos.
- **Condicional:** a matriz \(J\) e a ação \(s\mapsto-1/s\) no modelo toroidal padrão.
- **Não determinado:** a matriz efetiva da rotação que produz \(T_b\).

Nenhuma alegação de novidade.
