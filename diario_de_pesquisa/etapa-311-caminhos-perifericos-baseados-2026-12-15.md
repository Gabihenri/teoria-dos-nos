# Etapa 311 — Reconstrução dos caminhos periféricos baseados — 15/12/2026

## Objetivo
Avançar da análise do link local para os caminhos na fronteira toroidal da cúspide strand. A triangulação cuspídea tem 24 triângulos e 36 arestas globais, cada aresta proveniente de exatamente duas ocorrências de lados triangulares colados.

## Reconstrução explícita
Usando as incidências e orientações já definidas em `borromean_strand_cusp_edge_orbits.py`, reconstruímos dois caminhos fechados com base no vértice global 0.

Meridiano combinatório:
\[
\mu_s: 0\longrightarrow4\longrightarrow0,
\qquad (e20,e05).
\]
A cadeia orientada é:
\[
[e20]-[e05],
\]
isto é, coeficientes (e05=-1,e20=+1), como no certificado anterior.

Longitude combinatória:
\[
\lambda_s:0\longrightarrow1\longrightarrow5\longrightarrow3\longrightarrow0,
\qquad(e03,e14,e12,e06).
\]
A cadeia orientada é:
\[
[e03]+[e14]-[e12]-[e06].
\]

Ambos os caminhos fecham no vértice 0 e reproduzem exatamente as cadeias integrais anteriormente verificadas. Os germes de saída/entrada na estrela do ponto-base são:
- (mu_s): (e20,e05);
- (lambda_s): (e03,e06).

Isso também mostra que a estrela de 0 distingue os germes dos dois ciclos periféricos, enquanto (e02,e21) não pertencem a esses caminhos.

## O que foi obtido
Temos agora representantes de laços baseados explícitos em uma triangulação da fronteira do toro cuspídeo, não apenas classes em (H_1). As 36 arestas globais têm duas ocorrências de lados triangulares, e a construção utiliza as colagens de faces que produzem o toro.

## O que ainda falta
Esses laços vivem no toro da fronteira da cúspide. A triangulação não especifica um caminho no complemento que ligue o vértice 0 ao ponto-base externo do diagrama de Meilhan. Para comparar palavras em (pi_1) com (m_1,m_2,m_3), ainda precisamos:
1. escolher/recuperar uma vizinhança tubular concreta e sua inclusão no complemento;
2. fornecer um caminho de transporte (whisker) do ponto-base externo até o ponto 0;
3. especificar a identificação geométrica entre a triangulação cuspídea e a periferia da componente nomeada no diagrama;
4. transportar a orientação positiva e verificar a convenção de conjugação.

Portanto, não identificamos (mu_s) com nenhum (m_i), nem (lambda_s) com longitude nomeada. Tampouco inferimos um caminho até o ponto-base do diagrama.

## CI e reprodutibilidade
Script: `scripts/borromean_semisimplicial_based_peripheral_paths.py`.

CI [49477433130](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49477433130) success. O log foi inspecionado e confirma:
- 36 arestas cuspídeas, cada uma com duas ocorrências de lado;
- (mu_s) baseado: vértices [0,4,0], arestas [e20,e05];
- (lambda_s) baseado: vértices [0,1,5,3,0], germes incidentes [e03,e06];
- estrela do ponto-base [e02,e03,e05,e06,e20,e21];
- `Stage 311 based peripheral cusp paths: PASS`.

A primeira execução falhou por uma inversão na ordem de leitura das arestas de (mu_s) e (lambda_s). O log mostrou que as orientações corretas são as sequências acima; corrigimos os asserts e a execução seguinte passou. Não houve alteração nas cadeias certificadas, apenas na ordem orientada de percurso.

## Próxima etapa
Etapa 312: estudar o grupoide fundamental do toro cuspídeo e o efeito de trocar o caminho de transporte (whisker). Calcular como as palavras baseadas mudam por conjugação, e separar rigorosamente essa ambiguidade de basepoint da identificação geométrica com os meridianos do diagrama.
