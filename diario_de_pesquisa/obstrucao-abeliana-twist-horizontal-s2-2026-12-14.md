# Obstrução dos invariantes abelianos no teste do twist horizontal — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** dedução algébrica demonstrada; classe de homotopia regular de \(s_2(0)\) ainda não decidida.

## 1. Leitura direta da Figura 5(d)

Foi inspecionada a página 2912 da versão editorial em PDF de *Cosmetic operations and Khovanov multicurves* (Kotelskiy–Lidman–Moore–Watson–Zibrowius, Math. Ann. 389 (2024), 2903–2930, DOI 10.1007/s00208-023-02697-5). A figura define os levantamentos \(\widetilde{s}_{2n}(0)\) e \(\widetilde{r}_n(0)\). O desenho superior mostra dois blocos de \(2n\) punctures para o tipo especial; o inferior, dois blocos de \(n\) punctures para o tipo racional. Para \(n=1\), o diagrama esférico de \(s_2(0)\) já tem configuração imersa distinta da curva racional \(r_1(0)\).

A figura é uma especificação geométrica esquemática: não fornece coordenadas, parametrização por partes, palavra em grupo fundamental ou lista exata dos cruzamentos. Logo, não é lícito digitalizar o desenho como se fosse uma definição métrica exata.

Fonte: https://doi.org/10.1007/s00208-023-02697-5 (Figura 5, p. 2912; Definição 2.4).

## 2. Cálculo da ação nos deslocamentos de deck

Na convenção da Definição 2.4, o twist considerado tem levantamento linear
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad D(x,y)=(x+2y,y).
\]
Se um levantamento de curva tem vetor de deslocamento de deck \(v=(a,b)\in\mathbb Z^2\), a imagem tem deslocamento
\[
D(v)=(a+2b,b).
\]
Em particular, para uma curva de inclinação horizontal, \(b=0\), e portanto
\[
D(a,0)=(a,0).
\]
O mesmo vale para \(D^{-1}\). Assim, o deslocamento de deck e a informação homológica/abelianizada que detecta a inclinação horizontal não distinguem \(\widetilde{s}_{2n}(0)\) de sua imagem por \(D\).

Além disso, módulo \(2\mathbb Z^2\), \(D\) é a identidade. Isso explica por que testes apenas de inclinação, classe de paridade ou deslocamento abeliano são insuficientes.

## 3. Consequência metodológica

A comparação precisa reter informação não abeliana e a estrutura da imersão. Um teste adequado deve:

1. escolher ponto-base e caminhos de referência no quatro-punctured sphere;
2. codificar a curva como palavra/conjugacy class no grupo fundamental livre apropriado, respeitando a identificação do ponto especial;
3. aplicar o automorfismo induzido por \(D\) e comparar a classe de conjugação;
4. se as classes livres coincidirem, ainda verificar homotopia regular da imersão, incluindo os dados de rotação locais;
5. só então comparar a bigraduação nos arcos parametrizadores.

A igualdade das classes abelianas é condição necessária, não suficiente, para a equivalência procurada. Não se conclui invariância nem não-invariância.

## 4. Estado

**Demonstrado:** o twist horizontal atua trivialmente no deslocamento de deck de qualquer classe de inclinação horizontal.

**Não demonstrado:** \(D(s_2(0))\simeq s_2(0)\) ou sua negação em homotopia regular; tampouco a afirmação para \(s_{2n}(0)\).

**Próximo passo técnico:** reconstruir a palavra não abeliana de \(s_2(0)\) a partir de uma descrição combinatória verificável da Figura 5(d), ou obter uma descrição parametrizada independente na referência primária KWZ. Não afirmar \(\Delta_D(0)=1\).

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar.
