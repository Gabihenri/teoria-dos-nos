# AH.7.715 — projeção comum na junção dos blocos monotônicos

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.714 decompôs o arco em dois blocos: segmentos 1–2 e segmentos 3–5. Esta etapa verifica se existe uma direção linear comum que seja estritamente crescente nos dois segmentos adjacentes à junção (p_2). Isso fornece uma única carta de projeção local atravessando o vértice de junção.

## Certificado racional

Os vetores dos segmentos adjacentes são:
[
d_2=p_2-p_1=(2,-2,0),qquad
d_3=p_3-p_2=(-2,0,-1).
]

Escolha a direção racional:
[
w=(0,-1,-1).
]

Então:
[
wcdot d_2=2>0,qquad
wcdot d_3=1>0.
]

Logo, a coordenada linear (xmapsto wcdot x) é estritamente crescente nos dois segmentos que se encontram em (p_2). Como ambos compartilham esse vértice e a coordenada cresce em cada lado no sentido orientado do arco, a união desses dois segmentos é localmente um gráfico sobre a mesma coordenada projetada, com uma função PL definida em um intervalo que atravessa a junção.

## Implementação

Criados:
- `scripts/verify_monotone_block_transition.py`
- `scripts/tests/test_monotone_block_transition.py`

A função `audit_transition_projection` verifica com aritmética racional:
- segmentos consecutivos;
- índices válidos;
- direção não nula;
- produtos escalares estritamente positivos nos dois segmentos adjacentes.

O workflow foi atualizado para executar os testes em push e pull request.

## Interpretação

A AH.715 elimina uma possível dificuldade local na colagem dos dois blocos: não é necessário trocar de coordenada de projeção exatamente no vértice (p_2). Existe uma carta linear comum nos dois segmentos adjacentes.

## Limites

O certificado é local e cobre apenas os segmentos 2 e 3. Não demonstra que a mesma carta controle vizinhanças tridimensionais dos blocos, não constrói um homeomorfismo de uma bola comum, não fixa a fronteira externa e não prova isotopia ambiente. A monotonicidade em uma coordenada comum no vértice não resolve possíveis interações com o restante do arco ou com o complemento espacial. G2 permanece aberta.

## CI

Pendente de execução e inspeção dos logs.
