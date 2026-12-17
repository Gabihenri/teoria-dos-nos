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
- A assinatura inclui o domínio de incrementos admissíveis de cada aresta.
- Otimização validada: pré-cálculo dos custos primários e dos escores secundários de todas as árvores, com coeficiente exato de sensibilidade por aresta. Para cada árvore MST em cada cenário, o escore atualizado pela fórmula de sensibilidade foi conferido por recomputação direta independente.

## Resultado homologado

Grafo com 8 vértices e 18 arestas. Foram considerados 72 cenários candidatos (18 × 4); 66 admissíveis e 6 excluídos porque produziriam peso não positivo.

- Classes numéricas: **15**.
- Classes completas: **15**.
- Distribuição de ambas: **14 classes unitárias e uma classe com 4 arestas**.
- A única classe compartilhada por mais de uma aresta é {(1,5), (1,6), (4,6), (5,6)}. Essas quatro arestas têm assinaturas numéricas e árvores selecionadas exatamente iguais em todo o domínio admissível.
- As outras 14 arestas têm assinaturas completas próprias. Em particular, (0,1) e (2,3) são classes unitárias distintas: a assimetria da AH.455 não se reduz a um comportamento compartilhado entre elas.
- A árvore selecionada de AH.421 permaneceu como vencedora única em **51 dos 66 cenários**.
- Houve empate no critério secundário em **5 cenários**: (0,6) com Δ=-2; (2,7) com Δ=+2; (3,5) com Δ=-2; (4,7) com Δ=-2; e (6,7) com Δ=+2.

### Seis exclusões

| Aresta | Incremento excluído | Peso-base |
|---|---:|---:|
| (0,2) | -2 | 2 |
| (1,3) | -2 | 2 |
| (2,4) | -2 | 1 |
| (2,4) | -1 | 1 |
| (2,7) | -2 | 2 |
| (6,7) | -2 | 2 |

## Interpretação e limites

O censo identifica uma única classe de resposta repetida, com quatro arestas, e 14 comportamentos unitários segundo a assinatura completa definida. As arestas (0,1) e (2,3) permanecem distintas, corroborando a assimetria descrita na AH.455 dentro deste grafo e deste conjunto de perturbações.

A coincidência de assinaturas não demonstra automorfismo do grafo, equivalência estrutural fora do observável adotado ou equivalência topológica. Da mesma forma, assinaturas distintas não provam não equivalência topológica. O resultado é um censo discreto exaustivo de um grafo ponderado finito; não estabelece causalidade, estabilidade contínua ou invariante topológico.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_456_all_edge_response_classes.py`
- Testes: `scripts/tests/test_stage583cz3ah7_456_all_edge_response_classes.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-456.yml`

## Homologação computacional

- CI: [50102909724](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50102909724) — sucesso.
- Commit validado: `a62e5eb78486c79b867b929db30731b8d646f4a7`.
- Cálculo integral e três testes unitários concluídos com sucesso.
- A fórmula de sensibilidade secundária foi confrontada com recálculo direto para cada árvore MST dos cenários enumerados.

**Estado:** homologada computacionalmente. A homologação cobre o censo finito, a implementação da fórmula de sensibilidade e os testes indicados; não implica generalização topológica ou contínua.
