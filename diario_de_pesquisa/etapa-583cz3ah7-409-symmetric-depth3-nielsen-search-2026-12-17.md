# Etapa 583-CZ.3-AH.7.409 — busca simétrica de profundidade três

**Data:** 17/12/2026  
**Base:** AH.401–AH.408

## Objetivo

Ampliar a busca pelas duas transições residuais (árvores 1→5 e 5→6), após a busca assimétrica AH.408 não encontrar caminhos de até cinco movimentos na distribuição testada.

## Método

Executar busca bidirecional com profundidade 3 em cada extremidade, restrita às duas transições residuais. O comprimento máximo dos caminhos procurados é seis movimentos elementares. Cada caminho reconstruído será reproduzido e comparado exatamente com a tupla-alvo.

## Limites

O espaço de busca cresce rapidamente. O resultado negativo, se houver, vale somente para a profundidade e o conjunto de movimentos codificados. Não será interpretado como prova de não-equivalência. O experimento não substitui um algoritmo geral de redução de bases livres.

## Arquivos

- `scripts/verify_stage583cz3ah7_409_symmetric_depth3_nielsen_search.py`
- `scripts/tests/test_stage583cz3ah7_409_symmetric_depth3_nielsen_search.py`
- `.github/workflows/verify-stage583cz3ah7-409.yml`

Resultado e CI aguardando execução.
