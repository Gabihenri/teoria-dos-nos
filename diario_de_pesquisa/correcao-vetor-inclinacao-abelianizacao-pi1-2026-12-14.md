# Correção de escopo: vetor de inclinação não é abelianização de π1 — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** correção conceitual necessária; cálculo geométrico principal continua em aberto.

## 1. Correção do registro anterior

No texto “Obstrução dos invariantes abelianos no teste do twist horizontal”, a expressão “deslocamento de deck” foi usada de modo excessivamente amplo. A matriz \(D=\begin{pmatrix}1&2\\0&1\end{pmatrix}\) transforma o vetor de direção/deslocamento de uma reta levantada \((a,b)\) em \((a+2b,b)\), e fixa vetores horizontais \((a,0)\). Isso é um cálculo correto sobre inclinações e vetores no recobrimento planar.

**Mas não é, por si só, o cálculo da ação induzida na abelianização do grupo fundamental \(\pi_1(S^2_{4,*})\).** O recobrimento \(\mathbb R^2\setminus\mathbb Z^2\to S^2_{4,*}\) citado no artigo não deve ser tratado sem justificativa como o recobrimento universal, nem a classe de uma curva imersa pode ser reduzida a um único vetor de \(\mathbb Z^2\).

Portanto, a frase anterior de que “a informação homológica/abelianizada que detecta a inclinação horizontal não distingue” deve ser lida somente como: **o vetor de inclinação e sua imagem por \(D\) coincidem no caso horizontal**. Não se concluiu igualdade na abelianização de \(\pi_1\), e não se demonstrou que essa seja uma obstrução completa ou mesmo a abelianização relevante.

## 2. O que a fonte primária realmente estabelece

A Definição 2.4 de Kotelskiy–Lidman–Moore–Watson–Zibrowius define \(r_n(0)\) e \(s_{2n}(0)\) por meio de curvas levantadas à cobertura planar \(\mathbb R^2\setminus\mathbb Z^2\). A Figura 5(d) fornece desenhos dos levantamentos, mas não uma palavra de grupo fundamental, uma parametrização analítica ou uma tabela de cruzamentos. A legenda afirma invariância de \(r_n(0)\) pelo twist indicado, não declara o mesmo para \(s_{2n}(0)\).

A Seção 2.1 descreve componentes compactas como imersões de \(S^1\) consideradas até homotopia regular e que definem, até conjugação, elementos primitivos de \(\pi_1(S^2_{4,*})\). Esse é o objeto que precisa ser calculado para uma obstrução por classe livre.

Fontes: https://pmc.ncbi.nlm.nih.gov/articles/PMC11139753/ (Seção 2, Definição 2.4 e Figura 5); DOI 10.1007/s00208-023-02697-5.

## 3. Protocolo corrigido

1. Fixar uma identificação explícita de \(S^2_{4,*}\) com um disco/plane puncturado, rotular os três geradores livres e escolher caminhos-base.
2. Extrair uma parametrização ou palavra cíclica de \(s_2(0)\) da definição geométrica; não deduzir uma palavra exata apenas da imagem esquemática.
3. Calcular o automorfismo de \(F_3\cong\pi_1(S^2_{4,*})\) induzido pelo mapping class \(D\), com convenção de orientação e composição declarada.
4. Comparar a palavra de \(s_2(0)\) com sua imagem até conjugação e inversão se a orientação da curva for esquecida.
5. Se a classe livre coincidir, comparar a homotopia regular da imersão e depois a bigraduação nos arcos parametrizadores.

## 4. Resultado que permanece válido

A ambiguidade matricial continua correta: duas matrizes de \(SL(2,\mathbb Z)\) com a mesma primeira coluna diferem à direita por \(T_k=\begin{pmatrix}1&k\\0&1\end{pmatrix}\). Assim, a independência da definição de \(s_{2n}(p/q)\) em relação à escolha de matriz exige verificar a ação do estabilizador sobre a curva-base especial.

Também permanece correto que \(D\) fixa a inclinação horizontal e age trivialmente em \(\mathbb Z^2/2\mathbb Z^2\). O que se retira é a identificação automática desses fatos com a abelianização de \(\pi_1(S^2_{4,*})\).

**Conclusão:** nenhum resultado de invariância ou não-invariância de \(s_2(0)\) foi obtido. Não afirmar \(\Delta_D(0)=1\). Estudo em andamento, sem alegação de originalidade/prioridade, bibliografia preliminar.
