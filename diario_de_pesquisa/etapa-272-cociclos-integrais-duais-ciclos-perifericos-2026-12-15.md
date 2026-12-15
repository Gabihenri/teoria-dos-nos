# Etapa 272 — Cociclos integrais duais aos ciclos periféricos — 15/12/2026

## 1. Objetivo

Construir cociclos integrais explícitos na triangulação de 24 faces da cúspide *knot strand*, usando a numeração de arestas da Etapa 271. O resultado desejado é um par de classes que detecte, de modo dual, os ciclos periféricos \(\mu_s\) e \(\lambda_s\).

Não se atribui ainda a cúspide a um índice \(m_i\) do diagrama de Meilhan. O cálculo é intrínseco ao toro triangulado.

## 2. Convenções de orientação das faces

Para cada triângulo \(T_{t,v}\), usamos a ordem dos seus três vértices globais já registrada na Etapa 259. A orientação inicial é a ordem dessa lista; o sinal final \(\epsilon_{t,v}\in\{+1,-1\}\) é propagado pelo grafo dual para que duas faces adjacentes induzam orientações opostas na aresta comum.

Na ordem lexicográfica
\[
(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),\ldots,(7,1),(7,2),(7,3),
\]
os sinais obtidos são:
\[
(+,-,+,\ +,-,+,\ +,-,+,\ +,-,+,\ 
 +,-,+,\ +,-,+,\ +,-,+,\ +,-,+).
\]
A consistência foi verificada em todos os 36 pareamentos de arestas: a orientação induzida por uma face é oposta à induzida pela face vizinha.

As arestas mantêm a orientação canônica da Etapa 271, do menor para o maior índice de vértice global.

## 3. Definição dos cociclos

Uma 1-cochain integral é uma função nos 36 geradores orientados:
\[
u:C_1(T^2;\mathbb Z)\longrightarrow\mathbb Z.
\]
Ela é cociclo se, para cada face orientada \(F\),
\[
(\delta u)(F)=u(\partial F)=0.
\]

Com a ordem \((e_{01},e_{02},\ldots,e_{36})\), definimos \(u_\mu\) por:
\[
u_\mu(e_i)=
\begin{cases}
-1,&i\in\{1,2,4,5,8,9,11,13,27,29\},\\
0,&\text{caso contrário},
\end{cases}
\]
e \(u_\lambda\) por:
\[
u_\lambda(e_i)=
\begin{cases}
1,&i\in\{2,3,26\},\\
-1,&i\in\{10,22\},\\
0,&\text{caso contrário}.
\end{cases}
\]

Essas listas especificam valores em arestas orientadas; em uma aresta percorrida no sentido contrário, o valor muda de sinal.

## 4. Verificação local do cociclo

Para cada uma das 24 faces, somamos os três valores de cochain nas arestas de sua fronteira orientada. O resultado é zero para ambos os cociclos:
\[
\boxed{\delta u_\mu=0,\qquad \delta u_\lambda=0.}
\]
A verificação é exata, com coeficientes inteiros, e não uma aproximação numérica. O script percorre as 24 faces e testa individualmente as 48 igualdades.

## 5. Avaliação nos ciclos periféricos

Da Etapa 271:
\[
\mu_s=e_{20}-e_{05},\qquad
\lambda_s=e_{03}+e_{14}-e_{12}-e_{06}.
\]

A avaliação de cochains em cadeias dá:
\[
\begin{array}{c|cc}
&[\mu_s]&[\lambda_s]\\\hline
u_\mu&1&0\\
u_\lambda&0&1
\end{array}
\]
ou seja,
\[
\boxed{
\begin{aligned}
\langle u_\mu,[\mu_s]\rangle&=1,&
\langle u_\mu,[\lambda_s]\rangle&=0,\\
\langle u_\lambda,[\mu_s]\rangle&=0,&
\langle u_\lambda,[\lambda_s]\rangle&=1.
\end{aligned}}
\]

A matriz de períodos é a identidade. Como \([\mu_s],[\lambda_s]\) formam a base integral de \(H_1(T^2;\mathbb Z)\) estabelecida na Etapa 268, as classes \([u_\mu],[u_\lambda]\) são a base integral dual de \(H^1(T^2;\mathbb Z)\).

Em particular, não são apenas cociclos fechados: suas classes são independentes e primitivas, e detectam exatamente as duas coordenadas periféricas.

## 6. Auditoria de posto

A matriz de fronteira \(\partial_1:C_1\to C_0\) tem posto 11; a matriz \(\partial_2:C_2\to C_1\) tem posto 23. Verificamos:
\[
\partial_1\partial_2=0,
\qquad
\dim H_1=36-23-11=2.
\]
O resultado concorda com a topologia do toro. O argumento integral para a base dual não depende apenas dessa conta de posto: usa a base integral periférica já estabelecida e a matriz de períodos identidade.

## 7. Consequência para a comparação com Fox

A triangulação da cúspide strand agora possui representantes explícitos para:
- a classe cohomológica que mede a coordenada meridiana periférica;
- a classe cohomológica que mede a coordenada longitudinal periférica.

Isto fornece uma normalização independente de qualquer identificação com \(m_1,m_2,m_3\). Quando a comparação marcada com o complexo de Fox for construída, a restrição dos cociclos meridianos e longitudinais deverá ser confrontada com essa base dual, admitindo a permutação de componentes ainda não determinada.

Não afirmamos que \(u_\mu\) já seja a restrição de um dos cociclos meridianos globais de Fox: isso exigiria construir o mapa de comparação entre os complexos, que permanece pendente.

## 8. Reprodutibilidade

O script scripts/borromean_strand_cusp_edge_orbits.py foi ampliado para:
1. propagar as orientações coerentes das 24 faces;
2. verificar as equações de cociclo face a face;
3. avaliar os dois cociclos nos ciclos \(\mu_s,\lambda_s\);
4. confirmar a matriz de períodos identidade.

As igualdades verificadas são inteiras e determinísticas. O script usa as listas explícitas de valores acima.

## 9. Limites e próximo passo

**Resolvido nesta etapa:** a construção de uma base integral dual de \(H^1\) do toro da cúspide, expressa em valores nas 36 arestas e verificada nas 24 faces.

**Ainda em aberto:**
1. mapa de comparação entre as cochains do toro e o complexo semissimplicial do núcleo compacto;
2. identificação de qual meridiano global de Fox restringe à classe \([u_\mu]\);
3. compatibilidade de orientação e longitude preferida no mapa de comparação;
4. diagonal celular e produtos cup/Massey calculados no modelo semissimplicial.

Próximo passo: construir a inclusão do toro como subcomplexo do modelo semissimplicial e resolver a extensão dos cociclos periféricos a cociclos do núcleo, comparando suas classes com a base meridiana de Fox.

## 10. Referências internas

- Etapa 259 — vértices e incidências dos 24 triângulos.
- Etapa 261 — pareamentos dos 72 lados.
- Etapa 268 — ciclos periféricos e base integral de \(H_1(T^2;\mathbb Z)\).
- Etapa 271 — numeração e orientação das 36 órbitas de arestas.

**Classificação:** cálculo exato de cohomologia celular da cúspide triangulada. A identificação com as classes globais de Fox não foi afirmada.
