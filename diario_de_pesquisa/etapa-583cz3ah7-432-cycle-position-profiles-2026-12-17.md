# Etapa 583-CZ.3-AH.7.432 — comprimentos e posições nos ciclos fundamentais

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Entre os pares com resíduos não nulos, a posição da aresta da árvore dentro do ciclo fundamental da corda, ou a distância entre arestas da árvore em pares árvore–árvore, apresenta algum padrão descritivo?

## Método

- Reutilizar os oito pares validados na AH.7.431.
- Para pares corda–árvore, calcular o comprimento do ciclo fundamental e a posição da aresta da árvore no caminho da árvore que fecha a corda.
- Para pares árvore–árvore, calcular a distância mínima entre os conjuntos de extremos na árvore-base AH.421.
- Associar as geometrias aos vetores de resíduos já calculados na AH.7.429.
- Não interpretar distâncias como invariantes topológicos ou relações causais.

## Resultados homologados

A CI executou o cálculo completo e aprovou os três testes.

- 578 cenários válidos; 15 cenários com resíduo escalar não nulo; 8 pares distintos.
- Tipos: 5 pares corda–árvore e 3 pares árvore–árvore.
- Nos cinco pares corda–árvore: quatro ciclos fundamentais têm comprimento 4 e um tem comprimento 3.
- Posições da aresta da árvore no caminho da árvore: três casos na posição 0, um na posição 2 e um na posição 1 (medida a partir do primeiro extremo da corda). A distância mínima a um extremo é zero em quatro casos e um em um caso.
- Nos três pares árvore–árvore: dois compartilham um extremo (distância mínima 0) e um é disjunto (distância mínima 1).

### Perfis por par

| Par | Tipo | Geometria | Resíduos (custo MST, mínimo secundário) |
|---|---|---|---|
| (0,1)–(0,2) | Corda–árvore | ciclo 4; posição 0 | (0,−4), (0,+4) |
| (0,1)–(1,3) | Corda–árvore | ciclo 4; posição 2 | (0,−6), (0,+2) |
| (0,1)–(2,3) | Corda–árvore | ciclo 4; posição 1 | (0,−8), (+1,−4) |
| (0,2)–(0,4) | Corda–árvore | ciclo 3; posição 0 | (−1,0) |
| (4,5)–(5,7) | Corda–árvore | ciclo 4; posição 0 | (0,−1) |
| (0,2)–(1,3) | Árvore–árvore | distância 1 | (0,−2), (0,+2) |
| (0,2)–(2,3) | Árvore–árvore | distância 0 | (0,−4), (0,+4) |
| (1,3)–(2,3) | Árvore–árvore | distância 0 | (0,+2) |

A posição é um índice de aresta no caminho orientado do primeiro ao segundo extremo da corda, não uma distância topológica do nó.

## Interpretação limitada

- Ciclos de mesmo comprimento e posições semelhantes apresentam sinais e magnitudes distintos; a geometria, isoladamente, não determina o resíduo.
- O maior módulo secundário observado, 8, ocorre no par cuja aresta da árvore ocupa a posição interna do caminho fundamental. É um único caso, não uma regra.
- Entre pares árvore–árvore, distância mínima zero acompanha resíduos secundários de −4 e +2 em pares diferentes; distância um acompanha −2 e +2.
- O resíduo primário não nulo aparece em apenas um dos oito pares distintos, embora em dois cenários do mesmo par os registros de AH.429 apresentem custo primário +1 e em um cenário de outro par −1.

## Arquivos e testes

- Verificador: `scripts/verify_stage583cz3ah7_432_cycle_position_profiles.py`
- Testes: `scripts/tests/test_stage583cz3ah7_432_cycle_position_profiles.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-432.yml`

CI [50079391408](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50079391408): sucesso; etapas de cálculo e testes concluídas; 3 testes aprovados.

## Escopo lógico

Resultado computacional exato para os oito pares e a árvore-base AH.421. Comprimento de ciclo fundamental e distância na árvore são descritores combinatórios dependentes dessa árvore-base; não são invariantes topológicos de nós/enlaces, não demonstram causalidade e não sustentam generalização para outros grafos.
