# Etapa 102 — Detectar o twist puro por arcos relativos — 14/12/2026

## 1. Objetivo

Converter a diferença
\[
A S^{-1}=U^4=(U^2)^2
\]
em um critério geométrico testável sobre os dois arcos parametrizadores. Nesta etapa, \(S\) é a rotação padrão no chart toroidal e \(A=U^4S\) é a candidata condicional da Etapa 80. Não se afirma que \(A\) seja a rotação efetiva de §7.8 de KWZ24.

## 2. Modelo topológico

Seja \(S=S^2\setminus P\), onde \(P\) é o conjunto dos quatro punctures. Fixe uma curva simples fechada essencial \(c\subset S\), separando dois punctures de cada lado, que represente o twist associado a \(U^2\) na normalização modular já adotada.

Seja \(\alpha\) um arco orientado com extremos em \(P\), interior em \(S\), transversal a \(c\), e considere sua classe em homologia relativa \(H_1(S,P;\mathbb Z)\). A curva \(c\) também determina uma classe em \(H_1(S,P;\mathbb Z)\), pela inclusão de homologia absoluta em relativa.

## 3. Fórmula de ação do twist

Denote por \(T_c\) um twist de Dehn positivo em torno de \(c\). A fórmula de ação é
\[
[T_c^n(\alpha)]
=
[\alpha]+\varepsilon n\,(\alpha\cdot c)[c]
\quad\text{em }H_1(S,P;\mathbb Z),
\]
onde \(\alpha\cdot c\) é o número algébrico de interseção e \(\varepsilon\in\{+1,-1\}\) depende da convenção escolhida para twist positivo e orientação da superfície.

**Justificativa.** Tome uma vizinhança anular \(N(c)\). Fora dela, o twist é identidade. Cada trecho orientado de \(\alpha\) que atravessa o anel é substituído por um trecho que dá uma volta adicional em torno do núcleo. Uma passagem positiva acrescenta \(+[c]\), e uma negativa acrescenta \(-[c]\). Somando as passagens com sinal, obtém-se \((\alpha\cdot c)[c]\) para um twist e \(n\) vezes esse termo para \(T_c^n\). Os extremos de \(\alpha\) permanecem fixos, portanto a igualdade vale em homologia relativa.

Como \(c\) separa dois punctures de cada lado, sua classe não é nula em \(H_1(S;\mathbb Z)\), logo tampouco é nula em \(H_1(S,P;\mathbb Z)\).

## 4. Aplicação à diferença entre as matrizes

Pela convenção de composição à esquerda,
\[
A=U^4S=(U^2)^2S.
\]
Se \(U^2\) representa \(T_c\), então, para cada arco parametrizador \(\alpha_i\), primeiro defina
\[
\beta_i=S(\alpha_i).
\]
A diferença entre as duas previsões é
\[
[A(\alpha_i)]-[S(\alpha_i)]
=
\varepsilon\,2(\beta_i\cdot c)[c].
\]

Consequências:
- Se \(\beta_i\cdot c=\pm1\), a classe relativa muda por \(\pm2[c]\), detectando o twist adicional.
- Se \(\beta_i\cdot c=0\), esse arco isoladamente não detecta o twist por homologia relativa; pode ainda detectá-lo por sua classe de homotopia relativa ou por interseções geométricas após posição mínima.
- Se os dois arcos tiverem interseções algébricas que se cancelem, é necessário mantê-los como classes individuais, não somar os dois testes.
- A comparação exige a mesma identificação dos extremos e a mesma orientação dos arcos nas duas configurações.

## 5. O que precisamos extrair da Figura 13

Para transformar o critério em cálculo, são necessários:
1. a curva \(c\) no chart da esfera quatro-puncturada, com a convenção de slope que identifica \(U^2\);
2. os extremos precisos dos dois arcos pontilhados;
3. o caminho de cada arco, não apenas seus extremos;
4. a imagem dos caminhos pela rotação padrão \(S\);
5. os números algébricos \(\beta_i\cdot c\), ou uma palavra de homotopia relativa equivalente.

A Figura 13(d,e) mostra o levantamento ao recobrimento e informa que os arcos terminam em vértices dos quadrados marcados. Isso não determina, por si só, o caminho relativo completo nem autoriza identificar esses vértices com os endpoints do retângulo kht++. As regiões cinzentas são faces/preimagens de faces, não os próprios arcos.

## 6. Limite lógico

A fórmula acima é um teste necessário e, quando algum \(\beta_i\cdot c\ne0\), suficiente para distinguir as classes homológicas produzidas por \(S\) e \(U^4S\). Ela não calcula a rotação efetiva de \(T_{4_1}\) em §7.8 enquanto não forem identificados \(c\), os caminhos \(\alpha_i\) e o transporte de marcação.

Em particular, não podemos concluir que a matriz real seja \(A\) apenas porque a saída de \(T_b\) apresenta slopes compatíveis com essa hipótese: a colagem de invariantes é um emparelhamento de Floer, não a união literal das curvas dos fatores.

## 7. Classificação

- **Demonstrado:** a ação de \(T_c^n\) em homologia relativa acrescenta \(\varepsilon n(\alpha\cdot c)[c]\).
- **Demonstrado condicionalmente ao chart:** a diferença \(A-S\), aplicada a um arco, é a ação de \(T_c^2\) sobre sua imagem por \(S\).
- **Critério obtido:** basta um dos arcos com interseção algébrica não nula com \(c\) para distinguir as duas candidatas em homologia relativa.
- **Não calculado:** os números de interseção dos arcos da Figura 13 com a curva \(c\).
- **Não determinado:** a classe de mapeamento efetiva da rotação de §7.8.
- **Sem alegação de novidade.**

## 8. Referências e continuidade

- Kotelskiy–Watson–Zibrowius, “Thin links and Conway spheres”, §§5.1–5.3, §6.1, Figura 13 e §7.8, *Compositio Mathematica* 160 (2024), DOI 10.1112/S0010437X24007152.
- Etapas 80, 84, 87, 100 e 101 deste diário.
