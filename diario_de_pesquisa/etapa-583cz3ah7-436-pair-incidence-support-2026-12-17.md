# Etapa 583-CZ.3-AH.7.436 — suporte de incidência dos pares com resíduos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Os oito pares de arestas com resíduos escalares não nulos, identificados em AH.7.435, formam uma região combinatória conectada ou vários blocos? Quais arestas concentram maior incidência?

## Método

Construir um grafo de suporte cuja vértice é cada aresta distinta que aparece nos oito pares e cuja ligação representa um par com resíduo não nulo. Contabilizar incidências por aresta, distinguir árvore/corda em relação à árvore AH.421 e determinar componentes conexas.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_436_pair_incidence_support.py`
- Testes: `scripts/tests/test_stage583cz3ah7_436_pair_incidence_support.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-436.yml`

## Estado

Implementação publicada; aguardando CI. Resultados calculados não serão homologados até a conclusão do workflow e dos dois testes.

## Escopo

O grafo de suporte é uma construção combinatória derivada dos oito pares AH.7.435. A classificação árvore/corda e todas as distâncias são relativas à árvore-base AH.421. Não se afirma causalidade, invariância topológica ou generalização para outros grafos.
