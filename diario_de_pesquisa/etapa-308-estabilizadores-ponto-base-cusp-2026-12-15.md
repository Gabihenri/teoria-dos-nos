# Etapa 308 — Estabilizadores de pontos e arestas periféricas — 15/12/2026

## Objetivo
Substituir a marcação combinatória de flag por uma marcação mais fraca e geometricamente mais natural: um vértice do toro periférico. O vértice escolhido é o mesmo vértice global 0 usado como basepoint nas palavras periféricas de \(\pi_1\) das Etapas 282–283.

## Ação nos vértices e arestas
A ação dos oito elementos de \(D_8\) foi induzida nas 12 classes de vértices e nas 36 órbitas de arestas da triangulação da cúspide strand.

Resultados:
- 12 vértices: três órbitas de tamanho 4;
- 36 arestas: cinco órbitas, uma de tamanho 4 e quatro de tamanho 8.

Para o vértice-base \(v_0\), a enumeração exata fornece:
\[
\operatorname{Stab}_{D_8}(v_0)=\{0,3\}.
\]
Logo o estabilizador tem ordem 2, e seu índice 3 é um dos seis conjugadores de \(r\) para \(r^{-1}\):
\[
h r h^{-1}=r^{-1},\qquad h=3.
\]

Portanto, fixar apenas o vértice-base não quebra a conjugação entre \(r\) e \(r^{-1}\). Isso contrasta com a Etapa 307: todo flag completo tem estabilizador trivial, mas o vértice subjacente tem estabilizador não trivial.

## Interpretação
A marcação por um ponto do toro é estritamente mais fraca do que marcar um flag (vértice–aresta–face). O ponto-base usado para escrever as palavras periféricas é uma marcação combinatória genuína da superfície triangulada, mas não determina:
- uma direção tangente ou setor local;
- uma aresta incidente distinguida;
- um sistema de caminhos no complemento até o ponto-base do diagrama de Meilhan.

Assim, o automorfismo de índice 3 continua admissível no nível da ação simplicial que fixa o vértice. Para obter uma marcação que o exclua, será necessário acrescentar dados legítimos, por exemplo uma direção/sector ou um caminho baseado, e verificar o estabilizador desses dados — sem presumir que sejam meridianos nomeados.

## Auditoria e CI
O script `scripts/borromean_semisimplicial_cusp_point_marking.py` verifica bijetividade das ações em vértices e arestas, as partições em órbitas e o estabilizador do vértice-base.

CI [49476389995](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49476389995) success. O log confirma:
- órbitas de vértices: \(\{4:3\}\);
- órbitas de arestas: \(\{4:1,8:4\}\);
- estabilizador do vértice 0: [0,3], ordem 2;
- conjugador preservado pelo vértice: [3];
- Etapa 308 PASS.

## Limites
O resultado é exato para a ação simplicial de \(D_8\) já enumerada. Fixar um vértice não é o mesmo que fixar um flag, uma classe de caminhos no complemento ou a marcação de meridianos/longitudes de Meilhan. Não se afirma isotopia ambiente marcada nem realização por isometrias hiperbólicas.

## Próxima etapa
Etapa 309: calcular o estabilizador do vértice-base junto com cada dado local incidente — aresta, setor/flag e orientação — e comparar com a ação nos ciclos periféricos \(\mu_s,\lambda_s\). O objetivo é determinar o menor enriquecimento combinatório do ponto-base que elimina o conjugador de índice 3, antes de tentar construir um caminho marcado até a apresentação Wirtinger.
