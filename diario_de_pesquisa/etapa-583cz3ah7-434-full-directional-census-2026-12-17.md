# Etapa 583-CZ.3-AH.7.434 — censo direcional completo por pares de arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.433 identificou diferenças descritivas entre as quatro direções de perturbação, mas restringiu-se aos oito pares previamente selecionados por apresentarem algum resíduo escalar não nulo na AH.7.429. Essa seleção impede tratar as frequências observadas como representativas do conjunto de pares.

A AH.7.434 remove essa restrição e analisa todos os cenários válidos, incluindo pares com resíduos sempre nulos, e distingue as três classes geométricas relativas à árvore-base AH.421: árvore–árvore, corda–árvore e corda–corda.

## Método

1. Reutilizar os registros completos da AH.429: 578 cenários válidos e 34 excluídos por violação da positividade dos pesos.
2. Classificar os pares de arestas relativamente à árvore AH.421.
3. Para árvore–árvore, calcular extremos comuns e distância mínima na árvore.
4. Para corda–árvore, calcular o ciclo fundamental da corda, verificar se a aresta da árvore pertence ao ciclo e registrar posição/distância quando aplicável.
5. Para corda–corda, calcular comprimentos dos dois ciclos fundamentais, número de arestas comuns e vértices comuns.
6. Cruzar cada geometria com as quatro direções ordenadas (--, -+, +-, ++), mantendo resíduos nulos e não nulos.
7. Não interpretar frequências como probabilidades, nem atribuir causalidade ou invariância topológica.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_434_full_directional_census.py`
- Testes: `scripts/tests/test_stage583cz3ah7_434_full_directional_census.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-434.yml`

## Estado

Implementação publicada; aguardando execução da CI e aprovação dos quatro testes. Resultados numéricos ainda não homologados.

## Escopo lógico

O estudo é um censo exato de perturbações discretas de um grafo ponderado finito, condicionado à árvore-base AH.421. Os descritores geométricos dependem dessa árvore. Mesmo que surjam assimetrias, elas não serão automaticamente propriedades topológicas de nós/enlaces, efeitos causais ou leis gerais de grafos.
