# Etapa 583-CZ.3-AH.7.464 — eventos críticos de transição da família de MSTs

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Nos limites dos intervalos de estabilidade da AH.463, quais árvores geradoras entram na família minimizante e como a família muda ao atravessar cada ponto crítico?

## Método

Para cada aresta perturbada, o verificador enumera todas as árvores geradoras e calcula exatamente o custo primário
[
C_\delta(T)=C_0(T)+\delta\,\mathbf 1_{\{e\in T\}}.
]
Nos pontos críticos racionais exatos, compara a família completa de minimizadores com as famílias nos dois lados do evento. Nesta instância de pesos inteiros, os pontos críticos são inteiros; amostras racionais a distância (1/2) ficam nos intervalos abertos adjacentes. A família no ponto crítico deve conter as famílias minimizantes dos dois lados.

O artefato registra famílias completas, contagens, custo primário, escores secundários no evento e se o peso da aresta perturbada chega a zero.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_464_mst_critical_transition_events.py`
- Testes: `scripts/tests/test_stage583cz3ah7_464_mst_critical_transition_events.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-464.yml`

## Resultado do cálculo (provisório até os testes CI)

O cálculo exato foi concluído e o artefato foi publicado. Foram identificados **18 eventos críticos**, um para cada aresta. Os incrementos críticos e as cardinalidades das famílias minimizantes à esquerda / no ponto / à direita são:

| Aresta | `delta*` | Esquerda | No evento | Direita |
|---|---:|---:|---:|---:|
| (0,1) | 0 | 1 | 2 | 1 |
| (0,2) | 1 | 2 | 5 | 3 |
| (0,4) | -1 | 2 | 4 | 2 |
| (0,6) | -2 | 6 | 8 | 2 |
| (1,3) | 1 | 2 | 3 | 1 |
| (1,5) | -4 | 3 | 5 | 2 |
| (1,6) | -4 | 1 | 3 | 2 |
| (2,3) | 0 | 1 | 2 | 1 |
| (2,4) | 2 | 2 | 4 | 2 |
| (2,7) | 2 | 2 | 6 | 4 |
| (3,5) | -2 | 3 | 5 | 2 |
| (3,7) | -2 | 1 | 3 | 2 |
| (4,5) | 2 | 2 | 6 | 4 |
| (4,6) | -4 | 4 | 6 | 2 |
| (4,7) | -2 | 2 | 4 | 2 |
| (5,6) | -4 | 2 | 4 | 2 |
| (5,7) | -2 | 2 | 4 | 2 |
| (6,7) | 2 | 2 | 4 | 2 |

Em todos os eventos, a família minimizante no ponto crítico é a união das famílias minimizantes dos dois lados. Os 18 eventos ocorrem com peso perturbado ainda positivo; nenhum coincide com a fronteira de peso zero.

**Leitura:** as cardinalidades podem aumentar substancialmente no empate (por exemplo, 6 → 8 → 2 para a aresta (0,6)). Isso é degenerescência da otimização combinatória no ponto crítico, não uma degenerescência topológica de nó/enlace.

## Relação com AH.463

A AH.463 fornece os intervalos abertos em que a família de MSTs permanece igual à família-base. A AH.464 investiga as fronteiras desses intervalos, identificando as árvores concorrentes que empatam exatamente nos limites.

## Limites epistemológicos

Os eventos são transições da hierarquia de árvores geradoras mínimas do grafo ponderado auxiliar. Não são mudanças topológicas de nós ou enlaces e não constituem invariantes topológicos.

## Homologação

**Homologada** na CI `50106886483`: cálculo integral, publicação do artefato e testes unitários aprovados.
