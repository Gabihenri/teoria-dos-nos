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

Os ciclos e os determinantes exatos estão no certificado JSON. Cada base contém dois ciclos descritos por listas ([\text{índice da aresta},\text{coeficiente}]), usando a orientação canônica de aresta do verificador.

## Execução e CI

A execução [49525642673](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49525642673) terminou com sucesso. O job `verify-stage423` confirmou, para as duas cúspides, posto de ciclos 5, posto das relações 3, menor unimodular de determinante 1 e a base (H_1=\\mathbb Z^2). O log também registrou as listas de ciclos e as matrizes de relações reproduzidas no certificado.

## Limites

Essas são bases de (H_1(T_i;\mathbb Z)), não ainda bases periféricas ordenadas ((\mu_i,\lambda_i)). Para decidir qual combinação é o meridiano e qual é a longitude, precisamos de dados de inclusão do toro no complemento e de normalização de linking zero. Também ainda não foi certificado o caminho de base que associa cada cúspide aos geradores de Wirtinger nomeados.

## Arquivos

- Verificador: `scripts/borromean_stage423_integral_h1_bases.py`.
- Certificado: `certificados/borromean_stage423_integral_h1_bases.json` (matrizes, órbitas de arestas, menor unimodular, ciclos e resultado CI).
- Workflow: `.github/workflows/borromean-stage423.yml`.

**Classificação:** construção algébrica integral de bases primitivas de homologia para os dois toros de círculos de cruzamento, com menor unimodular e certificado reprodutível. CI aprovada na execução 49525642673. Identificação meridiano-longitude permanece em aberto.
