# Etapa 178 — Definição algébrica dos invariantes de Milnor e expansão de Magnus — 14/12/2026

## 1. Objetivo

Construir a definição algébrica dos invariantes de Milnor a partir do grupo fundamental do complemento de um enlace, de meridianos e longitudes, da série central inferior e da expansão de Magnus. Fazer o cálculo de grau dois que recupera o invariante triplo dos anéis borromeanos.

## 2. Grupo do enlace

Seja \(L=K_1\cup\cdots\cup K_m\subset S^3\) um enlace orientado e ordenado. Seu grupo é
\[
G(L)=\pi_1(S^3\setminus L).
\]
Escolhemos um ponto-base no complemento e caminhos auxiliares para definir os laços.

Um **meridiano** \(m_i\) da componente \(K_i\) é um laço que percorre uma pequena circunferência em torno de \(K_i\), uma vez, com orientação positiva compatível com a orientação de \(K_i\) e de \(S^3\). A escolha do caminho do ponto-base até a vizinhança tubular afeta o elemento por conjugação.

Uma **longitude preferida** \(l_i\) acompanha paralelamente \(K_i\) na fronteira de uma vizinhança tubular e tem número de enlace zero com \(K_i\). Para definir um elemento do grupo baseado, também escolhemos um caminho de baseamento. Assim como os meridianos, longitudes podem mudar por conjugação quando o caminho de baseamento muda.

A apresentação de Wirtinger fornece geradores meridianos associados aos arcos de um diagrama e relações nos cruzamentos. Para os invariantes de Milnor, trabalha-se com quocientes nilpotentes nos quais, pelo teorema de Milnor, basta usar um meridiano preferido para cada componente.

## 3. Série central inferior

Para um grupo \(G\), definimos a série central inferior por
\[
G_1=G,\qquad G_{q+1}=[G,G_q],
\]
onde \([G,G_q]\) é o subgrupo gerado pelos comutadores \([x,y]=xyx^{-1}y^{-1}\), com \(x\in G\) e \(y\in G_q\).

Os quocientes \(G/G_q\) descartam comutadores de ordem suficientemente alta. O teorema de Milnor relaciona esses quocientes do grupo do enlace aos quocientes correspondentes do grupo livre gerado por um meridiano por componente. Portanto, módulo \(G_q\), cada longitude pode ser representada por uma palavra nos meridianos preferidos.

A palavra depende das escolhas de meridianos e caminhos de baseamento. Essa dependência é uma das razões pelas quais os coeficientes brutos não são, em geral, invariantes inteiros sem ambiguidade.

## 4. Expansão de Magnus

Seja \(F=F(m_1,\ldots,m_m)\) o grupo livre nos meridianos formais. Considere o anel de séries formais em variáveis não comutativas:
\[
\mathbb Z\langle\!\langle X_1,\ldots,X_m\rangle\!\rangle.
\]
A expansão de Magnus é o homomorfismo multiplicativo definido nos geradores por
\[
E(m_i)=1+X_i,
\qquad
E(m_i^{-1})=1-X_i+X_i^2-X_i^3+\cdots.
\]
A segunda expressão é a inversa formal de \(1+X_i\). A multiplicação é não comutativa: em geral \(X_iX_j\ne X_jX_i\).

Para uma palavra \(w\in F\), escrevemos
\[
E(w)=1+\sum_I \mu(I;w)X_I,
\]
onde \(I=(i_1,\ldots,i_r)\) percorre sequências de índices e \(X_I=X_{i_1}\cdots X_{i_r}\). O coeficiente de cada monômio é um inteiro.

## 5. Coeficientes e invariantes de Milnor

Seja \(l_j\) uma longitude preferida, representada por uma palavra nos meridianos em um quociente nilpotente suficientemente profundo. Para uma sequência \(I=(i_1,\ldots,i_r,j)\), o coeficiente de \(X_{i_1}\cdots X_{i_r}\) na expansão de Magnus dessa longitude fornece o coeficiente bruto \(\mu(I)\).

A escolha do quociente deve ser suficientemente profunda para que o coeficiente de grau \(r\) esteja estabilizado. A definição de Milnor mostra que isso ocorre quando se trabalha em nível adequado da série central inferior.

