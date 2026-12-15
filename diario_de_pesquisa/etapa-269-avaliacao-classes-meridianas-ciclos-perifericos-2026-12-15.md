# Etapa 269 — Avaliação das classes meridianas nos ciclos periféricos — 15/12/2026

## 1. Objetivo

Calcular o que pode ser determinado rigorosamente sobre a restrição das três classes meridianas de (H^1(M;\mathbb Z)) aos ciclos periféricos, usando os edge-paths da Etapa 268 como representantes geométricos candidatos.

A etapa distingue:
- avaliação de uma classe de cohomologia sobre uma classe de homologia, que é intrínseca;
- valores de um representante de 1-cocadeia em cada aresta, que dependem de uma representação celular e de uma aplicação de comparação explícita.

## 2. Dados algébricos anteriores

A Etapa 227 identifica a base da resolução de Fox:
[
u_a=(1,0,0),\quad u_b=(0,1,0),\quad u_c=(0,0,1),
]
com a correspondência
[
(a,b,c)=(m_2,m_1,m_3).
]
Logo, na ordem geométrica dos componentes ((m_1,m_2,m_3)), a base é
[
(u_b,u_a,u_c).
]

Essas classes são os homomorfismos de abelianização que contam o expoente algébrico do meridiano correspondente.

## 3. Avaliação periférica por números de ligação

Seja (K_j) o componente cujo toro periférico é (T_j), e sejam (mu_j) e (lambda_j) o meridiano e a longitude preferida orientados. Para a classe meridiana (u_i), vale:
[
langle u_i,[\mu_j]\rangle=\delta_{ij}.
]
Além disso,
[
langle u_i,[\lambda_j]\rangle=
\begin{cases}
0,&i=j,\\
\operatorname{lk}(K_i,K_j),&i\ne j.
\end{cases}
]
O enlace Borromeano tem números de ligação par a par nulos. Como a longitude é preferida, a avaliação também é zero quando (i=j). Portanto:
[
oxed{\langle u_i,[\lambda_j]\rangle=0\quad\text{para todos }i,j.}
]

Assim, em cada toro (T_j), na base periférica ordenada (([\mu_j],[\lambda_j])), as restrições das três classes meridianas têm a matriz:
[
R_j=
\begin{pmatrix}
\delta_{1j}&0\\
\delta_{2j}&0\\
\delta_{3j}&0
\end{pmatrix},
]
com as linhas ordenadas por ((u_1,u_2,u_3)). Explicitamente:
[
R_1=\begin{pmatrix}1&0\\0&0\\0&0\end{pmatrix},\quad
R_2=\begin{pmatrix}0&0\\1&0\\0&0\end{pmatrix},\quad
R_3=\begin{pmatrix}0&0\\0&0\\1&0\end{pmatrix}.
]

O sinal da primeira coluna muda se a orientação do meridiano escolhido for invertida. A segunda coluna permanece nula.

## 4. Aplicação à cúspide strand reconstruída

Na Etapa 268, os caminhos do toro identificado como cúspide strand foram registrados como:
[
\mu_s:V_0\to V_4\to V_0,
\qquad
\lambda_s:V_0\to V_1\to V_5\to V_3\to V_0.
]
Se esses caminhos estão orientados como meridiano e longitude preferida do componente (K_s), então:
[
\left(
\langle u_1,[\mu_s]\rangle,
\langle u_2,[\mu_s]\rangle,
\langle u_3,[\mu_s]\rangle
\right)^T=e_s,
]
e
[
\left(
\langle u_1,[\lambda_s]\rangle,
\langle u_2,[\lambda_s]\rangle,
\langle u_3,[\lambda_s]\rangle
\right)^T=0,
]
onde (e_s) é o vetor coordenado do componente (K_s) na ordem ((K_1,K_2,K_3)).

**Limite de identificação:** os dados consultados ainda não certificam qual índice (s\in\{1,2,3\}) da convenção diagramática ((m_1,m_2,m_3)) corresponde à classe de cúspide (C_s). Por isso, não substituímos (e_s) por (e_1,e_2) ou (e_3) nesta etapa. A permutação da base de Fox ((u_b,u_a,u_c)) continua explicitamente registrada.

## 5. O que foi e não foi calculado

**Calculado teoricamente:**
- matriz da restrição em cohomologia para cada toro, determinada pelos meridianos e pelos números de ligação;
- avaliação zero de todas as classes meridianas nas longitudes preferidas;
- vetor unitário da avaliação no meridiano do componente correspondente.

**Não calculado nesta etapa:**
- valores de um representante de cochain em cada uma das 36 órbitas de arestas;
- matriz integral de inclusão (C_1(T_s)\to C_1(\overline M)) no complexo semissimplicial;
- cociclos AW explícitos obtidos por transporte dos vetores de Fox;
- produto cup em nível de cochains e cochains primitivas para Massey.

A razão é estrutural: a resolução de Fox fornece o complexo aditivo, enquanto os valores em arestas do modelo semissimplicial exigem uma aplicação de comparação de cadeias/cochains. Não se pode distribuir o valor total (1) do meridiano arbitrariamente pelas duas arestas de (mu_s), nem assumir valores zero ou um em arestas individuais sem essa aplicação.

## 6. Auditoria das etapas anteriores

A Etapa 268 fornece edge-paths fechados e uma base periférica candidata. Esta etapa dá a avaliação cohomológica que esses caminhos devem satisfazer se forem de fato o meridiano e a longitude preferida do componente identificado.

A Etapa 235 já advertia que a ordem computacional das três cúspides ainda não fora identificada com os três rótulos geométricos dos componentes. Essa pendência permanece e impede escolher qual das três linhas da matriz (R_j) corresponde à cúspide strand.

Não há contradição entre a avaliação cohomológica agora obtida e a pendência de valores em arestas: a primeira depende apenas das classes de homologia; a segunda exige representantes cochain e um mapa de comparação explícito.

## 7. Próximo passo

1. Recuperar, da Tabela 2.2 e das convenções geométricas do artigo, a identificação de (C_s) com (K_j) e com o meridiano (m_j).
2. Fixar IDs orientados para as 36 órbitas de arestas do toro e registrar as cadeias de (mu_s) e (lambda_s).
3. Construir a inclusão da fronteira e uma aplicação de comparação entre o modelo semissimplicial e a espinha de Wirtinger/Fox.
4. Resolver as cochains integrais no modelo semissimplicial com as avaliações periféricas prescritas.

Só após o passo 3 será legítimo afirmar valores específicos de cochains em arestas ou usar Alexander–Whitney para calcular produtos.

## 8. Classificação

**Resultado teórico confirmado:** matriz de avaliação das classes meridianas nos ciclos periféricos, expressa sem ambiguidade para cada componente.

**Pendência combinatória:** identificar o índice geométrico da cúspide strand e construir a aplicação de comparação celular.

**Não realizado:** nenhum novo cálculo computacional ou produto de Massey.

Nenhuma alegação de novidade é feita.

## 9. Referências internas

- Etapa 227 — cociclos meridianos na resolução de Fox e correspondência ((a,b,c)=(m_2,m_1,m_3)).
- Etapa 235 — longitudes preferidas e pendência da correspondência entre cúspides computacionais e componentes geométricos.
- Etapa 259 — vértices e triangulação do toro da cúspide strand.
- Etapa 261 — adjacências e pareamentos de lados dos 24 triângulos.
- Etapa 268 — marcação das faces e edge-paths periféricos candidatos.
