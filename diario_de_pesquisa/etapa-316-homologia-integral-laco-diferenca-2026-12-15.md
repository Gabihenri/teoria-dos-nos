# Etapa 316 — Homologia integral do laço de diferença — 15/12/2026

## Objetivo

Determinar a estrutura integral de (H_1) do núcleo compacto semissimplicial e decidir se o ciclo diferença entre os caminhos da Etapa 314 é uma fronteira integral.

## Método

A 1-esqueleto do núcleo é conexa. Escolhe-se uma árvore geradora com 127 arestas entre os 128 vértices. A projeção de um 1-ciclo para as coordenadas das 673 arestas fora da árvore identifica integralmente
[
\ker d_1\cong\mathbb Z^{673}.
]
As colunas de (d_2), projetadas nessas coordenadas, geram a rede de fronteiras. Calcula-se a forma normal de Smith sobre (mathbb Z).

Para testar o ciclo (c=p_d-p_a), compara-se a forma normal de Smith da matriz projetada (A) com a da matriz aumentada ([A\mid c]). Como a rede original está contida na rede aumentada e ambas têm o mesmo posto, a igualdade de todos os fatores invariantes implica igualdade das redes; logo (c\in\operatorname{im}d_2).

## Resultado computacional

- Grupos de cadeias: ((128,800,1248,576)).
- Árvore geradora: 127 arestas.
- Posto da rede de ciclos: 673.
- Matriz projetada de (d_2): (673\times1248).
- Posto de (d_2) projetado: 670.
- Fatores invariantes não unitários: nenhum.
- Posto livre de (H_1): (673-670=3).
- Torção em (H_1): nenhuma.
- Forma normal de Smith não muda ao acrescentar o ciclo diferença.
- O ciclo diferença é uma fronteira integral.

Portanto,
[
H_1(M;\mathbb Z)\cong\mathbb Z^3,
\qquad [p_d-p_a]=0.
]

## Interpretação matemática

A diferença dos dois caminhos da Etapa 314 é nula em homologia integral do núcleo compacto. Isso é mais forte que o pareamento zero com o cociclo particular da Etapa 279: a classe completa em (H_1) foi testada.

**Não se conclui que o laço seja nulo-homotópico.** O homomorfismo de abelianização (pi_1\to H_1) pode ter núcleo não trivial. A decisão sobre trivialidade em (pi_1) exige uma redução não abeliana usando os relatores da apresentação, ou uma prova geométrica de preenchimento/contração.

A identificação marcada da *knot-strand cusp* com um meridiano específico (m_i) de Wirtinger permanece pendente.

## Certificado e CI

Certificado: `certificados/borromean_stage316_integral_H1_difference_loop.json`.

Verificador: `scripts/borromean_semisimplicial_dual_path_integral_homology.py`.

Workflow: [49479520483 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49479520483). O log confirma a execução do verificador, (H_1\cong\mathbb Z^3), ausência de torção e classe do ciclo diferença igual a zero.

## Conclusão e classificação

**Demonstrado computacionalmente com aritmética integral exata no modelo:** (H_1(M;\mathbb Z)\cong\mathbb Z^3) e o ciclo diferença da Etapa 314 representa zero em (H_1).

**Ainda não demonstrado:** trivialidade do laço em (pi_1), identificação marcada com geradores de Wirtinger, e equivalência geométrica marcada entre o modelo e o diagrama de referência.

## Próxima etapa

Etapa 317: obter uma cadeia 2-dimensional explícita (C\in C_2(M;\mathbb Z)) com (\partial C=p_d-p_a), ou, em paralelo, estudar a palavra da Etapa 314 no grupo não abeliano por transformações de Tietze e reduções certificadas. A cadeia explícita dará um certificado geométrico auditável da nulidade homológica; não substituirá a prova de nulidade homotópica.