Em geral, \(\mu(I)\) depende das escolhas de meridianos e basamentos. O invariante bem definido é
\[
\bar\mu(I)=\mu(I)\pmod{\Delta(I)},
\]
onde \(\Delta(I)\) é o máximo divisor comum dos coeficientes associados às subsequências próprias relevantes de \(I\), incluindo suas permutações cíclicas, conforme a convenção de índices adotada. Se todos esses coeficientes são zero, toma-se \(\Delta(I)=0\), e a classe é interpretada como um inteiro, sem redução modular.

No caso de três índices distintos \(i,j,k\), a fórmula é o coeficiente de \(X_iX_j\) na expansão da longitude de \(K_k\), reduzido módulo o máximo divisor comum dos três números de enlace par a par. Quando os três números de enlace são zero, a indeterminação desaparece.

## 6. Cálculo algébrico para os borromeanos

Adotamos o comutador
\[
[x,y]=xyx^{-1}y^{-1}.
\]
Para uma escolha compatível de meridianos, orientação e basamento dos anéis borromeanos, a longitude da terceira componente, no quociente relevante até grau dois, é representada por
\[
l_3\equiv[m_1,m_2]\pmod{F_3}.
\]
Essa igualdade é uma escolha de convenção para o exemplo; outras escolhas podem inverter o sinal ou conjugar a palavra, sem alterar o fato de que o invariante tem módulo um.

Calculamos:
\[
\begin{aligned}
E([m_1,m_2])
&=(1+X_1)(1+X_2)
 (1-X_1+X_1^2-\cdots)
 (1-X_2+X_2^2-\cdots)\\
&=1+X_1X_2-X_2X_1+\text{termos de grau }\geq3.
\end{aligned}
\]
Logo o coeficiente de \(X_1X_2\) é \(+1\), e o de \(X_2X_1\) é \(-1\). Com a convenção adotada:
\[
\mu(123)=1,\qquad \bar\mu(123)=1.
\]
Se a orientação ou a convenção de comutador for invertida, o sinal pode mudar; o valor absoluto permanece um. Para o unlink, as longitudes podem ser representadas pela palavra identidade, cuja expansão é \(1\), e o coeficiente é zero.

Este cálculo algébrico confirma a distinção já registrada na Etapa 177. Não substitui uma derivação completa da palavra da longitude a partir de um diagrama de Wirtinger; essa derivação fica para uma etapa de cálculo diagramático.

## 7. O que foi estabelecido e ressalvas

- **Grupo do enlace:** definido como grupo fundamental do complemento.
- **Meridiano e longitude:** definidos com orientação, caminho de baseamento e condição de longitude preferida.
- **Série central inferior:** definida e relacionada aos quocientes nilpotentes usados por Milnor.
- **Expansão de Magnus:** definida em variáveis não comutativas.
- **Invariante:** coeficiente de uma longitude, com redução pelo máximo divisor comum que controla a indeterminação.
- **Cálculo de exemplo:** a expansão do comutador produz \(X_1X_2-X_2X_1\) no grau dois, recuperando \(\bar\mu(123)=\pm1\) para os borromeanos.
- **Limite desta etapa:** não foi reconstruída a apresentação de Wirtinger completa dos borromeanos nem provada aqui a independência geral das escolhas; essas são partes do teorema de Milnor, citadas abaixo.
- **Originalidade/prioridade:** nenhuma reivindicação. A construção é clássica.
- **Bibliografia:** preliminar e não exaustiva.

## 8. Referências

- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. Introdução, pp. 557–558, para grupo do enlace, meridianos, longitudes, série central inferior, expansão de Magnus e indeterminação; exemplo dos borromeanos, p. 560. https://doi.org/10.2140/agt.2003.3.557
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.
- “On Milnor invariants”, *Pacific Journal of Mathematics* 238 (2008), seção 3.1, definição curta por grupo, longitudes e expansão de Magnus. https://msp.org/pjm/2008/238-1/pjm-v238-n1-p07-s.pdf
- “An Analogue of Milnor’s Invariants for Knots in 3-Manifolds”, *Algebraic & Geometric Topology* 24 (2024), §2, para a série central inferior, expansão e definição modular. https://msp.org/agt/2024/24-6/agt-v24-n6-p02-s.pdf

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 179 — Cálculo diagramático de \(\bar\mu(123)\) dos anéis borromeanos: obter as palavras das longitudes a partir de um diagrama de Wirtinger, fixar basamentos e conferir o coeficiente de grau dois sem assumir antecipadamente a palavra do comutador.
