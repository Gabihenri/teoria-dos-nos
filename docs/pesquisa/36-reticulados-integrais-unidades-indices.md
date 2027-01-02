# 36. Reticulados integrais de unidades e índices

**Estado:** capítulo de trabalho criado conforme a matriz editorial. Não havia documento-fonte numerado 36 em \`docs/pesquisa/\`. Os capítulos 26 e 29 fornecem o exemplo ciclotômico \(C_7\); os registros AH sobre \(C_{15}\) são tratados como estudos de escopo próprio, não como substitutos de uma classificação global.

## 36.1. Motivação

Em teoria algébrica dos números, o grupo de unidades de um anel de inteiros é finitamente gerado. Depois de escolher uma base para sua parte livre, subgrupos de unidades podem ser descritos por vetores inteiros. A pergunta sobre o índice deixa então de ser apenas multiplicativa e passa a ser uma questão de inclusão de reticulados.

Essa passagem é central nos capítulos 26–29: a base fundamental de unidades reais de \(\mathbb Q(\zeta_7)^+\), a condição residual que define o subgrupo \(E_0\) e o índice \(6\) das duas unidades de Bass em \(Wh(C_7)\) são afirmações de naturezas distintas. O objetivo aqui é separar os mecanismos: embeddings e reguladores, coordenadas integrais, saturação e forma normal de Smith.

## 36.2. Embeddings e o mapa logarítmico

Seja \(K\) um corpo numérico de grau \(n=r_1+2r_2\), com \(r_1\) embeddings reais e \(r_2\) pares de embeddings complexos conjugados. Escolhendo um embedding de cada par complexo, define-se
\[
\ell:K^\times\longrightarrow\mathbb R^{r_1+r_2},
\quad
x\longmapsto
\bigl(\log|\sigma_1(x)|,\ldots,\log|\sigma_{r_1}(x)|,
2\log|\tau_1(x)|,\ldots,2\log|\tau_{r_2}(x)|\bigr).
\]
Para uma unidade \(u\in\mathcal O_K^\times\), o produto das normas locais dá
\[
\sum_{i=1}^{r_1}\log|\sigma_i(u)|
+2\sum_{j=1}^{r_2}\log|\tau_j(u)|
=\log|N_{K/\mathbb Q}(u)|=0.
\]
Logo a imagem está no hiperplano
\[
H=\left\{x\in\mathbb R^{r_1+r_2}:
\sum_{i=1}^{r_1}x_i+\sum_{j=1}^{r_2}x_{r_1+j}=0\right\}.
\]

**Teorema 36.1 (Dirichlet).** O grupo de unidades de \(\mathcal O_K\) é finitamente gerado e
\[
\mathcal O_K^\times\cong\mu(K)\times\mathbb Z^{r_1+r_2-1},
\]
onde \(\mu(K)\) é o grupo finito das raízes da unidade. Sob o mapa logarítmico, a imagem das unidades é um reticulado de posto \(r_1+r_2-1\) em \(H\).

**Referência:** teorema das unidades de Dirichlet, em Neukirch, *Algebraic Number Theory*, capítulo I; ver também Cohen, *A Course in Computational Algebraic Number Theory*. O enunciado é usado como resultado clássico; não se reivindica nova demonstração do teorema geral.

No caso totalmente real de grau \(d\), o posto é \(d-1\), e o mapa é
\[
u\longmapsto(\log|\sigma_1(u)|,\ldots,\log|\sigma_d(u)|),
\quad \sum_i\log|\sigma_i(u)|=0.
\]

## 36.3. Regulador e índice

Se \(u_1,\ldots,u_r\) são unidades multiplicativamente independentes, com \(r=r_1+r_2-1\), suas imagens logarítmicas geram um subreticulado de posto \(r\). Escolhendo uma das coordenadas para omitir, forma-se a matriz logarítmica \(L(u_1,\ldots,u_r)\). O valor absoluto de seu determinante é o volume covolume do subreticulado, com a convenção usual de pesos complexos.

Quando \(u_1,\ldots,u_r\) formam uma base fundamental módulo raízes da unidade, esse determinante é o regulador \(R_K\). Se geram um subgrupo de índice finito \(m\) no grupo completo de unidades módulo torsão, então
\[
|\det L(u_1,\ldots,u_r)|=mR_K.
\]

**Demonstração da relação de índice.** Se \(\Lambda\) é o reticulado logarítmico completo e \(\Lambda'\subseteq\Lambda\) é um subreticulado de índice \(m\), um domínio fundamental de \(\Lambda'\) é uma união, salvo fronteiras, de \(m\) domínios fundamentais de \(\Lambda\). Portanto os covolumes satisfazem \(\operatorname{covol}(\Lambda')=m\operatorname{covol}(\Lambda)\). Os determinantes das matrizes de geradores calculam esses covolumes. \(\square\)

A fórmula só é útil para determinar um índice quando o regulador do reticulado completo é conhecido de maneira independente. Uma aproximação decimal isolada não prova que um conjunto de unidades seja fundamental.

## 36.4. Coordenadas integrais e reticulados

Fixada uma base fundamental \(e_1,\ldots,e_r\) do grupo de unidades módulo torsão, cada unidade do subgrupo considerado recebe um vetor de expoentes em \(\mathbb Z^r\):
\[
u_j=e_1^{a_{1j}}\cdots e_r^{a_{rj}}
\quad\longleftrightarrow\quad
v_j=(a_{1j},\ldots,a_{rj})^T.
\]
Para \(s\) geradores, a matriz \(A=(a_{ij})\in M_{r\times s}(\mathbb Z)\) representa a inclusão do subgrupo gerado no reticulado de referência.

Se \(s=r\) e \(\det A\ne0\), o subgrupo tem posto completo e
\[
[\mathbb Z^r:A\mathbb Z^r]=|\det A|.
\]
Se o posto é menor que \(r\), o índice em \(\mathbb Z^r\) é infinito; nesse caso, a saturação e os invariantes de Smith descrevem a inclusão no seu próprio invólucro racional.

## 36.5. Saturação

Para um subgrupo \(L\subseteq\mathbb Z^r\), sua saturação é
\[
\operatorname{Sat}(L)=(L\otimes_\mathbb Z\mathbb Q)\cap\mathbb Z^r.
\]
Ela é o maior subgrupo de \(\mathbb Z^r\) que contém \(L\) e tem o mesmo espaço vetorial racional.

O subgrupo \(L\) é **saturado** (ou primitivo) se \(L=\operatorname{Sat}(L)\). Equivalentemente, \(\mathbb Z^r/L\) não possui torção. Em particular, para um reticulado de posto completo, a saturação é todo \(\mathbb Z^r\); o índice mede precisamente a distância entre o subgrupo e sua saturação.

A saturação é importante porque uma lista de vetores linearmente independentes pode gerar um subgrupo próprio de índice maior que um no reticulado primitivo que ocupa o mesmo espaço racional. Independência racional, portanto, não implica geração integral.

## 36.6. Forma normal de Smith

**Teorema 36.2 (forma normal de Smith).** Para toda matriz inteira \(A\in M_{r\times s}(\mathbb Z)\) de posto \(q\), existem matrizes unimodulares \(U\in GL_r(\mathbb Z)\) e \(V\in GL_s(\mathbb Z)\) tais que
\[
UAV=\operatorname{diag}(d_1,\ldots,d_q,0,\ldots,0),
\quad d_i>0,\quad d_1\mid d_2\mid\cdots\mid d_q.
\]
Os inteiros \(d_i\) são únicos e são os fatores invariantes de Smith.

**Demonstração (esboço construtivo).** Operações elementares inteiras sobre linhas e colunas — permutar, trocar sinal e somar múltiplos inteiros — correspondem à multiplicação por matrizes unimodulares. Escolhe-se um elemento não nulo de menor valor absoluto e usa-se a divisão euclidiana para reduzir as entradas de sua linha e coluna. Se o pivô não divide alguma entrada restante, uma operação de linha/coluna introduz essa entrada na região do pivô e a divisão euclidiana reduz novamente o valor absoluto. O processo termina porque inteiros positivos não podem decrescer indefinidamente. Obtém-se um pivô que divide todas as entradas; isola-se a primeira linha e coluna e repete-se por indução na submatriz restante. Ajustes sucessivos garantem a cadeia de divisibilidade. A unicidade decorre dos ideais gerados pelos menores de cada ordem, que são invariantes sob operações unimodulares. \(\square\)

A forma de Smith fornece
\[
\operatorname{coker}(A)\cong
\mathbb Z^{r-q}\oplus\bigoplus_{i=1}^{q}\mathbb Z/d_i\mathbb Z.
\]
Para posto completo quadrado, \(|\det A|=\prod_i d_i\). Para a inclusão \(L\subseteq\operatorname{Sat}(L)\), o produto dos fatores invariantes não nulos é o índice \([\operatorname{Sat}(L):L]\).

## 36.7. Exemplo: unidades reais e unidades de Bass para \(C_7\)

Nos capítulos 26 e 29, a base fundamental do campo real \(K^+=\mathbb Q(\zeta_7+\zeta_7^{-1})\), módulo \(\{\pm1\}\), é \((\alpha,\beta)\). O subgrupo residual que corresponde a \(Wh(C_7)\) é
\[
E_0=\{\alpha^a\beta^b:a+b\equiv0\pmod3\}.
\]
Uma base integral de \(E_0\) é
\[
\eta_1=\alpha\beta^{-1},\qquad \eta_2=\beta^3.
\]
Em coordenadas na base \((\alpha,\beta)\), os vetores são \((1,-1)^T\) e \((0,3)^T\); o determinante tem valor absoluto \(3\), logo \([E^+:E_0]=3\).

As duas unidades de Bass estudadas no Capítulo 29 têm coordenadas na base \((\eta_1,\eta_2)\) dadas pelas colunas da matriz
\[
A=\begin{pmatrix}-3&0\\-2&-2\end{pmatrix}.
\]
O máximo divisor comum das entradas é \(1\), e \(|\det A|=6\). Portanto os fatores invariantes de Smith são \(1,6\), e
\[
E_0/\langle[u_{2,3}],[u_{3,6}]\rangle\cong\mathbb Z/6\mathbb Z.
\]
O índice é \(6\), não \(18\): o determinante \(18\) do Capítulo 27 era calculado na base maior \((\alpha,\beta)\), enquanto \(Wh(C_7)\) corresponde ao subreticulado residual \(E_0\) de índice \(3\).

Esse exemplo mostra por que a escolha do reticulado ambiente precisa ser declarada antes de interpretar um determinante como índice de Whitehead.

## 36.8. Limites e problemas abertos

1. O mapa logarítmico e o regulador tratam do grupo de unidades de um corpo numérico; a identificação com um grupo de Whitehead exige teoremas adicionais sobre \(K_1\), \(SK_1\), raízes da unidade e condições residuais.
2. Um determinante de coordenadas só é índice em relação à base integral e ao subgrupo ambiente explicitamente escolhidos.
3. Cálculos numéricos de reguladores precisam de controle de erro e de uma base completa independente; aproximações não certificam saturação.
4. A forma de Smith classifica uma inclusão de reticulados apresentada por matriz inteira; não prova que a matriz representa corretamente o mapa topológico ou algébrico original.
5. Os reticulados AH de \(C_{15}\) têm escopos e hipóteses próprios. Não se pode deduzir deles, sem a identificação dos mapas e do grupo ambiente, uma base global de \(Wh(C_{15})\) ou a torção da colagem geométrica original.

## 36.9. Proveniência e classificação epistemológica

Este capítulo foi criado a partir do tema reservado na matriz editorial. Não havia fonte numerada 36. O exemplo \(C_7\) é uma síntese dos capítulos 26 e 29, sem reabrir suas provas bibliográficas.

- **Teoremas externos:** teorema das unidades de Dirichlet e forma normal de Smith.
- **Demonstrado aqui:** a relação covolume/índice, a caracterização elementar da saturação e o cálculo dos fatores invariantes no exemplo \(C_7\).
- **Exemplo herdado:** a base de unidades reais e o índice \(6\) das unidades de Bass são resultados já estabelecidos nos capítulos 26 e 29; não são redemonstrados a partir de dados novos.
- **Verificação computacional nova:** nenhuma reivindicada.
- **Em aberto:** justificações globais de \(SK_1\), bases integrais de Whitehead em casos além do exemplo auditado e torções de equivalências celulares específicas.

### Referências

- Cohen, Henri. *A Course in Computational Algebraic Number Theory*. Graduate Texts in Mathematics 138. Springer, 1993.
- Neukirch, Jürgen. *Algebraic Number Theory*. Grundlehren der mathematischen Wissenschaften 322. Springer, 1999.
- Milnor, John. *Introduction to Algebraic K-Theory*. Annals of Mathematics Studies 72. Princeton University Press, 1971.

