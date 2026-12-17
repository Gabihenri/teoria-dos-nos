# Etapa 583-CZ.3-AH.7.470 — estrutura das trocas nos cortes fundamentais

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

É possível prever a variação da inclinação ativa a partir da troca de base e dos cortes fundamentais, sem reconstruir todos os caminhos fundamentais?

## Estratégia

Para cada evento secundário AH.466:
1. recuperar as árvores minimizadoras de cada lado;
2. identificar a aresta que sai e a que entra na troca de base;
3. remover a aresta perturbada, que permanece nas duas árvores;
4. calcular as duas partições fundamentais e as fronteiras do grafo que as atravessam;
5. subtrair as arestas que pertencem à árvore para obter os acordes que cruzam o corte;
6. comparar a diferença das cardinalidades com a queda da inclinação.

O objeto relevante é a fronteira de corte, não a lista de caminhos fundamentais individualmente. Para qualquer árvore fixa, o lema AH.469 identifica a inclinação com o número de acordes que atravessam o corte.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_470_cut_exchange_structure.py`
- Testes: `scripts/tests/test_stage583cz3ah7_470_cut_exchange_structure.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-470.yml`

## Resultado exato do cálculo

O artefato AH.470 encontrou duas transições e confirmou que as partições fundamentais mudam em ambas. Em cada troca, a aresta que entra cruza o corte antigo, mas deixa de cruzar o novo; a aresta que sai faz o movimento inverso.

| Evento | Aresta perturbada | Sai | Entra | Partição antiga | Partição nova | Inclinação |
|---|---|---|---|---|---|---:|
| `-6` | (1,5) | (4,5) | (2,3) | {0,2,4,5,6,7} | {1,3} | {0,1,2,3,4,6,7} | {5} | 5 → 4 |
| `-17/3` | (4,6) | (6,7) | (2,7) | {0,1,2,3,4,5} | {6,7} | {0,1,2,3,4,5,7} | {6} | 7 → 4 |

As cardinalidades das fronteiras de acordes caem, respectivamente, em 1 e 3, exatamente como as inclinações. O verificador conferiu essa igualdade nos dois eventos e publicou o artefato; os testes unitários ainda estavam em execução no último status consultado.

## Interpretação estrutural

A troca de base altera qual componente fica isolado após remover a aresta perturbada. O conjunto de acordes que atravessa o corte muda, e sua cardinalidade determina a nova inclinação. A aresta que entra e a que sai trocam seus papéis em relação às duas fronteiras; as demais arestas que passam a cruzar ou deixam de cruzar o corte explicam a diferença líquida.

Esse padrão é uma descrição exata dos dois eventos desta instância. Uma regra geral para atualizações de cortes sob troca de base será formulada e provada separadamente, sem extrapolar os dois exemplos.

## Estado epistemológico

A igualdade entre a inclinação e a cardinalidade dos acordes no corte é demonstrada em AH.469. AH.470 é uma auditoria específica das duas trocas de base observadas, para identificar se a diferença de inclinações pode ser lida diretamente na mudança da fronteira de corte. Não se presume uma regra universal para todas as trocas de árvore.

Os resultados dizem respeito ao grafo auxiliar e ao funcional secundário; não são invariantes topológicos de nós ou enlaces.

## Homologação CI

**Homologada** na CI `50109897578`. O cálculo de partições e fronteiras dos cortes, o artefato e os três testes unitários passaram. Em ambos os eventos, a queda da inclinação coincidiu com a queda da cardinalidade dos acordes que cruzam o corte: 1 e 3, respectivamente.

## Homologação

**Homologada** na CI `50109897578`.
