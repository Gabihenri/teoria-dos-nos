# Etapa 583-CZ.3-E — identidade de decomposição em pares de caminhos

**Data:** 16/12/2026  
**Estado:** identidade validada em grafos pequenos por oráculo exaustivo e CI aprovada. Ainda não é contagem global do grafo de incidência.

## Formulação

Considere um ciclo simples bipartido de comprimento oito. Ao escolher um par de arestas opostas do ciclo como arestas de fechamento, as seis arestas restantes formam dois caminhos simples de comprimento três, disjuntos em vértices. Os extremos desses caminhos são ligados pelas duas arestas escolhidas.

Cada ciclo de comprimento oito possui exatamente quatro pares não ordenados de arestas opostas. Logo, existe uma bijeção com multiplicidade constante:

[
N_{\mathrm{pares\ válidos}}=4C_8,
qquad
C_8=\frac{N_{\mathrm{pares\ válidos}}}{4}.
]

Aqui, um par válido consiste em dois caminhos não orientados de comprimento três, disjuntos em todos os oito vértices, cujos quatro extremos são ligados pelas duas arestas cruzadas que completam o ciclo. Cada caminho é orientado canonicamente apenas para representação, do extremo no lado das colunas ao extremo no lado das linhas.

## Oráculo exaustivo

Foi criado `tests/test_stage583cz3e_path3_pair_identity.py`. O teste:

- enumera ciclos de comprimento oito diretamente por busca em profundidade e canonização por rotações e reversões;
- enumera caminhos simples de comprimento três e pares válidos, verificando disjunção de todos os vértices e as duas arestas cruzadas;
- compara as duas contagens e verifica a divisibilidade exata por quatro;
- testa o grafo completo (K_{4,4}) e 1.000 grafos bipartidos aleatórios (4\times4), com semente fixa 5830305.

Resultados da execução:

- (K_{4,4}): 72 ciclos simples de comprimento oito.
- 1.000 grafos aleatórios verificados sem divergência.
- Soma de ciclos nas instâncias aleatórias: 10.615.
- Soma de pares válidos de decomposição: 42.460, exatamente quatro vezes 10.615.
- Total de caminhos simples de comprimento três nas instâncias: 42.251.

## CI

- Workflow: `49733782958`.
- Job: `153205878715`.
- Resultado: `success`.
- Log confirma (K_{4,4}=72), 1.000 casos aleatórios e a identidade de multiplicidade quatro.

## Consequência e próximo passo

A identidade fornece uma fórmula correta para a contagem de ciclos 8 a partir de pares de caminhos 3. Contudo, a enumeração explícita dos pares permanece inviável na instância grande: a etapa CZ.3-D mediu 37.906.449.566 candidatos brutos antes dos filtros. A identidade resolve a multiplicidade, mas não a complexidade.

A próxima etapa deve desenvolver uma agregação por pares de extremos ou uma técnica de interseção de vizinhanças que conte somente pares válidos, sem materializar os candidatos inválidos. A otimização deve continuar sendo comparada com este oráculo exaustivo.

## Limites

Não foi calculado o total global (C_8). Nenhuma contagem de ciclos 8 para o grafo completo está homologada. O resultado é uma identidade combinatória validada em instâncias pequenas, não um invariante de nó ou enlace.
