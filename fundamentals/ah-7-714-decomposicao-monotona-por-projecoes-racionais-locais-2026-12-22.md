# AH.7.714 — decomposição do arco R1 em blocos monotônicos por projeções racionais locais

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.713 provou que não existe uma única direção linear que torne os cinco segmentos do arco final estritamente crescentes. Esta etapa verifica uma alternativa: uma partição consecutiva em blocos, cada qual com sua própria direção racional.

## Dados

Para o arco final da AH.683,
[
egin{aligned}
p_0&=(-1/2,3/2,0),&p_1&=(0,2,1),\
p_2&=(2,0,1),&p_3&=(0,0,0),\
p_4&=(2,2,-1),&p_5&=(5/2,1,2),
end{aligned}
]
os vetores dos segmentos são (d_i=p_i-p_{i-1}).

## Certificado

A partição em dois blocos consecutivos é:
[
B_1={d_1,d_2},qquad B_2={d_3,d_4,d_5}.
]

Para o primeiro bloco, escolha (w_1=(2,0,1)). Os produtos escalares são:
[
w_1cdot d_1=2,qquad w_1cdot d_2=1.
]

Para o segundo bloco, escolha (w_2=(-1,2,1)). Os produtos escalares são:
[
w_2cdot d_3=1/2,quad
w_2cdot d_4=5/2,quad
w_2cdot d_5=1/2.
]

Todos são estritamente positivos. Logo, cada bloco é estritamente monótono na direção declarada. Os blocos cobrem os cinco segmentos sem lacunas nem sobreposições e encontram-se no vértice (p_2).

## Implementação

Criados:
- `scripts/verify_piecewise_monotone_polygonal_arc.py`
- `scripts/tests/test_piecewise_monotone_polygonal_arc.py`

A função `audit_piecewise_monotone_arc` usa aritmética racional exata e verifica:
- direções não nulas;
- produtos escalares estritamente positivos em todos os segmentos do bloco;
- partição consecutiva sem lacunas nem sobreposições;
- cobertura integral do arco.

Três testes verificam o certificado positivo, direção incorreta e partição com lacuna. Workflow atualizado para executar os testes em push e pull request.

## Interpretação

A decomposição elimina a obstrução da AH.713 **localmente**, usando duas direções diferentes. Em cada bloco, a coordenada projetada é estritamente crescente; portanto, cada subarco é um gráfico sobre a sua projeção nessa direção.

## Limites

A monotonicidade local não constrói automaticamente um homeomorfismo da mesma 3-bola que fixe sua fronteira. Os dois gráficos podem ter projeções em direções diferentes, e a colagem no vértice (p_2) não fornece, por si só, controle do complemento espacial. A etapa não certifica uma triangulação geométrica embutida do join, não prova isotopia ambiente e não reabre a fixture inválida da AH.707 como realização válida. G2 permanece aberta.

## CI

Pendente de execução e inspeção dos logs.
