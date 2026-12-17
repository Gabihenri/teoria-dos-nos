# Etapa 583-CZ.3-AH.7.426 — sensibilidade unitária ampliada a ±2

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A árvore geradora selecionada pelo critério lexicográfico da AH.421 permanece estável quando o peso de uma única aresta sofre perturbação inteira de magnitude 2?

## Método

- Reutilizar os 18 pesos derivados dos transportes Nielsen certificados.
- Perturbar individualmente cada aresta por −2 e +2 (36 casos candidatos).
- Excluir explicitamente decrementos que produzam peso não positivo.
- Em cada cenário admissível, enumerar exaustivamente todos os subconjuntos de sete arestas, identificar árvores geradoras, minimizar o custo primário e, entre as MSTs, o escore secundário dos ciclos fundamentais.
- Comparar a árvore vencedora com a seleção de AH.421.
- Conferir o caso-base contra AH.419 e AH.421.

## Critério de validade

Todos os pesos devem permanecer estritamente positivos. Cenários excluídos são registrados, nunca tratados como resultados negativos ou como falhas matemáticas. A conclusão é limitada ao grafo ponderado finito e a perturbações de uma aresta.

## Estado inicial

Implementação e testes publicados; CI em execução. Nenhuma conclusão de estabilidade será registrada antes dos resultados e testes finais.

## Limitações

Não é análise de perturbações simultâneas, contínuas, nem de todos os sistemas Nielsen ou de invariantes topológicos de nós.
