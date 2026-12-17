# Módulo de Alexander como rota para a invariância topológica

## 1. Motivação

A prova por equivalência-S é uma rota clássica para mostrar que
[
det(V-tV^T)
]
não depende da superfície de Seifert. Há, porém, uma rota conceitualmente independente e muito útil: interpretar (V-tV^T) como matriz de apresentação do módulo de Alexander.

Essa interpretação desloca a questão da escolha da superfície para um objeto definido diretamente pelo complemento do nó.

## 2. Objeto topológico intrínseco

Seja (Ksubset S^3) um nó orientado e (X=S^3\setminus\operatorname{int}N(K)) seu exterior. A abelianização
[
\pi_1(X)\longrightarrow H_1(X;\mathbb Z)\cong\mathbb Z
]
envia um meridiano a (1). Seu núcleo define o recobrimento cíclico infinito
[
\widetilde X\longrightarrow X.
]

O grupo
[
A_K=H_1(\widetilde X;\mathbb Z)
]
é o módulo de Alexander. A ação de transformação de deck torna-o módulo sobre
[
\Lambda=\mathbb Z[t,t^{-1}].
]

Esse módulo depende apenas do complemento do nó (e da escolha de gerador meridiano, que pode substituir (t) por (t^{-1})); portanto, é um objeto topológico intrínseco.

## 3. Papel da superfície de Seifert

Corte o exterior (X) ao longo de uma superfície de Seifert (F). A construção do recobrimento cíclico pode ser vista colando infinitas cópias do espaço cortado, identificando as duas cópias de (F) com deslocamento de uma unidade de deck.

A sequência de Mayer–Vietoris dessa colagem envolve as duas aplicações de inclusão de (F) no espaço cortado. Em homologia de primeira ordem, suas matrizes são descritas pelos números de enlace positivos e negativos dos ciclos de uma base de (H_1(F)). A diferença ponderada pelo deslocamento (t) produz, conforme a convenção de normal, uma matriz equivalente a
[
V-tV^T.
]

Assim, a matriz (V-tV^T) apresenta (A_K), salvo transposição, substituição (t\leftrightarrow t^{-1}) ou multiplicação por unidades, conforme as convenções adotadas.

**Ponto a formalizar:** escrever a sequência de Mayer–Vietoris completa, identificar os mapas de inclusão e fixar rigorosamente a convenção de sinal/normal para obter exatamente (V-tV^T), em vez de uma matriz associada equivalente.

## 4. Por que isso implica invariância

O módulo (A_K) é definido sem escolher (F). Se uma matriz quadrada (M(t)) apresenta um módulo de torção finitamente apresentado sobre (Lambda), seu determinante gera o ideal de ordem (primeiro ideal de Fitting, no caso quadrado de apresentação de posto genérico completo), a menos de unidade.

Mudanças de apresentação não alteram esse ideal. Logo, duas superfícies de Seifert produzem determinantes associados por uma unidade de (Lambda):
[
det(V_1-tV_1^T)\doteq
det(V_2-tV_2^T).
]

A unidade de (Lambda) é (pm t^n). Isso recupera a invariância do polinômio de Alexander sem precisar tomar a equivalência-S como ponto de partida, desde que a apresentação do módulo tenha sido demonstrada.

## 5. Relação com equivalência-S

As duas rotas são compatíveis:
- a equivalência-S descreve geometricamente como matrizes de Seifert mudam ao variar a superfície;
- o módulo de Alexander explica por que o determinante representa um objeto intrínseco do complemento.

A rota do módulo não torna a equivalência-S falsa ou desnecessária; ela oferece uma verificação independente da invariância do polinômio.

## 6. Plano de demonstração a completar

1. Definir precisamente o espaço cortado (Y=X\setminus\operatorname{int}(F\times[-\epsilon,\epsilon])).
2. Construir (widetilde X) como união bi-infinita de cópias de (Y).
3. Escrever a sequência de Mayer–Vietoris como aplicação (Lambda)-linear entre cópias de (H_1(F)) e (H_1(Y)), incluindo os termos de (H_0).
4. Usar dualidade de Alexander e a identificação dos mapas de enlace para reduzir a apresentação a (V-tV^T).
5. Fixar a convenção de (t) e verificar a eventual substituição (t^{-1}).
6. Concluir pela invariância do ideal de Fitting/ordem do módulo.

## 7. Estatuto lógico

**Objeto intrínseco:** (A_K=H_1(\widetilde X;\mathbb Z)), definido pelo recobrimento cíclico infinito do exterior.

**Teorema clássico a demonstrar em detalhe:** apresentação de (A_K) por (V-tV^T).

**Consequência algébrica:** uma vez estabelecida essa apresentação, a ordem do módulo e, portanto, o determinante ficam determinados a menos de unidade.

**Pendente:** sequência de Mayer–Vietoris completa e prova detalhada da apresentação. Este documento é um roteiro matemático fundamentado, não uma demonstração concluída nem uma alegação de novidade.
