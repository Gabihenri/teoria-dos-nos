# Etapa 583-CZ.3-AH.7.476 — redução a contagens brutas de fronteira

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A decomposição assinada AH.475 pode ser expressa diretamente por números de arestas do grafo, sem enumerar separadamente os acordes comuns?

## Enunciado proposto

Considere a troca (T'=T-f+g), mantendo (e) na árvore. Após remover (e) e (f), nomeie os componentes (U,W,B) de modo que:
- (e) liga (U) a (B);
- (f) liga (U) a (W);
- (g) liga (W) a (B).

Denote por (E(X,Y)) o conjunto de arestas do grafo auxiliar com uma ponta em (X) e outra em (Y). A identidade AH.475 implica:
[
Delta m=(|E(W,B)|-1)-(|E(U,W)|-1)
=oxed{|E(W,B)|-|E(U,W)|}.
]

A subtração de uma unidade em cada termo decorre das arestas trocadas: (g) é o acorde antigo W-B e (f) é o acorde novo U-W. As demais arestas da árvore não atravessam esses pares de componentes.

## Consequência estrutural

O sinal é determinado pela comparação entre duas fronteiras bipartidas do grafo auxiliar:
- positivo se a fronteira W-B tem mais arestas que U-W;
- nulo se têm a mesma cardinalidade;
- negativo se U-W tem mais arestas que W-B.

Isso remove a necessidade de filtrar explicitamente o conjunto de acordes comuns. Ainda é necessário conhecer a partição induzida pela árvore e as duas contagens de fronteira.

## Auditoria

O verificador AH.476 reconta as arestas brutas entre W-B e U-W em cada testemunha, confirma a configuração das arestas da árvore e compara a diferença com a variação observada do funcional secundário.

- Verificador: `scripts/verify_stage583cz3ah7_476_raw_boundary_sensitivity.py`
- Testes: `scripts/tests/test_stage583cz3ah7_476_raw_boundary_sensitivity.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-476.yml`

## Limites epistemológicos

A afirmação é combinatória, condicionada à troca e à rotulagem dos três componentes. Não é invariante topológico de nó ou enlace. O censo e os testes precisam passar antes da homologação.

## Homologação

Pendente de cálculo, artefato, testes e CI verde.


## Correção após a primeira CI

A primeira execução revelou que o teste ainda esperava as 1.860.912 configurações históricas, embora o verificador já selecionasse apenas as trocas conectadas. O teste foi corrigido para o censo de **828.696 trocas válidas**, com histograma simétrico entre valores positivos e negativos e 112.552 casos nulos. O verificador agora também checa explicitamente que cada (T-f+g) tem ( |V|-1 ) arestas e é conexo. A nova execução da CI está pendente.


## Resultado preliminar validado pela AH.477

A auditoria independente AH.477 confirmou que o subconjunto de trocas efetivamente conectadas contém 828.696 testemunhas, com histograma simétrico: para cada (k=1,\ldots,8), as frequências de (+k) e (-k) coincidem; há 112.552 casos nulos. A AH.476 corrigida verifica explicitamente a conectividade de cada (T-f+g) e espera esse censo. A CI corrigida AH.476 ainda está pendente.


## Homologação AH.476

**Homologada** na CI `50115419896`: 828.696 trocas conectadas verificadas, 55 perfis distintos de fronteiras brutas, máximos de 9 arestas em cada par de componentes, 358.072 variações positivas, 358.072 negativas e 112.552 nulas. O histograma é exatamente simétrico: para cada (k=1,\ldots,8), as frequências de (+k) e (-k) são iguais. A identidade (Delta m=|E(W,B)|-|E(U,W)|) foi confirmada em todas as trocas válidas, com 828.696 verificações do critério de corte fundamental. Artefato `ah476-raw-boundary-sensitivity` publicado e testes unitários aprovados.
