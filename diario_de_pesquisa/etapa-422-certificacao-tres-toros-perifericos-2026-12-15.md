# Etapa 422 — certificação topológica dos três toros periféricos — 15/12/2026

## Objetivo

A Etapa 421 mostrou que a simetria cíclica da apresentação de Wirtinger transporta um par periférico algébrico a dois pares candidatos, mas não identificou os toros geométricos correspondentes. Antes de tentar construir ciclos periféricos, esta etapa verifica diretamente a topologia dos três links de cúspide da triangulação ideal.

## Método

Partimos da tabela de pareamentos de faces dos oito tetraedros registrada em `scripts/borromean_strand_cusp_link.py`. Reconstituímos:

1. as classes de vértices ideais, usando as aplicações completas induzidas pelos pareamentos;
2. os cantos dos triângulos de link como incidências de extremidade, sem confundir arestas globais não orientadas com vértices do link;
3. as 72 incidências de lados e suas órbitas de pareamento;
4. as orientações dos triângulos, propagando sinais para que lados identificados tenham orientações opostas;
5. os operadores de fronteira \(\partial_1:C_1\to C_0\) e \(\partial_2:C_2\to C_1\).

Verificamos reciprocidade dos pareamentos, conectividade do 1-esqueleto, orientabilidade, característica de Euler e a identidade \(\partial_1\partial_2=0\). As dimensões dos grupos de homologia racional foram calculadas por eliminação exata com frações.

## Resultado

As três cúspides têm os seguintes números celulares:

| Cúspide | V | E | F | \(\chi\) | Betti \((b_0,b_1,b_2)\) |
|---|---:|---:|---:|---:|---|
| 1 | 2 | 6 | 4 | 0 | (1, 2, 1) |
| 2 | 12 | 36 | 24 | 0 | (1, 2, 1) |
| 3 | 2 | 6 | 4 | 0 | (1, 2, 1) |

Para cada link, os pareamentos são recíprocos, o 1-esqueleto é conexo, a orientação global é consistente e \(\partial_1\partial_2=0\). Portanto cada link é uma superfície fechada, conexa e orientável de gênero um; isto é, um toro.

## Execução e CI

O workflow dedicado executou o verificador na execução [49525229444](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49525229444), com job `verify-stage422` concluído em sucesso. Os logs mostram os três resultados esperados: V/E/F iguais a 2/6/4, 12/36/24 e 2/6/4; orientabilidade positiva; Betti (1,2,1) em cada cúspide; e `Stage 422: PASS`. As duas execuções anteriores falharam por uma asserção indevida que exigia três vértices distintos em cada face. A correção passou a preservar as incidências ordenadas e admitir arestas laço e faces degeneradas, conforme necessário.

## Alcance lógico

A classificação topológica dos três links como toros está agora certificada. Isso não fornece automaticamente uma base periférica. Em particular, ainda não construímos ciclos primitivos meridianos e longitudes preferenciais nos links das cúspides 1 e 3, nem caminhos baseados que os comparem com a apresentação de Wirtinger. A Etapa 421 fornece apenas candidatos algébricos para esses pares.

## Arquivos

- Verificador: `scripts/borromean_stage422_all_cusp_tori.py`.
- Certificado: `certificados/borromean_stage422_all_cusp_tori.json`.
- Workflow: `.github/workflows/borromean-stage422.yml`.
- Fonte da tabela de pareamentos: `scripts/borromean_strand_cusp_link.py`.

**Classificação:** certificação combinatória finita de que os três links de cúspide são toros, com tratamento explícito das células degeneradas e cálculo exato dos grupos de homologia racional. CI dedicada aprovada na execução 49525229444. A construção das marcações periféricas geométricas dos três componentes permanece em aberto.
