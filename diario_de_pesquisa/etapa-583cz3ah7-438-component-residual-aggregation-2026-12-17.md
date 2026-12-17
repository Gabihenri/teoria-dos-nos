# Etapa 583-CZ.3-AH.7.438 — agregação dos resíduos por componente do suporte

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A concentração de incidências observada por aresta em AH.7.437 está localizada em uma única componente conexa do grafo de suporte de AH.7.436? Como os resíduos primários, secundários e as direções se distribuem entre as componentes?

## Método

Importar os resultados reproduzíveis dos verificadores AH.7.436 e AH.7.437. Agregar, para cada componente conexa:
- número de arestas de suporte e composição árvore/corda;
- soma das incidências de pares;
- incidências de cenários não nulos atribuídos às arestas;
- incidências de resíduos no custo primário e no escore secundário;
- distribuição direcional ordenada.

Validar que as componentes formam uma partição exata das sete arestas de suporte. Preservar a convenção de AH.7.437: cada cenário de par é atribuído às duas arestas participantes, logo as somas são incidências ponderadas, não contagens de eventos independentes.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_438_component_residual_aggregation.py`
- Testes: `scripts/tests/test_stage583cz3ah7_438_component_residual_aggregation.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-438.yml`

## Estado

A primeira CI da versão otimizada falhou em uma asserção fixa incorreta para o total de resíduos primários; o cálculo chegou ao verificador, mas a etapa foi interrompida antes dos testes unitários. A asserção foi corrigida para verificar conservação diretamente contra os totais de AH.7.435, atribuindo cada cenário às duas arestas participantes. Correção publicada no commit `675f648`; aguardando nova CI. Não homologar antes da execução integral e dos testes.

## Escopo

Agregação descritiva dos registros finitos AH.7.435–AH.7.437. Componentes e classificação árvore/corda relativos à árvore-base AH.421. Não estabelece causalidade, independência estatística, invariância topológica ou generalização a outros grafos.
