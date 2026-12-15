# Etapa 423 — bases integrais primitivas para os toros das cúspides 1 e 3 — 15/12/2026

## Objetivo

A Etapa 422 classificou os três links de cúspide como toros. Nesta etapa construímos, para os dois toros das cúspides de círculos de cruzamento (IDs 1 e 3 da reconstrução), bases explícitas de primeira homologia com coeficientes inteiros. Não chamamos esses ciclos de meridianos ou longitudes: isso exigiria uma marcação periférica geométrica.

## Método exato

Para cada link:
1. reconstruímos vértices, arestas e triângulos a partir dos pareamentos de faces;
2. escolhemos uma árvore geradora determinística do 1-esqueleto;
3. cada aresta fora da árvore determina um ciclo fundamental integral;
4. expressamos as fronteiras dos triângulos na base desses ciclos, obtendo a matriz inteira das relações;
5. verificamos que o posto racional da matriz é três;
6. encontramos um menor maximal de determinante (+1) ou (-1);
7. verificamos que todas as relações restantes são combinações inteiras das três relações selecionadas.

O menor unimodular prova que o quociente da rede de ciclos pelas fronteiras é livre, sem torção, e isomorfo a (mathbb Z^2). Os dois ciclos fundamentais correspondentes às linhas não pivotais formam uma base integral primitiva.

## Resultado

Nas duas cúspides, a árvore geradora usa a aresta 0; as arestas de corda são 1, 2, 3, 4 e 5. A matriz inteira de relações, com linhas para as cordas 1 a 5 e colunas para as quatro faces, é

\[
R=\begin{pmatrix}
-1&1&0&0\\
1&0&0&-1\\
0&1&-1&0\\
0&0&1&-1\\
0&0&-1&1
\end{pmatrix}.
\]

O menor formado pelas linhas 1, 2, 3 e pelas três primeiras colunas tem determinante +1. Para a cúspide 1, as três faces pivotais são 0:0, 1:0 e 2:0; para a cúspide 3, 4:0, 5:0 e 6:0. As duas cordas livres são 4 e 5.

Seja `C_e` o ciclo fundamental integral associado à corda `e`, orientado pela convenção canônica do verificador. As bases explícitas são:
- `h_1 = C_4`, com coeficientes de aresta `[(0,+1),(4,+1)]`;
- `h_2 = C_5`, com coeficientes de aresta `[(0,+1),(5,+1)]`.

A tabela completa das órbitas de arestas, lados representantes e pareados e incidências de extremidade está no certificado JSON. O mesmo padrão de matriz e ciclos ocorre nas cúspides 1 e 3, mas com tetraedros diferentes.

O menor unimodular garante que as relações selecionadas eliminam integralmente três geradores e que as demais relações são combinações inteiras dessas três. Logo não há torção:
\[
H_1(T_1;\mathbb Z)\cong H_1(T_3;\mathbb Z)\cong\mathbb Z^2,
\]
com as bases acima.

## Execução e CI

A execução [49525642673](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49525642673) terminou com sucesso. O job `verify-stage423` confirmou, para as duas cúspides, posto de ciclos 5, posto das relações 3, menor unimodular de determinante 1 e a base (H_1=\\mathbb Z^2). O log também registrou as listas de ciclos e as matrizes de relações reproduzidas no certificado.

## Limites

Essas são bases de (H_1(T_i;\mathbb Z)), não ainda bases periféricas ordenadas ((\mu_i,\lambda_i)). Para decidir qual combinação é o meridiano e qual é a longitude, precisamos de dados de inclusão do toro no complemento e de normalização de linking zero. Também ainda não foi certificado o caminho de base que associa cada cúspide aos geradores de Wirtinger nomeados.

## Arquivos

- Verificador: `scripts/borromean_stage423_integral_h1_bases.py`.
- Certificado: `certificados/borromean_stage423_integral_h1_bases.json` (matrizes, órbitas de arestas, menor unimodular, ciclos e resultado CI).
- Workflow: `.github/workflows/borromean-stage423.yml`.

**Classificação:** construção algébrica integral de bases primitivas de homologia para os dois toros de círculos de cruzamento, com menor unimodular e certificado reprodutível. CI aprovada na execução 49525642673. Identificação meridiano-longitude permanece em aberto.
