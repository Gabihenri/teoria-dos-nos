# Etapa 103 — Curva do twist: slope infinito no recobrimento toroidal — 14/12/2026

## 1. Objetivo

Identificar a curva essencial \(c\) cujo twist é representado por
\[
U^2=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\]
na convenção de slopes \(s=p/q\), com vetor coluna \((q,p)\). A identificação é feita no chart modular adotado nas etapas anteriores; não é ainda uma identificação da curva no desenho físico da rotação de §7.8 de KWZ24.

## 2. Ação projetiva

Para uma matriz
\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix}
\]
atuando sobre o vetor \((q,p)^T\), a coordenada \(s=p/q\) transforma-se por
\[
s\longmapsto \frac{c+ds}{a+bs}.
\]
Em particular,
\[
U^2(s)=\frac{2+s}{1}=s+2.
\]
O único ponto fixo dessa transformação na reta projetiva racional é \(s=\infty\). A reta fixa corresponde ao vetor próprio
\[
\begin{pmatrix}0\\1\end{pmatrix},
\]
isto é, à classe primitiva de slope \(\infty\).

Assim, no chart adotado, o parabolismo \(U^2\) é o twist em torno da curva essencial \(c_\infty\) de slope \(\infty\). O sinal do twist depende da orientação escolhida para \(c_\infty\) e da convenção de twist positivo; a identificação do slope fixo não depende dessa escolha.

## 3. Levantamento ao toro

No recobrimento duplo ramificado \(T^2\to S^2_4\), a curva essencial da esfera que separa dois punctures de cada lado tem pré-imagem formada por duas curvas fechadas disjuntas e paralelas no toro. Para a curva \(c_\infty\), cada componente representa, a menos de orientação, a classe primitiva
\[
(0,1)\in H_1(T^2;\mathbb Z)
\]
na base \((q,p)\).

A ação linear
\[
(q,p)\longmapsto(q,p+2q)
\]
fixa essa classe e faz duas unidades de cisalhamento nas classes transversais. O fator 2 aparece porque o twist da esfera levanta ao produto de twists nas duas componentes paralelas da pré-imagem. Portanto, (U^2) representa um twist de Dehn na esfera quatro-puncturada, embora sua ação linear no toro tenha cisalhamento 2.

A descrição é algébrica e independe de escolher qual das duas componentes paralelas da pré-imagem representa a orientação positiva. As componentes projetam na mesma curva \(c_\infty\) da esfera.

## 4. Interseção com uma curva de slope racional

Seja \(d_{p/q}\) uma curva essencial simples de slope \(p/q\), com \(\gcd(p,q)=1\). No toro, sua classe é \((q,p)\). A interseção algébrica com uma componente orientada de \(c_\infty\), cuja classe é \((0,1)\), é
\[
\det\begin{pmatrix}q&0\\p&1\end{pmatrix}=q.
\]
Portanto, o número geométrico de interseção é
\[
i(d_{p/q},c_\infty)=|q|.
\]
Isso é coerente com a ação (s\mapsto s+2), que representa um twist de Dehn na esfera quatro-puncturada. A distância determinantial entre os slopes (p/q) e ((p+2q)/q) é
\[
|p q-(p+2q)q|=2q^2.
\]
Na convenção de slopes para a esfera quatro-puncturada, o número geométrico de interseção é o dobro desse determinante, portanto (4q^2). Isso coincide com a fórmula de interseção para um twist: (i(d,T_c(d))=i(d,c)^2=(2|q|)^2=4q^2). O cálculo de interseção inicial com (c_\infty) é (2|q|) na esfera.

## 5. Consequência para o teste dos arcos

Para os arcos relativos \(\beta_i=S(\alpha_i)\), a etapa 102 fornece
\[
[A(\alpha_i)]-[S(\alpha_i)]
=
2\varepsilon(\beta_i\cdot c_\infty)[c_\infty].
\]
A etapa atual identifica a curva de referência no chart: é \(c_\infty\), cujo levantamento são duas curvas paralelas de classe \((0,1)\).

O que ainda falta é calcular \(\beta_i\cdot c_\infty\) para cada arco pontilhado da parametrização de Khovanov. Não podemos substituir esse cálculo pela interseção de uma curva fechada de slope \(p/q\): os arcos são classes relativas com endpoints em punctures e requerem seus caminhos efetivos.

## 6. Limite geométrico

A identificação de \(c_\infty\) é válida no chart modular e na base que definem \(U\) e \(S\). Para afirmar que essa curva coincide com uma curva visível específica no diagrama de \(T_{4_1}\), ou que a rotação espacial de §7.8 introduz \(T_{c_\infty}^2\), é indispensável recuperar a identificação marcada entre:
- os quatro punctures da esfera;
- os dois arcos parametrizadores;
- a base integral do recobrimento;
- o enquadramento da fronteira antes e depois da rotação.

A publicação não fornece explicitamente todos esses dados na descrição textual de §7.8. Logo, a matriz efetiva permanece não determinada.

## 7. Classificação

- **Demonstrado no chart adotado:** \(U^2\) atua por \(s\mapsto s+2\) e fixa o slope \(\infty\).
- **Identificado:** a curva do twist correspondente é \(c_\infty\), de classe primitiva \((0,1)\) no recobrimento toroidal.
- **Demonstrado:** uma componente levantada de slope \(p/q\) intersecta uma componente levantada de (c_\infty) em \(|q|\) pontos; na esfera quatro-puncturada, a interseção geométrica é (2|q|).
- **Não calculado:** as interseções relativas dos dois arcos parametrizadores com \(c_\infty\).
- **Não determinado:** se a rotação efetiva em §7.8 difere da rotação padrão por \(T_{c_\infty}^2\).
- **Sem alegação de novidade.**

## 8. Referências e continuidade

- Kotelskiy–Watson–Zibrowius, “Thin links and Conway spheres”, §§5.1–5.3, Figura 13 e §7.8, *Compositio Mathematica* 160 (2024), DOI 10.1112/S0010437X24007152.
- Etapas 80, 84, 87, 100, 101 e 102 deste diário.
