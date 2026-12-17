# Etapa 583-CZ.3-AH.7.418 — perfil de custos Nielsen nos ciclos fundamentais

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.412 (base de ciclos), AH.7.414 (atlas enraizado), AH.7.417 (caminhos mínimos ponderados).

## Pergunta

Em cada um dos onze ciclos fundamentais do grafo de trocas, qual é o custo Nielsen do transporte pela corda (aresta fora da árvore), pela rota alternativa na árvore geradora e pelo caminho globalmente mínimo no grafo ponderado?

## Método

1. Recuperar os onze ciclos fundamentais certificados em AH.412.
2. Para cada ciclo, reconstruir o caminho simples na árvore entre as extremidades da corda.
3. Somar os movimentos Nielsen das arestas da rota na árvore e da corda direta.
4. Calcular o caminho globalmente mínimo entre as extremidades usando Dijkstra sobre as 18 arestas.
5. Reproduzir exatamente, sobre as tuplas de palavras livres reduzidas, os três transportes e suas inversas.

## Critério de aprovação

- 8 vértices, 18 arestas e 11 ciclos fundamentais;
- os onze ciclos analisados;
- replay exato para rota na árvore, corda direta e caminho global mínimo, incluindo inversas;
- custo global mínimo não superior aos dois caminhos alternativos.

## Limites

O estudo compara apenas os transportes Nielsen registrados nas arestas do grafo finito. Não prova minimalidade global em todo o grupo de Nielsen/Aut(F5), nem fornece relações gerais de grupos de classes de mapeamento.

## Arquivos

- `scripts/verify_stage583cz3ah7_418_fundamental_cycle_cost_profile.py`
- `scripts/tests/test_stage583cz3ah7_418_fundamental_cycle_cost_profile.py`
- `.github/workflows/verify-stage583cz3ah7-418.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50071543500** concluiu com sucesso; o script principal executou e os testes reportaram **2 passed**. A execução subsequente **50071535455** também terminou com sucesso.

| Corda | Arestas no ciclo | Rota árvore | Corda direta | Mínimo global |
|---|---:|---:|---:|---:|
| 1–6 | 3 | 7 | 7 | 7 |
| 2–3 | 4 | 7 | 3 | 3 |
| 2–4 | 3 | 5 | 1 | 1 |
| 3–5 | 3 | 9 | 5 | 5 |
| 3–7 | 5 | 9 | 5 | 5 |
| 4–5 | 4 | 13 | 3 | 3 |
| 4–6 | 3 | 7 | 6 | 5 |
| 4–7 | 4 | 7 | 4 | 3 |
| 5–6 | 4 | 14 | 7 | 7 |
| 5–7 | 5 | 14 | 5 | 5 |
| 6–7 | 4 | 8 | 2 | 2 |

Todos os custos são contagens de movimentos Nielsen.

### Síntese quantitativa

- 11/11 ciclos fundamentais analisados.
- 10 cordas são estritamente mais baratas que a rota alternativa na árvore; 1 tem custo igual; nenhuma é mais cara.
- Soma dos custos das rotas na árvore: **100 movimentos**.
- Soma dos custos das cordas diretas: **48 movimentos**.
- Soma dos custos mínimos globais entre as extremidades das cordas: **46 movimentos**.
- Em 4–6, o caminho mínimo global (4→2→7→6, custo 5) é mais barato que a corda direta (custo 6).
- Em 4–7, o caminho mínimo global (4→2→7, custo 3) é mais barato que a corda direta (custo 4).
- Todos os transportes pela árvore, corda e caminho mínimo, bem como suas inversas, foram verificados por replay exato de palavras livres reduzidas.

### Interpretação e limites

Neste grafo finito ponderado, as cordas fora da árvore fornecem alternativas muito mais econômicas que as rotas na árvore para quase todos os ciclos fundamentais. O fenômeno é claro na soma agregada: 48 contra 100 movimentos. Os dois atalhos globais reduzem a soma dos mínimos para 46.

Isso descreve o custo dos certificados específicos já construídos. Não significa que os ciclos sejam relações não triviais de holonomia: AH.413 já certificou retorno exato à base inicial em cada ciclo fundamental. Tampouco prova minimalidade em todas as sequências Nielsen possíveis de Aut(F5).

Execução principal: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50071543500
Execução subsequente: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50071535455
