# Etapa 583-CZ.3-AH.7.460 — mecanismo aditivo da classe de quatro arestas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## Pergunta

Qual mecanismo combinatório explica por que as quatro arestas \((1,5),(1,6),(4,6),(5,6)\) possuem a mesma assinatura numérica de resposta nas etapas AH.456 e AH.457, embora a AH.458 tenha encontrado grupo de automorfismos ponderados trivial?

## Hipótese matemática a testar

Na codificação usada pela pesquisa, para cada árvore geradora \(T\), o escore secundário pode ser escrito como soma sobre as arestas fora de \(T\) dos pesos das cordas mais os comprimentos ponderados dos caminhos fundamentais. A sensibilidade de uma aresta \(e\) é o coeficiente \(c_T(e)\) que conta quantas parcelas do escore secundário são afetadas quando seu peso varia.

Se, para todas as perturbações admissíveis consideradas, a família completa de árvores geradoras de custo primário mínimo permanecer inalterada, excluir \(e\) de todas essas árvores e satisfizer \(c_T(e)=1\) para cada árvore mínima, então cada escore secundário muda exatamente por \(\delta\). Consequentemente, o mínimo secundário também muda por \(\delta\), sem alteração da multiplicidade dos minimizadores.

## Implementação

- Verificador: \`scripts/verify_stage583cz3ah7_460_four_edge_additive_response.py\`
- Testes: \`scripts/tests/test_stage583cz3ah7_460_four_edge_additive_response.py\`
- Workflow: \`.github/workflows/verify-stage583cz3ah7-460.yml\`

O verificador reconstrói todas as árvores geradoras e seus coeficientes de sensibilidade a partir da identidade exata AH.456. Para cada uma das quatro arestas e cada \(\delta\in\{-3,-2,-1,+1,+2,+3\}\), confere a família completa de MSTs, a exclusão da aresta de todas as MSTs, o coeficiente unitário e o deslocamento de todos os escores secundários.

## Resultado esperado, ainda não homologado

A motivação é a resposta observada no artefato AH.457: custo MST 15, duas MSTs, escores secundários \(124+\delta\) e \(132+\delta\), com mínimo secundário \(124+\delta\) e multiplicidade 1. A AH.460 foi criada para verificar diretamente o mecanismo em vez de inferi-lo apenas a partir dos mínimos.

## Limites

O resultado, se aprovado, explicará uma classe de resposta do grafo ponderado auxiliar. Não explicará equivalência de nós/enlaces, não produzirá invariante topológico e não demonstrará estabilidade contínua ou universal para outros grafos.

## Homologação

Pendente de execução integral e testes CI. Nenhum resultado da AH.460 é declarado homologado nesta versão.
