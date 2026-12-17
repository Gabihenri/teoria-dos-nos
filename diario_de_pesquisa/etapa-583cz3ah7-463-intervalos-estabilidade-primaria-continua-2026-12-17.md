# Etapa 583-CZ.3-AH.7.463 — intervalos exatos de estabilidade primária contínua

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Para cada aresta do grafo ponderado auxiliar, qual é o intervalo real de perturbações isoladas em que a família completa de árvores geradoras mínimas permanece exatamente a família de base?

## Método matemático

Para cada árvore geradora (T), o custo primário após perturbar a aresta (e) por (delta) é
[
C_delta(T)=C_0(T)+delta,mathbf 1_{{ein T}}.
]
Se todas as árvores de base mínimas têm o mesmo indicador (sin{0,1}) para a aresta (e), a família permanece exatamente mínima enquanto, para toda árvore não mínima (T),
[
(C_0(T)-C_{min})+delta(mathbf 1_{{ein T}}-s)>0.
]
A interseção dessas desigualdades lineares fornece um intervalo aberto exato. Se a família mínima de base contém árvores com e sem (e), qualquer (delta
e0) separa seus custos e o conjunto completo de MSTs só é preservado em (delta=0).

Quando (e) está ausente de todas as MSTs de base, a estabilidade primária combinada com (w(e)+delta>0) implica também resposta secundária aditiva (Q_{min}(delta)=Q_{min}(0)+delta), pela AH.461.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_463_continuous_mst_stability_intervals.py`
- Testes: `scripts/tests/test_stage583cz3ah7_463_continuous_mst_stability_intervals.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-463.yml`

O verificador enumera todas as árvores geradoras e calcula os limites críticos diretamente dos gaps primários exatos. Os limites são racionais/integer-valued para esta instância; não são estimativas numéricas.

## Resultado computacional exato

**Homologada** na CI `50106461400`: enumeração, artefato JSON e testes unitários aprovados.

A família-base tem custo primário 15, duas MSTs e mínimo secundário 124. As 18 arestas se dividem conforme a presença na família-base:

### Arestas ausentes de todas as MSTs de base

Para essas dez arestas, a família completa permanece estável em um semieixo aberto, e o mínimo secundário satisfaz (Q_{\min}(\delta)=124+\delta):

| Aresta | Intervalo real de estabilidade |
|---|---:|
| (0,4) | \((-1,\infty)\) |
| (0,6) | \((-2,\infty)\) |
| (1,5) | \((-4,\infty)\) |
| (1,6) | \((-4,\infty)\) |
| (3,5) | \((-2,\infty)\) |
| (3,7) | \((-2,\infty)\) |
| (4,6) | \((-4,\infty)\) |
| (4,7) | \((-2,\infty)\) |
| (5,6) | \((-4,\infty)\) |
| (5,7) | \((-2,\infty)\) |

Os limites inferiores são abertos porque, no ponto crítico, ao menos uma árvore concorrente empata com a família de base.

### Arestas presentes em todas as MSTs de base

| Aresta | Intervalo real de estabilidade |
|---|---:|
| (0,2) | \(( -\infty,1)\) |
| (1,3) | \(( -\infty,1)\) |
| (2,4) | \(( -\infty,2)\) |
| (2,7) | \(( -\infty,2)\) |
| (4,5) | \(( -\infty,2)\) |
| (6,7) | \(( -\infty,2)\) |

A condição adicional de peso positivo corta esses intervalos pela esquerda em (-w(e)), sem alterar os limites superiores indicados.

### Arestas com presença mista na família-base

As arestas `(0,1)` e `(2,3)` aparecem em uma MST de base e faltam na outra. Qualquer perturbação não nula separa os custos primários das duas árvores; portanto, a família completa de base é preservada somente em `delta = 0`.

### Distinção importante

As dez arestas ausentes de todas as MSTs têm o mesmo comportamento para o **mínimo secundário** enquanto a família primária permanece estável. Isso não contradiz AH.462: ali, o critério mais forte exige que **todos** os escores secundários das MSTs sofram o mesmo deslocamento e que cada coeficiente seja 1. Só quatro arestas satisfazem esse critério forte em todo o domínio discreto.

## Relação com AH.460–461

A AH.460 verificou as quatro arestas excepcionais em seis perturbações inteiras. A AH.463 busca determinar o intervalo real completo em que a mesma família de MSTs permanece estável e, portanto, em que vale a lei aditiva secundária.

## Limites

O resultado é uma propriedade de estabilidade de uma otimização combinatória em um grafo ponderado auxiliar. Não demonstra equivalência de nós/enlaces nem produz um invariante topológico.

## Homologação

**Homologada** na CI `50106461400`.
