# Refinamento do alvo geométrico: regular homotopy e a Figura 5 — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** convenções da fonte primária auditadas; comparação explícita de \(D(s_2(0))\) ainda pendente.

## 1. Categoria correta

Em *Cosmetic operations and Khovanov multicurves*, Seção 2, os componentes compactos imersos são considerados até **regular homotopy** (homotopia regular), e não simplesmente como curvas embutidas até isotopia ambiente. Portanto, o teste primário deve comparar a classe de homotopia regular da imersão no quatro-punctured sphere. A isotopia ambiente pode ser mencionada como uma noção mais forte quando aplicável, mas não deve substituir silenciosamente a equivalência usada pelo artigo.

## 2. O que a Figura 5 efetivamente diz

A legenda da Figura 5 afirma explicitamente que \(r_n(0)\) é invariante sob o Dehn twist que intercambia os dois punctures inferiores, embora isso não seja visualmente aparente. A legenda não afirma invariância de \(s_{2n}(0)\), mas o silêncio da legenda não é prova de não-invariância.

A Definição 2.4 define \(s_{2n}(p/q)\) como imagem de \(s_{2n}(0)\) por uma matriz \(\begin{pmatrix}q&r\\p&s\end{pmatrix}\) com determinante 1. Para \(p/q=0\), permanece a liberdade de multiplicar pela matriz estabilizadora horizontal. A questão é precisamente se essa liberdade altera a classe regular-homotópica do representante especial.

O Teorema 2.5 classifica componentes de invariantes de Khovanov por tipo, inclinação, comprimento e bigraduação. Ele não deve ser usado isoladamente como prova de que a ação de todo elemento do estabilizador fixa o representante-base \(s_{2n}(0)\).

## 3. Teste algébrico já confirmado

Na convenção da Definição 2.4, \(D=\begin{pmatrix}1&2\\0&1\end{pmatrix}\) atua no recobrimento por \((x,y)\mapsto(x+2y,y)\). Assim, fixa a inclinação horizontal e é a identidade módulo 2. Isso preserva a classe de paridade dos punctures no recobrimento, mas não determina a classe regular-homotópica da curva imersa.

## 4. Próxima etapa de cálculo

Extrair do desenho da Figura 5(d) uma codificação combinatória completa do lift de \(s_2(0)\), incluindo sequência de passagens pelos punctures e a conexão central; aplicar \(D\) e \(D^{-1}\); então comparar os representantes no quociente, primeiro por invariantes de homotopia livre/conjugação em \(\pi_1(S^2_{4,*})\) e depois por um argumento de homotopia regular ou isotopia adequado. A codificação não pode ser inferida apenas da legenda ou de um esboço esquemático.

**Conclusão atual:** nenhuma decisão entre invariância e não-invariância. Não afirmar \(\Delta_D(0)=1\). A bigraduação \(\mathbb Z^2\) continua sendo uma segunda comparação, independente da geometria subjacente.
