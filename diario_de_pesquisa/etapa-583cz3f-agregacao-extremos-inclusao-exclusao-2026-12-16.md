# Etapa 583-CZ.3-F — agregação por pares de extremos e inclusão-exclusão

**Data:** 16/12/2026  
**Estado:** fórmula de agregação validada em grafos pequenos por comparação com enumeração explícita; aplicação global ainda não realizada.

## Objetivo

Reduzir a enumeração de pares de caminhos de comprimento três, agrupando caminhos pelo par de extremos e contando pares disjuntos por inclusão-exclusão sobre os vértices internos.

## Fórmula para dois pares de extremos

Considere dois pares de extremos distintos (P=(c_1,r_1)) e (Q=(c_2,r_2)), com (c_1\ne c_2), (r_1\ne r_2), e as duas arestas cruzadas ((r_2,c_1)) e ((r_1,c_2)) presentes.

Seja (P') o conjunto de caminhos simples de comprimento três entre (c_1,r_1) cujos vértices internos não são (r_2,c_2). Defina (Q') analogamente, excluindo (r_1,c_1). Isso garante que nenhum vértice interno de um caminho coincide com um extremo do outro.

Cada caminho possui exatamente um vértice interno de cada lado da bipartição. Para cada vértice interno de linha (x), sejam (p_R(x)) e (q_R(x)) as quantidades de caminhos em (P') e (Q') que o utilizam. Defina (p_C(y),q_C(y)) para vértices internos de coluna, e (p_{RC}(x,y),q_{RC}(x,y)) para o par simultâneo de internos.

A quantidade de pares de caminhos internamente disjuntos é:

[
|P'||Q'|
-\sum_x p_R(x)q_R(x)
-\sum_y p_C(y)q_C(y)
+\sum_{x,y}p_{RC}(x,y)q_{RC}(x,y).
]

A última soma recoloca os pares que compartilham simultaneamente o interno de linha e o interno de coluna, removidos duas vezes nas duas somas anteriores. É inclusão-exclusão exata, pois os únicos tipos possíveis de interseção entre os conjuntos de vértices internos são os dois lados da bipartição.

Somando sobre pares não ordenados de pares de extremos, obtém-se o número de decomposições válidas. Pela identidade da etapa CZ.3-E, o total de ciclos simples de comprimento oito é esse valor dividido por quatro.

## Testes

Foi criado `tests/test_stage583cz3f_endpoint_aggregation.py`. Para cada grafo pequeno, a implementação agregada é comparada com uma enumeração explícita independente de pares de caminhos, verificando todas as condições de extremos, arestas cruzadas e disjunção dos oito vértices.

- (K_{4,4}) e 1.000 grafos aleatórios (4\times4): 1.001 grafos.
- Total de caminhos simples de comprimento três examinados: 22.649.
- Pares distintos de extremos com ao menos um caminho: 10.721.
- Decomposições válidas acumuladas: 2.236.
- Nenhuma divergência entre agregação e enumeração explícita.

## CI

- Workflow: `49733932159`.
- Job: `153206360148`.
- Resultado: `success`.
- Log registra os 1.001 grafos e a igualdade exata entre os métodos.

## Próxima barreira

O teste ainda constrói explicitamente os caminhos de comprimento três e opera em grafos de apenas (4\times4). Portanto, não demonstra que a agregação é escalável para a fonte 583-CC. O próximo passo é derivar as frequências por extremos e por vértices internos a partir de operações esparsas, evitando materializar os 188.735.227 caminhos. Será necessário controlar a densidade intermediária das multiplicações e medir memória/tempo em componentes representativas antes de executar o grafo completo.

## Limites

Nenhum total global de ciclos de comprimento oito foi calculado nesta etapa. A fórmula de agregação é validada em instâncias pequenas; a viabilidade computacional na instância integral permanece em aberto.
