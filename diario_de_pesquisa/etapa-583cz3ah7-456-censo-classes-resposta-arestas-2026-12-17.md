# Etapa 583-CZ.3-AH.7.456 — censo das classes de resposta de todas as arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A assimetria observada entre (0,1) e (2,3) na AH.455 é específica desse par ou integra padrões compartilhados por outras arestas do grafo ponderado?

## Método

- Reconstruir o grafo de 8 vértices e 18 arestas a partir das fontes AH.411/AH.414.
- Conferir o caso-base contra AH.419/AH.421: custo MST 15, duas MSTs, mínimo secundário 124 e multiplicidade secundária 1.
- Para cada uma das 18 arestas, examinar perturbações isoladas inteiras Δ em {-2,-1,+1,+2}, excluindo somente os casos em que o peso resultante não seja estritamente positivo.
- Enumerar exaustivamente as árvores geradoras para cada cenário admissível.
- Construir duas classificações distintas:
  1. classes numéricas: vetor ordenado de custo MST, multiplicidade MST, mínimo secundário e multiplicidade do mínimo secundário;
  2. classes completas: mesma assinatura, exigindo também identidade exata dos conjuntos de arestas das árvores selecionadas.
- A assinatura inclui o domínio de incrementos admissíveis de cada aresta; portanto, arestas com domínios diferentes não são artificialmente tratadas como equivalentes.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_456_all_edge_response_classes.py`
- Testes: `scripts/tests/test_stage583cz3ah7_456_all_edge_response_classes.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-456.yml`

## Estado de validação

**Implementação publicada; CI pendente.** Não há ainda resultado homologado para o censo AH.456. Os números de cenários admissíveis/excluídos e as classes serão registrados após a execução integral e os testes automatizados.

## Limites

A investigação é um censo discreto exaustivo de perturbações isoladas em um único grafo ponderado finito. Classes de resposta são classificações relativas às assinaturas definidas acima; não demonstram automorfismo, equivalência topológica, causalidade, estabilidade contínua ou invariante topológico.
