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
- Para pares árvore–árvore, calcular a distância mínima entre os conjuntos de extremos na árvore-base.
- Associar as geometrias aos vetores de resíduos já calculados na AH.7.429.
- Não interpretar distâncias como invariantes topológicos ou relações causais.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_432_cycle_position_profiles.py`
- Testes: `scripts/tests/test_stage583cz3ah7_432_cycle_position_profiles.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-432.yml`

## Estado

Em validação pela CI. Nenhuma conclusão será homologada antes da execução completa e dos testes.
