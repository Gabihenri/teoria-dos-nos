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
