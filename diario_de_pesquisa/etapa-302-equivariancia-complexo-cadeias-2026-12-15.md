# Etapa 302 — Equivariância do complexo de cadeias completo — 15/12/2026

## Objetivo
Estender a verificação da ação de D8 dos ciclos periféricos escolhidos para todo o complexo simplicial orientado da superfície da cúspide strand:
\[
C_2\xrightarrow{\partial_2}C_1\xrightarrow{\partial_1}C_0.
\]

## Construção
A superfície tem 12 vértices, 36 arestas e 24 triângulos. Em C0 usa-se a base dos vértices globais. Em C1, cada aresta é orientada do menor para o maior vértice global. Em C2, cada triângulo usa a orientação coerente dada por face_sign multiplicada pela ordem local V[tv].

A matriz de fronteira \(\partial_1\) envia uma aresta orientada \([a,b]\) em \(b-a\). A matriz \(\partial_2\) é construída com a fronteira alternada do triplo ordenado, convertendo cada lado para a orientação canônica de C1.

## Correção conceitual/implementacional
A primeira execução falhou na verificação de \(\partial_2\)-equivariância. A causa foi precisa: a triangulação tem arestas paralelas que podem compartilhar o mesmo par de vértices globais. Logo, procurar uma aresta apenas por seus endpoints pode selecionar outra aresta distinta.

A correção foi identificar cada lado pela ocorrência efetiva \((\text{triângulo},\text{canto local oposto})\), usando a órbita de lado correspondente. Isso preserva arestas paralelas como células distintas. A execução posterior passou.

## Resultados certificados
1. \(\partial_1\partial_2=0\) em cada um dos 24 triângulos.
2. Os oito automorfismos induzem permutações em C0, permutações com sinal em C1 e permutações com sinal em C2.
3. Para todos os oito automorfismos, a igualdade
\[
\partial_1 F_1=F_0\partial_1
\]
foi verificada em todas as 36 arestas da base de C1.
4. Para todos os oito automorfismos, a igualdade
\[
\partial_2 F_2=F_1\partial_2
\]
foi verificada em todos os 24 triângulos da base de C2.

Assim, os mapas induzidos definem automorfismos do complexo de cadeias orientado inteiro, e não apenas ações sobre os ciclos periféricos selecionados.

## Escopo e limites
O resultado é combinatório e simplicial para a superfície periférica triangulada. Não identifica os ciclos com meridianos nomeados de Meilhan, não estabelece realização por isometrias hiperbólicas e não demonstra isotopia ambiente marcada entre a triangulação e o diagrama.

## CI
Workflow [49473835958](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49473835958): success. O log confirma:
- \(\partial_1\partial_2=0\);
- oito automorfismos verificados;
- \(\partial_1F_1=F_0\partial_1\) nas 36 arestas;
- \(\partial_2F_2=F_1\partial_2\) nos 24 triângulos;
- Etapa 302: PASS.

## Arquivos
- Verificador: `scripts/borromean_semisimplicial_full_chain_complex.py`
- Certificado: `certificados/borromean_semisimplicial_full_chain_complex_stage302.json`

## Próxima etapa
Etapa 303: extrair da ação integral em C0, C1 e C2 as matrizes explícitas e verificar as relações de grupo como identidades de matrizes assinadas em cada grau. Em seguida, calcular os núcleos e imagens das fronteiras com aritmética inteira para recuperar diretamente os grupos de homologia da superfície e a ação induzida de D8.
