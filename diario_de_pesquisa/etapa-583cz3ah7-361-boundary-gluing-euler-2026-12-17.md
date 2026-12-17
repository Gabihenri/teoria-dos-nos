# Etapa 583-CZ.3-AH.7.361 — colagem genuína por componentes de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Correção de escopo da AH.7.360
A construção da AH.7.360 compara dois mapas ribbon fechados obtidos ao emparelhar quatro darts com darts de um vértice central. É uma comparação válida de mapas fechados e seus gêneros, mas não realiza a identificação de duas superfícies ao longo de seus ciclos de fronteira induzidos. Portanto, não é evidência de que duas colagens genuínas com a mesma parametrização de fronteira possam produzir gêneros distintos.

A distinção é essencial: emparelhar darts livres com darts de um vértice não equivale a colar círculos de fronteira de superfícies.

## Teorema — aditividade do gênero para uma colagem
Sejam (S_1,S_2) superfícies orientáveis, conexas, de gêneros (g_1,g_2), cada uma com ao menos uma componente de fronteira. Colando uma componente circular de (partial S_1) a uma componente circular de (partial S_2), por homeomorfismo que reverte a orientação de fronteira, obtém-se uma superfície conexa (S) com
[
chi(S)=chi(S_1)+chi(S_2),
qquad b(S)=b_1+b_2-2.
]
Como (chi(S_i)=2-2g_i-b_i), segue
[
2-2g(S)-(b_1+b_2-2)
=(2-2g_1-b_1)+(2-2g_2-b_2),
]
logo
[
oxed{g(S)=g_1+g_2.}
]
A aditividade decorre de (chi(S^1)=0). A hipótese de colar exatamente uma componente de cada superfície garante conectividade.

## Verificação computacional
O script verifica as fórmulas em 400 combinações (0\leq g_1,g_2\leq4), (1\leq b_1,b_2\leq4), além de testes de domínio e casos específicos. A enumeração é uma checagem de implementação; a prova é o argumento de característica de Euler acima.

## Consequência para a investigação
Para superfícies conexas coladas por uma única fronteira circular, o gênero total não depende da parametrização particular da colagem nem das rotações internas do grafo desenhado nelas: é a soma dos gêneros dos dois lados. A informação combinatória interna ainda importa para a classe de mapas/diagramas resultante, mas não altera essa fórmula topológica.

Próximo problema legítimo: formalizar patches como mapas ribbon com fronteiras genuínas e estudar a reconstrução do mapa colado, separando:
1. gênero da superfície resultante;
2. mapa ribbon imerso nela;
3. estrutura de cruzamentos e continuidade das cordas do diagrama.

## Arquivos
- `scripts/verify_stage583cz3ah7_361_boundary_gluing_euler.py`
- `scripts/tests/test_stage583cz3ah7_361_boundary_gluing_euler.py`
- `.github/workflows/verify-stage583cz3ah7-361.yml`

**Estado inicial:** aguardando CI.
