# Apresentação do módulo de Alexander: sequência de Mayer–Vietoris

## 1. Configuração geométrica

Seja (K\subset S^3) um nó orientado, (X=S^3\setminus\operatorname{int}N(K)) seu exterior e (F\subset X) uma superfície de Seifert conexa de gênero (g). Tome uma vizinhança bicolar (F\times[-\epsilon,\epsilon]) e denote por (Y) o espaço obtido ao cortar (X) ao longo de (F).

O recobrimento cíclico infinito (\widetilde X\to X) é obtido colando cópias (Y_n), (n\in\mathbb Z), de modo que a face positiva de uma cópia é identificada com a face negativa da seguinte. A transformação de deck (t) desloca (Y_n) para (Y_{n+1}).

Ponha (\Lambda=\mathbb Z[t,t^{-1}]). A homologia das famílias de cópias é naturalmente descrita por tensores com (\Lambda).

## 2. Sequência exata

A aplicação de Mayer–Vietoris para essa união infinita contém o trecho
\[
H_1(F;\mathbb Z)\otimes\Lambda
\xrightarrow{\ i_+-t i_-\ }
H_1(Y;\mathbb Z)\otimes\Lambda
\longrightarrow H_1(\widetilde X;\mathbb Z)
\longrightarrow
H_0(F;\mathbb Z)\otimes\Lambda
\xrightarrow{\ i_+-t i_-\ }
H_0(Y;\mathbb Z)\otimes\Lambda.
\]

Aqui (i_+) e (i_-) são induzidas pelas duas inclusões de (F) nas faces positiva e negativa do espaço cortado. O fator (t) registra que as duas faces adjacentes pertencem a cópias consecutivas.

Como (F) e (Y) são conexos, ambos os grupos (H_0) são isomorfos a (\mathbb Z). Com geradores compatíveis, a última seta é multiplicação por (1-t) (ou (t-1), conforme a orientação da seta). Ela é injetiva em (\Lambda), pois (\Lambda) é um domínio integral e (1-t\ne0).

Logo, o termo de conexão para (H_0) tem núcleo zero e a sequência fornece
\[
\boxed{H_1(\widetilde X;\mathbb Z)
\cong\operatorname{coker}(i_+-t i_-).}
\]

Esta é a apresentação homológica central; não se pode omitir o termo de (H_0) sem justificar sua injetividade.

## 3. Posto dos grupos e matriz

Temos
\[
H_1(F;\mathbb Z)\cong\mathbb Z^{2g},
\qquad
H_1(Y;\mathbb Z)\cong\mathbb Z^{2g}.
\]
O segundo posto segue da dualidade de Alexander para uma superfície conexa de gênero (g) embutida em (S^3): o complemento cortado tem primeiro grupo de homologia livre de posto (2g). Assim, a aplicação (i_+-t i_-) é representada por uma matriz quadrada (2g\times2g) sobre (\Lambda).

Escolha uma base (\alpha_1,\ldots,\alpha_{2g}) de (H_1(F)) e a base dual (\beta_1,\ldots,\beta_{2g}) de (H_1(Y)) para o emparelhamento de enlace, com convenção
\[
\operatorname{lk}(\beta_i,\alpha_j)=\delta_{ij}.
\]
Fixamos a convenção de matriz de Seifert
\[
V_{ij}=\operatorname{lk}(\alpha_j^+,\alpha_i),
\]
onde (\alpha_j^+) é o empurrão de (\alpha_j) para a face positiva.

Com essa convenção, os coeficientes de (i_+(\alpha_j)) na base (\beta_i) são (V_{ij}). Os coeficientes de (i_-(\alpha_j)) são (V_{ji}), pois o empurrão negativo pode ser deslocado para o outro ciclo no cálculo de enlace. Portanto, a matriz de (i_+-t i_-) é
\[
\boxed{V-tV^T.}
\]

Alguns textos definem a matriz de Seifert com os índices trocados ou escolhem (t^{-1}) como gerador de deck. Nesses casos aparece a transposta, (V^T-tV), ou a substituição (t\leftrightarrow t^{-1}). Essas diferenças não alteram o polinômio de Alexander como classe de associação por unidades de (\Lambda), mas a convenção deve ser declarada antes de comparar fórmulas.

## 4. Consequência: apresentação e ordem

Com as convenções acima,
\[
A_K=H_1(\widetilde X;\mathbb Z)
\cong\operatorname{coker}(V-tV^T).
\]
Como (V-V^T) é unimodular para uma superfície de Seifert de nó, a especialização em (t=1) tem determinante (1); em particular, (det(V-tV^T)) não é o polinômio nulo.

Para uma apresentação quadrada (\Lambda^{2g}\xrightarrow{V-tV^T}\Lambda^{2g}\to A_K\to0), o primeiro ideal de Fitting é gerado pelo único menor maximal:
\[
\operatorname{Fitt}_0(A_K)=
\big(\det(V-tV^T)\big).
\]
O ideal de Fitting depende apenas do módulo apresentado, não da apresentação escolhida. Como as unidades de (\Lambda) são (\pm t^n), determinantes provenientes de superfícies de Seifert distintas são associados por uma unidade.

Isso conclui a rota de invariância do determinante **desde que** se aceitem os fatos topológicos usados para a decomposição, a dualidade de Alexander e a identificação dos mapas de inclusão com os enlaces.

## 5. Auditoria lógica e pontos que exigem referência

**Derivado nesta etapa:** a sequência exata relevante, a injetividade da seta em (H_0), a descrição como cokernel e a consequência formal para o ideal de Fitting.

**Fatos topológicos utilizados:** construção do recobrimento por cópias do espaço cortado; (H_1(Y)\cong\mathbb Z^{2g}); identificação dos coeficientes das inclusões com os enlaces positivos/negativos. Esses fatos precisam ser confrontados com uma referência padrão e com a convenção de orientação adotada.

**Cuidado de convenção:** a fórmula exata (V-tV^T) depende da definição dos índices de (V) e da escolha do gerador (t). A apresentação pode surgir com transposta ou (t^{-1}) em outra convenção.

**Estatuto:** argumento detalhado de apresentação, com dependências topológicas explicitadas; não é ainda uma prova independente de todos os lemas de topologia algébrica utilizados. Não há alegação de novidade.
