# Etapa 583-CZ.3-AH.7.427 — sensibilidade a perturbações simultâneas de duas arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Questão

A seleção lexicográfica da AH.421 resiste a alterações simultâneas de dois pesos? Existem interações que não aparecem nos testes isolados AH.7.425 e AH.7.426?

## Método

- Considerar todos os pares não ordenados de arestas distintas do grafo de 18 arestas: C(18,2)=153.
- Para cada par, aplicar independentemente deltas −1 e +1 a cada peso: 4 combinações por par, 612 cenários candidatos.
- Excluir cenários em que qualquer peso se torne não positivo.
- Para cada cenário admissível, enumerar exaustivamente todos os subconjuntos de sete arestas, selecionar todas as MSTs e aplicar o escore secundário dos ciclos fundamentais.
- Comparar o vencedor lexicográfico com a árvore selecionada em AH.421.
- Validar o cenário-base contra AH.419/AH.421.

## Resultados computacionais

A CI principal [50075182709](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50075182709) concluiu com sucesso. O verificador executou e os testes pytest passaram: **2 passed**.

- Grafo: 8 vértices e 18 arestas.
- Pares examinados: 153; cenários candidatos: 612.
- Cenários válidos: **578**; excluídos: **34**.
- Os 34 excluídos decorrem do peso-base 1 da aresta (2,4): decrementá-la em 1 produz peso zero. Para cada uma das outras 17 arestas, as duas escolhas do sinal dessa outra aresta geram os dois cenários excluídos.
- Cenário-base: custo MST 15; 2 MSTs primárias; escores secundários 124 e 132; mínimo secundário único 124. A árvore escolhida na AH.421 é `(0,2), (1,3), (2,3), (2,4), (2,7), (4,5), (6,7)`.
- Custos primários observados: 13, 14, 15, 16 e 17.
- Quantidades de MSTs primárias observadas: 1 a 7.
- Escores secundários mínimos distintos observados: 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 134, 135, 136, 137, 138 e 140.
- Empate no mínimo secundário: 7 cenários.
- A árvore AH.421 permaneceu como vencedora lexicográfica única em **479/578** cenários (82,87%).
- Em **99/578** cenários (17,13%), houve mudança da vencedora ou perda da unicidade da seleção.
- Os 99 cenários afetados envolvem 53 pares distintos: 8 pares aparecem em um cenário afetado, 44 pares em dois cenários e um par em três cenários.
- Padrões de sinais entre os 99 cenários afetados: (−1,−1): 16; (−1,+1): 28; (+1,−1): 24; (+1,+1): 31.
- O par (1,3)–(2,3) foi o único com três cenários afetados; os demais pares afetados aparecem uma ou duas vezes.

## Interpretação

A árvore AH.421 apresenta estabilidade predominante, mas não invariância sob perturbações simultâneas: 82,87% dos cenários admissíveis preservam a seleção lexicográfica, enquanto 17,13% alteram a vencedora ou sua unicidade. A perturbação de duas arestas revela um conjunto amplo de interações: 53 dos 153 pares produzem ao menos um cenário afetado.

Os números são propriedades do grafo ponderado finito e do critério lexicográfico definidos nas etapas anteriores. A frequência de cenários afetados não mede probabilidade, pois os sinais foram enumerados uniformemente como casos combinatórios, não amostrados de um modelo estatístico.

## Estado e validação

- Verificador: `scripts/verify_stage583cz3ah7_427_two_edge_sensitivity.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_427_two_edge_sensitivity.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-427.yml`.
- CI principal homologada: [50075182709](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50075182709), sucesso, com 2 testes aprovados.
- A CI duplicada 50075196106 não é necessária para a homologação; não substitui a execução principal.
- A suíte foi posteriormente convertida para `unittest` e o workflow atualizado para eliminar a instalação externa de pytest. A validação da revisão de infraestrutura é acompanhada separadamente pela CI 50075961456.

## Estrutura das interações com a árvore-base

Classificando os 99 cenários afetados pelo número de arestas perturbadas que pertencem à árvore-base AH.421:

- 21 cenários perturbam duas arestas da árvore-base;
- 58 cenários perturbam uma aresta da árvore-base e uma aresta fora dela;
- 20 cenários perturbam duas arestas fora da árvore-base.

A instabilidade não se concentra apenas em perturbações das arestas escolhidas: 20 dos 99 cenários afetados envolvem exclusivamente arestas não pertencentes à árvore-base. Isso é compatível com trocas competitivas de arestas na árvore geradora mínima. O resultado é descritivo para esta enumeração, não um princípio geral sobre MSTs.

## Limites

O experimento trata apenas de pares de arestas, com perturbações inteiras individuais de magnitude 1 em cada membro do par, no grafo ponderado finito certificado. Não cobre perturbações de três ou mais arestas, amplitudes arbitrárias, domínio contínuo, nem invariantes topológicos gerais. A CI valida a execução do algoritmo e os testes codificados; não transforma os resultados em teorema geral sobre grafos ou sobre grupos de tranças/nós.
