# Etapa 583-CZ.3-AH.7.433 — decomposição direcional dos resíduos por geometria

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.432 homologou descritores geométricos para os oito pares que apresentam resíduos escalares não nulos na AH.7.429. A AH.7.433 pergunta se, dentro desses pares, o sinal e a magnitude dos resíduos dependem descritivamente da direção da perturbação simultânea `(±1, ±1)`.

## Método

1. Importar os registros completos da AH.7.429, preservando inclusive os cenários com resíduos nulos.
2. Restringir a análise aos oito pares selecionados pela condição de resíduo não nulo na AH.7.429 e descritos geometricamente na AH.7.432.
3. Identificar separadamente as quatro direções ordenadas `--`, `-+`, `+-` e `++`; a ordem corresponde à primeira e à segunda aresta do par.
4. Relacionar cada cenário aos descritores da AH.432: tipo corda–árvore ou árvore–árvore; comprimento/posição/distância ou distância mínima entre extremos.
5. Produzir perfis por par e tabelas agregadas por classe geométrica, sem inferência probabilística ou causal.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_433_directional_residual_profiles.py`
- Testes: `scripts/tests/test_stage583cz3ah7_433_directional_residual_profiles.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-433.yml`

## Otimização de desempenho e validação

A primeira execução (CI 50080320165) e a execução após a redução de cálculos duplicados (CI 50080625897) permaneceram sem concluir a etapa de cálculo. A inspeção da cadeia identificou que AH.7.427 chama a enumeração exaustiva de árvores geradoras repetidamente para cada cenário, embora a topologia do grafo permaneça fixa.

Na AH.7.425, a função `_enumerate` foi otimizada para enumerar e armazenar em cache, uma única vez por topologia, os conjuntos de arestas que formam árvores geradoras. Para cada perturbação, recalculam-se os pesos, o custo primário e o escore secundário apenas sobre essas árvores. A alteração preserva a enumeração exata e não usa aproximações. Commit: `1b452ab1d18afd284d67cf4452915c36f6ca09fb`.

O workflow AH.7.433 passou a observar explicitamente os scripts upstream AH.425, AH.427 e AH.428. Execução integrada após a otimização: CI 50081110601, ainda em andamento no último registro consultado. O log remoto ainda não estava disponível.

## Resultados e homologação

CI integrada AH.7.433: **50081110601**, concluída com sucesso. O cálculo e os quatro testes automatizados passaram. O cálculo direcional foi concluído em aproximadamente 89 segundos no runner da CI.

Resultados:
- 8 pares selecionados, 4 direções ordenadas por par, totalizando **32 cenários válidos**.
- **15/32** cenários apresentam ao menos um resíduo escalar não nulo; 17/32 têm ambos os resíduos escalares nulos.
- Frequência de cenários não nulos por direção: --: 2; -+: 5; +-: 3; ++: 5.
- Entre os três cenários com resíduo no custo primário, dois ocorrem em --/++ para o par corda–árvore com ciclo de comprimento 4 e posição interna 1; um ocorre em +- para o par corda–árvore com ciclo de comprimento 3 e posição 0.
- Os resíduos secundários não têm sinal uniforme por direção: há valores positivos e negativos nas direções --, -+, +- e ++.

Agregação por descritor geométrico:
- Corda–árvore, ciclo 3, posição 0, distância 0: 1/4 cenários não nulos; custo primário em [−1, 0], secundário [0, 0].
- Corda–árvore, ciclo 4, posição 0, distância 0: 3/8 não nulos; custo [0, 0], secundário [−4, +4].
- Corda–árvore, ciclo 4, posição 1, distância 1: 3/4 não nulos; custo [0, +1], secundário [−8, 0].
- Corda–árvore, ciclo 4, posição 2, distância 0: 2/4 não nulos; custo [0, 0], secundário [−6, +2].
- Árvore–árvore, distância mínima 0: 4/8 não nulos; custo [0, 0], secundário [−4, +4].
- Árvore–árvore, distância mínima 1: 2/4 não nulos; custo [0, 0], secundário [−2, +2].

Interpretação limitada:
1. A distribuição observada não é uniforme entre as quatro direções: -+ e ++ têm cinco cenários não nulos cada, contra dois em -- e três em +-. A amostra é pequena e previamente condicionada aos oito pares com resíduos não nulos na AH.429; isso não é evidência de assimetria geral.
2. A posição interna 1 coincide com o único grupo geométrico em que o resíduo do custo primário varia até +1; porém o grupo tem apenas quatro cenários. Não é uma lei geométrica.
3. O resíduo secundário muda de sinal em várias classes geométricas. Comprimento/posição do ciclo não determinam isoladamente sinal ou magnitude.
4.. A decomposição é exata para os 32 cenários selecionados e para a árvore-base AH.421. Não é invariante topológico, inferência causal ou resultado geral sobre grafos.

**Homologação:** CI 50081110601 — sucesso; 4 testes aprovados.

## Estado

AH.7.433 homologada. A próxima etapa deve reduzir o viés de seleção: estender a tabulação direcional aos 578 cenários válidos e a todos os pares de arestas, classificando também pares corda–corda, antes de formular qualquer hipótese sobre assimetria direcional.

## Escopo lógico

A análise é uma tabulação exata de um conjunto finito de cenários de perturbação e oito pares selecionados previamente. Não estabelece causalidade, probabilidades, invariantes topológicos, comportamento universal ou teoremas para grafos arbitrários. A seleção condicionada a resíduos não nulos também impede interpretar as frequências como representativas de todos os pares do grafo.
