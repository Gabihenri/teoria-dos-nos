# AH.7.694 — inventário global dos pares de tetraedros fonte e alvo

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Construir um registro individual dos 105 pares de tetraedros de cada complexo geométrico, totalizando 210 pares. Cada registro classifica a interseção combinatória prevista e indica se há certificado geométrico exato.

## Classificação

- **Face:** três vértices comuns; verifica se os vértices opostos estão em lados estritamente opostos do plano da face.
- **Aresta:** dois vértices comuns; registra uma normal racional ortogonal à aresta e verifica sinais estritos opostos.
- **Vértice:** um vértice comum; registra uma normal racional e verifica sinais estritos opostos.
- **Disjunto:** nenhum vértice comum; procura eixo SAT com separação estrita.

## Auditoria independente das normais

Cada normal emitida pela AH.693 é substituída diretamente nas condições geométricas. O inventário só marca o par como certificado se a normal tiver três coordenadas racionais, for ortogonal à aresta quando necessário e separar estritamente os vértices restantes. Portanto, a presença de uma normal não é tomada como prova sem reavaliação.

## Implementação

- `scripts/audit_join_ball_pair_inventory.py` — produz os registros fonte e alvo.
- `scripts/tests/test_join_ball_pair_inventory.py` — verifica 105 pares em cada complexo, a cobertura das quatro classes, a validação direta das normais e a preservação dos casos inconclusivos.
- Workflow de CI atualizado para executar a nova suíte.

## Interpretação

O inventário é uma auditoria completa da **classificação dos pares**, não necessariamente uma certificação geométrica completa. Pares inconclusivos permanecem explícitos; a propriedade `all_pairs_certified` só é verdadeira quando todos os pares fonte e alvo estão certificados e todos os tetraedros são não degenerados.

## Limites

Os critérios de separação estrita são suficientes. A ausência de um certificado não implica que exista uma interseção indevida: pode ser uma limitação do critério usado. Mesmo a aprovação de todos os pares, caso ocorra, precisa ser combinada com a validade da triangulação e das incidências do complexo para sustentar uma realização PL embutida. A isotopia ambiente R1 permanece uma questão separada.

## CI

CI **Verify oriented tangle transcription**, execução `51070131763`, job `157688297322`: `Ran 162 tests in 0.485s`, `OK`, conclusão `success`. A primeira execução falhou por declaração sintática incorreta da propriedade `all_pairs_certified`; a declaração foi corrigida e a execução seguinte passou.