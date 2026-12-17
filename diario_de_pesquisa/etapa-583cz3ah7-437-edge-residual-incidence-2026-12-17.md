# Etapa 583-CZ.3-AH.7.437 — incidência ponderada dos resíduos por aresta

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A concentração de pares identificada em AH.7.436 também aparece quando cada cenário residual é atribuído às duas arestas participantes? Quais arestas acumulam incidências de resíduos no custo primário e no escore secundário, e como essas incidências se distribuem por direção?

## Método

Partir dos perfis completos de AH.7.435. Para cada cenário com pelo menos um resíduo escalar não nulo, atribuir uma ocorrência a cada uma das duas arestas do par. Separar:
- incidência em pares;
- incidência de cenários não nulos;
- ocorrências com resíduo no custo primário;
- ocorrências com resíduo no escore secundário;
- contagens por direção ordenada;
- conjunto de arestas parceiras.

A contagem é deliberadamente denominada incidência ponderada: um mesmo cenário aparece nas duas arestas e, portanto, a soma global deve ser o dobro do número de cenários não nulos.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_437_edge_residual_incidence.py`
- Testes: `scripts/tests/test_stage583cz3ah7_437_edge_residual_incidence.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-437.yml`

## Estado

Implementação publicada; aguardando CI. A análise depende dos dados exatos AH.7.435 e não será homologada antes da conclusão dos testes.

## Escopo

Atribuição combinatória de registros a arestas no grafo finito AH.421. As incidências não são probabilidades, eventos independentes, efeitos causais ou invariantes topológicos.
