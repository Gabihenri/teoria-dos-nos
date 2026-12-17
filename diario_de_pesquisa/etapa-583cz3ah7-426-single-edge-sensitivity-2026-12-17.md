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

## Resultado final homologado

A CI **50074772720** concluiu com sucesso; o verificador principal e os **2 testes pytest** passaram. A execução duplicada **50074766564** também terminou com sucesso.

### Cobertura

- 18 arestas; 36 perturbações candidatas (−2,+2).
- **31 cenários admissíveis** e **5 decrementos excluídos** por produzirem peso zero ou negativo.
- Caso-base reproduzido: custo MST 15, duas MSTs, escore secundário mínimo 124.

### Resultados nos 31 cenários válidos

- Custos primários observados: **13, 14, 15, 16 e 17**.
- Número de MSTs primárias: **1, 2, 3, 4, 5, 6 e 8**.
- Escores secundários mínimos observados: **114, 116, 121, 122, 126, 130, 131, 132, 134 e 138**.
- Empate no critério secundário: **5 cenários**.
- A árvore vencedora de AH.421 permaneceu como vencedora única em **19/31** cenários; em **12/31** houve alteração ou perda de unicidade da árvore de referência.

### Interpretação

A perturbação de magnitude 2 revela instabilidade mais acentuada que a perturbação ±1. Além de mudar o conjunto de MSTs, pode produzir empate no critério secundário, o que não ocorreu nos 35 cenários admissíveis da AH.425. A seleção lexicográfica original, portanto, não é robusta a todas as perturbações unitárias de magnitude 2.

A contagem 19/31 refere-se à preservação da árvore AH.421 como vencedora **única**; cenários com empate são classificados como não preservados, mesmo se a árvore original aparecer entre os vencedores.

CI principal: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50074772720  
CI duplicada: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50074766564

### Limites

A conclusão vale para perturbações isoladas ±2 em uma aresta do grafo ponderado finito. Não estabelece estabilidade contínua nem se estende automaticamente a perturbações simultâneas.
