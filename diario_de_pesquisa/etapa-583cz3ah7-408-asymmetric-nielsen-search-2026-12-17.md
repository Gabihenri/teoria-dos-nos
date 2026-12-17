# Etapa 583-CZ.3-AH.7.408 — busca assimétrica nas duas transições residuais

**Data:** 17/12/2026  
**Base:** AH.401–AH.407

## Pergunta

As transições entre as árvores 1→5 e 5→6, não resolvidas pela busca simétrica até profundidade 2 por lado na AH.407, admitem certificados explícitos em uma busca assimétrica mais profunda?

## Método

A etapa restringe a busca a essas duas transições. Parte das tuplas candidatas AH.406 e das tuplas-alvo AH.401. Executa busca bidirecional com profundidade 2 na origem e 3 no destino, permitindo caminhos de até cinco movimentos elementares de Nielsen. Cada caminho encontrado é reproduzido operação por operação e comparado literalmente com a tupla-alvo.

A restrição de escopo evita recalcular as 16 transições já certificadas na AH.407. O relatório registra o número de estados em cada bola e a validação de replay.

## Limite lógico

Encontrar uma sequência fornece certificado explícito. Não encontrar caminho nesse limite assimétrico não demonstra não-equivalência por Nielsen nem falha da equivalência geométrica.

## Arquivos

- `scripts/verify_stage583cz3ah7_408_asymmetric_nielsen_search.py`
- `scripts/tests/test_stage583cz3ah7_408_asymmetric_nielsen_search.py`
- `.github/workflows/verify-stage583cz3ah7-408.yml`

Resultado numérico e CI serão acrescentados após execução.

## Resultado computacional e CI

Workflow `50066823799` concluído com sucesso:
- Verificador principal: sucesso.
- Testes: **2 aprovados**.
- As duas transições foram examinadas.
- Nenhum caminho foi encontrado com profundidade 2 na origem e 3 no destino.
- Para cada transição, a bola da origem contém 5.951 estados e a do destino 311.646 estados.

Assim, a busca não encontrou certificado de comprimento até 5 dentro dessa distribuição assimétrica de profundidades. Isso não prova não-equivalência; apenas desloca a fronteira da busca limitada. A AH.408 está validada como experimento computacional reproduzível, não como resolução das duas transições.
