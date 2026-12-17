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

## Resultado do artefato AH.466

A enumeração exata encontrou **2 transições secundárias** em toda a instância, distribuídas por apenas duas das 18 arestas. As demais 16 arestas não apresentam mudança do minimizador secundário dentro de nenhum dos dois lados da transição primária.

| Aresta perturbada | Transição primária | Evento secundário | Escores ativos antes → depois | Mínimo no empate |
|---|---:|---:|---:|---:|
| (1,5) | `-4` | `-6` | (148+5\delta\to142+4\delta) | (118) |
| (4,6) | `-4` | (-17/3) | (148+7\delta\to131+4\delta) | (325/3) |

Os dois eventos ocorrem no lado esquerdo da transição primária, onde as MSTs minimizantes contêm a aresta perturbada. Em cada evento, há uma árvore minimizadora imediatamente antes, uma imediatamente depois e exatamente duas no empate. A inclinação cai de 5 para 4 no primeiro evento e de 7 para 4 no segundo, em concordância com o lema de monotonicidade das inclinações.

No lado direito, para as duas arestas, o envelope secundário é representado pela reta (124+\delta) em todo o intervalo ((-4,\infty)). Na instância inteira, não surgiram outros vértices do envelope secundário.

O domínio de positividade foi respeitado: para ((1,5)), o lado esquerdo é ((-7,-4)); para ((4,6)), é ((-6,-4)). Assim, os dois eventos secundários pertencem a domínios de peso positivo.

**Interpretação:** a camada primária tem uma única transição por aresta, mas a camada secundária pode ter transições adicionais antes dela. Nesta instância, isso ocorre somente para duas arestas e uma vez em cada caso. Resultado combinatório do grafo auxiliar, sem implicação topológica.

**Estado:** cálculo e artefato concluídos; homologação aguardando o encerramento dos testes da CI `50107687109`.

## Diagnóstico das execuções CI

A primeira execução falhou em uma asserção que exigia desigualdade estrita na fronteira do intervalo aberto. A asserção foi corrigida para permitir que a fronteira coincida com o ponto crítico, sem incluir o extremo no intervalo.

Na execução seguinte, o cálculo e o artefato passaram, mas o comando de descoberta do `unittest` falhou antes de carregar os testes (`AttributeError: module '__main__' has no attribute 'scripts'`). O workflow foi alterado para executar diretamente o arquivo de testes, cujo bloco `unittest.main()` é explícito. A homologação depende de uma execução nova com esse comando corrigido.

## O que será medido

Para cada aresta:
1. valor crítico da transição primária;
2. intervalo aberto de cada lado em que a família primária é fixa;
3. pontos críticos racionais do envelope secundário;
4. árvores minimizadoras à esquerda, no empate e à direita de cada evento secundário;
5. multiplicidade do mínimo secundário no ponto de transição primária.

## Limites epistemológicos

O resultado é uma análise lexicográfica de árvores geradoras no grafo auxiliar. Não implica transformação de nós/enlaces, equivalência topológica, nem constitui invariante topológico.

## Homologação CI

**Homologada** na CI `50110522858`. O cálculo exato do envelope secundário, o artefato e os três testes unitários passaram. Permanecem confirmados os dois eventos secundários: ((1,5)) em (delta=-6) e ((4,6)) em (delta=-17/3).

## Homologação

**Homologada** na CI `50110522858`.
