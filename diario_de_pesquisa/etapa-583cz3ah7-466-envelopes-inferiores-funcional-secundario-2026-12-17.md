# Etapa 583-CZ.3-AH.7.466 — envelopes inferiores do funcional secundário

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A família de árvores geradoras mínimas (MSTs) muda no máximo uma vez sob perturbação isolada de uma aresta (AH.465). Mas quantas vezes pode mudar o minimizador do funcional secundário dentro de cada lado dessa transição?

## Estrutura matemática

Fixada uma aresta (e), a transição primária divide a reta em dois lados. Em cada lado, a família primária minimizante é fixa: à esquerda, árvores contendo (e); à direita, árvores que não contêm (e) (com a orientação determinada pelo valor crítico).

Para cada árvore (T) dessa família, o funcional secundário tem a forma afim exata
[
Q_T(\delta)=b_T+m_T\delta,
]
em que (b_T) é o escore secundário de base e (m_T) é o coeficiente de sensibilidade da aresta perturbada. Portanto, o mínimo secundário em cada lado é o envelope inferior de um conjunto finito de retas.

Diferentemente do nível primário, o envelope inferior pode ter vários vértices. O verificador enumera interseções racionais entre retas, retém somente as que efetivamente alteram o conjunto de minimizadores e respeita o domínio de positividade (\delta>-w(e)).

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_466_secondary_lower_envelopes.py`
- Testes: `scripts/tests/test_stage583cz3ah7_466_secondary_lower_envelopes.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-466.yml`

## O que será medido

Para cada aresta:
1. valor crítico da transição primária;
2. intervalo aberto de cada lado em que a família primária é fixa;
3. pontos críticos racionais do envelope secundário;
4. árvores minimizadoras à esquerda, no empate e à direita de cada evento secundário;
5. multiplicidade do mínimo secundário no ponto de transição primária.

## Limites epistemológicos

O resultado é uma análise lexicográfica de árvores geradoras no grafo auxiliar. Não implica transformação de nós/enlaces, equivalência topológica, nem constitui invariante topológico.

## Homologação

Pendente de cálculo integral, inspeção do artefato e testes CI.
