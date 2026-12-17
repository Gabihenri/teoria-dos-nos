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

## Validação e correção do teste

O cálculo integral executou com sucesso e retornou:
- 8 pares distintos e 7 arestas de suporte;
- incidências: (0,1)=3; (0,2)=4; (0,4)=1; (1,3)=3; (2,3)=3; (4,5)=1; (5,7)=1;
- 11 incidências de arestas da árvore AH.421 e 5 de cordas;
- componentes com 5 e 2 vértices; grau máximo 4.

As duas primeiras execuções do workflow falharam apenas no primeiro teste sintético. A fixture tinha três pares, mas suas arestas distintas eram cinco, e a topologia era uma componente de tamanho 3 e outra de tamanho 2 — não seis vértices em três componentes de tamanho 2. Corrigi as duas expectativas no commit `e98c57f`. O segundo teste sintético já passara. A execução corrigida está pendente; não homologar até CI verde.

## Estado

Verificador aprovado na etapa de cálculo, mas homologação global pendente da repetição dos testes com a fixture corrigida.

## Escopo

O grafo de suporte é uma construção combinatória derivada dos oito pares AH.7.435. A classificação árvore/corda e todas as distâncias são relativas à árvore-base AH.421. Não se afirma causalidade, invariância topológica ou generalização para outros grafos.
