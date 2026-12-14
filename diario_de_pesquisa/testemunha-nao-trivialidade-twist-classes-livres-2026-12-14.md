# Test explícito de não trivialidade do twist em classes livres — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** exemplo algébrico verificado no modelo padrão; ainda não é o cálculo da curva especial \(s_2(0)\).

## 1. Fonte que fixa a interpretação geométrica

Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, §7, pp. 1504–1505, afirma que o grupo de mapping classes atua no recobrimento planar por dois cisalhamentos e que o movimento de braid inferior que relaciona \(P_{2,-3}\) e \(P_{-2,-3}\) é representado por um cisalhamento. A legenda da Figura 17 diz que a relação entre esses tangles envolve meia-torção nos extremos inferiores e um flype; a transformação linear do plano leva um invariante ao outro. O texto ressalta explicitamente: essa afirmação é não graduada; os dados de graduação são sutis e importantes.

Fonte: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8 (linhas da §7 em torno da Figura 17); DOI 10.1112/S0010437X24007152.

Isso confirma a interpretação do cisalhamento como ação geométrica no modelo planar, mas não identifica por si só o automorfismo em geradores livres nem afirma que uma componente especial seja fixa.

## 2. Modelo algébrico padrão

Escolha um disco com três punctures, geradores meridianos \(x_1,x_2,x_3\), e suponha que o twist seja suportado em uma sub-superfície que contém os punctures 1 e 2. Com caminhos-base compatíveis e \(c=x_1x_2\), a ação padrão é
\[
D_*(x_1)=cx_1c^{-1},\qquad
D_*(x_2)=cx_2c^{-1},\qquad
D_*(x_3)=x_3.
\]
O twist oposto dá o inverso. Esta é uma convenção de modelo; para identificar o twist horizontal do artigo com esta fórmula, ainda é necessário casar os punctures e os caminhos-base da Figura 13(c).

Na abelianização, a conjugação desaparece e \((D_*)_{ab}=I\). Mas o automorfismo não é trivial no grupo livre nem na ação sobre classes livres em geral.

## 3. Testemunha explícita

Considere a palavra reduzida
\[
w=x_1x_3x_1^{-1}x_3^{-1}.
\]
Ela é ciclicamente reduzida e tem comprimento cíclico 4.

Aplicando o automorfismo:
\[
D_*(w)=
(cx_1c^{-1})x_3(cx_1^{-1}c^{-1})x_3^{-1},
\qquad c=x_1x_2.
\]
Após redução livre, obtém-se
\[
D_*(w)=x_1x_2x_1x_2^{-1}x_1^{-1}x_3
x_1x_2x_1^{-1}x_2^{-1}x_1^{-1}x_3^{-1}.
\]
Esta palavra também é ciclicamente reduzida e tem comprimento 12.

Duas palavras conjugadas em um grupo livre têm representantes ciclicamente reduzidos com o mesmo comprimento (de fato, suas palavras ciclicamente reduzidas diferem por rotação cíclica). Como 4 ≠ 12, \(w\) e \(D_*(w)\) não são conjugadas. Apesar disso, têm exatamente a mesma abelianização, pois \([w]=[D_*(w)]=0\) em \(H_1(F_3;\mathbb Z)\).

Portanto, o twist atua trivialmente em \(H_1\), mas não trivialmente nas classes de conjugação de \(F_3\). Isso demonstra concretamente por que homologia não basta para detectar a ação.

## 4. O que o exemplo não prova

A palavra \(w\) é uma testemunha abstrata da não trivialidade do automorfismo. **Não é** a palavra de \(s_2(0)\), e não pode ser atribuída à curva especial com base apenas na Figura 14.

Para decidir a pergunta do projeto, ainda é preciso:
1. identificar exatamente os punctures abrangidos pelo twist horizontal;
2. fixar caminhos-base e obter o automorfismo com a convenção do artigo;
3. reconstruir a classe livre de \(s_2(0)\) a partir de uma descrição combinatória verificável;
4. comparar as palavras até conjugação (e inversão, caso a orientação da curva seja esquecida);
5. se houver igualdade de classe livre, prosseguir para homotopia regular e bigraduação.

**Conclusão:** há prova explícita de que o twist padrão não é trivial em classes livres de \(F_3\), embora seja trivial na abelianização. Não há ainda conclusão sobre a classe específica \(s_2(0)\). Não afirmar \(\Delta_D(0)=1\). Estudo em andamento, sem alegação de originalidade/prioridade.
