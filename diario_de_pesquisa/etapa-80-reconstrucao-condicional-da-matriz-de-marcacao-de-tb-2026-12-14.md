# Etapa 80 — Reconstrução condicional da matriz de marcação de T_b — 14/12/2026

## 1. Dados primários

Em *Thin links and Conway spheres*, §7.6, os autores afirmam que o tangle T_{4_1} tem componentes especiais no slope infinito; a Tabela 1 registra também uma componente racional no slope 4. Na §7.8, afirmam que T_b é a soma de duas cópias de T_{4_1}, após girar uma delas por pi/2. A Tabela 2 registra para T_b:
- componentes especiais nos slopes infinito e 4;
- componente racional no slope 15/4.

Fontes:
- KWZ24, §7.6 e §7.8, Tabelas 1 e 2: https://doi.org/10.1112/S0010437X24007152
- Página HTML Cambridge: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8

## 2. Hipótese de correspondência

A leitura estrutural plausível é:
- a cópia não girada conserva o slope especial infinito;
- a cópia girada transporta o componente especial de infinito para 4;
- a componente racional de slope 4 da cópia girada é transportada para 15/4.

A hipótese não é consequência automática da palavra “soma”: é necessário demonstrar que os componentes relevantes da invariância de tangle-sum são transportados dessa forma e não se fundem ou se modificam. Por isso, a reconstrução abaixo é explicitamente condicional.

Sob essa correspondência, a ação da marcação girada satisfaz:
\[
f(\infty)=4,\qquad f(4)=15/4.
\]

## 3. Determinação da transformação em PSL(2,Z)

Use a convenção de slope s=p/q representado pelo vetor (q,p), e uma matriz
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL(2,\mathbb Z)
\]
agindo à esquerda. A transformação projetiva é
\[
f(s)=\frac{c+ds}{a+bs}.
\]

Da primeira condição:
\[
f(\infty)=d/b=4.
\]
Logo d=4b. Como A é unimodular, gcd(b,d)=1; portanto |b|=1. Em PSL(2,Z), podemos escolher b=1 e d=4.

A segunda condição fornece:
\[
\frac{c+16}{a+4}=\frac{15}{4}
\quad\Longrightarrow\quad
4c+4=15a.
\]
A condição det A=1 dá:
\[
4a-c=1,\quad c=4a-1.
\]
Substituindo:
\[
4(4a-1)+4=15a
\quad\Longrightarrow\quad a=0,\ c=-1.
\]
Portanto a única matriz em PSL(2,Z) que satisfaz ambas as condições é:
\[
\boxed{A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}},
\qquad
\boxed{f(s)=4-\frac1s}.
\]

Verificação direta:
\[
f(\infty)=4,\qquad f(4)=15/4.
\]
A matriz tem determinante 1.

## 4. Fatoração e interpretação

Seja
\[
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
U=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\]
Então:
\[
A=U^4S
=\begin{pmatrix}1&0\\4&1\end{pmatrix}
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Na convenção adotada, U age por s↦s+1 e S por s↦−1/s; assim U^4S age por s↦4−1/s.

Portanto a transformação efetiva candidata não é a rotação linear pura J, mas uma rotação acompanhada de uma torção de quatro unidades da marcação. Isso é compatível com a possibilidade de que o quarto de volta espacial, quando expresso na parametrização de slopes usada nas tabelas, venha acompanhado de uma mudança de framing.

## 5. O que foi e o que não foi provado

**Demonstrado algebricamente:**
- se a transformação modular envia infinito a 4 e 4 a 15/4, então ela é única em PSL(2,Z);
- sua matriz é [[0,1],[-1,4]];
- sua ação é s↦4−1/s;
- a matriz fatoriza como ST^4.

**Evidência documental:**
- KWZ24 fornece os slopes de T_{4_1} e T_b;
- KWZ24 §7.8 fornece a descrição de T_b como tangle-sum de duas cópias de T_{4_1}, uma girada por pi/2.

**Ainda não provado:**
- que o componente especial de uma cópia e o componente racional dessa mesma cópia sejam transportados individualmente e sem alteração pelo tangle-sum;
- que os dois pares de slopes comparados sejam precisamente as imagens do mesmo summand;
- que a matriz A seja a aplicação de fronteira geométrica da rotação espacial, e não apenas a transformação modular que melhor explica os dados publicados.

Assim, [[0,1],[-1,4]] é uma reconstrução condicional fortemente apoiada pelos dados, não uma identificação geométrica concluída.

## 6. Testes pendentes

1. Recuperar a definição/diagrama de tangle sum e a convenção de marcação usada na construção de T_b.
2. Investigar a naturalidade dos componentes especiais e racionais sob o tangle-sum no formalismo de curvas imersas.
3. Comparar a matriz ST^4 com as palavras exatas do kht++ para T_{4_1} e T_b, incluindo orientações de corte e parametrização superior/inferior.
4. Verificar se a torção de quatro unidades coincide com uma mudança de framing já presente na convenção de slopes ou se decorre da própria identificação geométrica.

## 7. Classificação

- **Teorema algébrico condicional:** a única classe de PSL(2,Z) que satisfaz as duas correspondências é [ST^4].
- **Evidência forte:** os dois pares de slopes das tabelas KWZ24 encaixam exatamente na mesma transformação.
- **Hipótese geométrica:** a rotação de pi/2, na marcação adotada pelo artigo, induz [ST^4].
- **Não provado:** a naturalidade individual dos componentes sob a soma e a identificação da matriz com o mapa geométrico real.
- **Sem alegação de novidade:** a dedução é uma reconstrução a partir dos dados publicados, e precisa de auditoria geométrica adicional.


## Nota de auditoria posterior — Etapa 81

A auditoria do Teorema 5.2 e do Teorema 5.8 de KWZ24 mostrou que a matriz acima não pode ser inferida como transformação geométrica apenas dos slopes da Tabela 2. O Teorema 5.2 dá equivariância sob uma classe de mapeamento já conhecida; o Teorema 5.8 dá um pareamento de Floer para o fechamento em link, não uma regra de união componente a componente para o tangle-sum. Portanto, a matriz permanece somente a solução algébrica condicional das correspondências f(∞)=4 e f(4)=15/4. Ver Etapa 81 para a auditoria completa.
