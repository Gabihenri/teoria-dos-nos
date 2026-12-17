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

## Resultado computacional e CI

Workflow `50066972098` concluído com sucesso:
- Verificador principal: sucesso.
- Testes automatizados: **2 aprovados**.
- Casos examinados: 2/2.
- Caminhos encontrados: **2/2**.
- Comprimento de cada caminho: 6 movimentos Nielsen.
- Estados em cada bola (origem e destino): 311.646.
- Soma dos estados das quatro bolas: 1.246.584.
- Replay exato das duas sequências: confirmado.

### Certificados encontrados

Para 1→5:
1. Multiplicar à esquerda o gerador 2 pelo gerador 4.
2. Multiplicar à esquerda o gerador 3 pelo gerador 4.
3. Multiplicar à direita o gerador 5 pelo inverso do gerador 4.
4. Multiplicar à esquerda o gerador 5 pelo gerador 4.
5. Multiplicar à direita o gerador 3 pelo inverso do gerador 4.
6. Multiplicar à direita o gerador 2 pelo inverso do gerador 4.

Para 5→6:
1. Multiplicar à direita o gerador 2 pelo gerador 5.
2. Multiplicar à direita o gerador 3 pelo gerador 5.
3. Multiplicar à direita o gerador 4 pelo gerador 5.
4. Multiplicar à esquerda o gerador 4 pelo inverso do gerador 5.
5. Multiplicar à esquerda o gerador 3 pelo inverso do gerador 5.
6. Multiplicar à esquerda o gerador 2 pelo inverso do gerador 5.

Os índices dos geradores nas listas acima são baseados em índices Python (0 a 4); a ordem das operações é exatamente a ordem da lista `path` emitida pelo verificador.

**Conclusão:** as duas transições residuais têm certificados explícitos, completando 18/18 transições da família examinada. Isto certifica as equivalências por Nielsen entre as tuplas específicas usadas nas transições, não uma afirmação mais ampla sobre todas as apresentações possíveis.
