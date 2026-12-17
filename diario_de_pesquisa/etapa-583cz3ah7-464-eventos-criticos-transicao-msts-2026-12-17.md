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

## Relação com AH.463

A AH.463 fornece os intervalos abertos em que a família de MSTs permanece igual à família-base. A AH.464 investiga as fronteiras desses intervalos, identificando as árvores concorrentes que empatam exatamente nos limites.

## Limites epistemológicos

Os eventos são transições da hierarquia de árvores geradoras mínimas do grafo ponderado auxiliar. Não são mudanças topológicas de nós ou enlaces e não constituem invariantes topológicos.

## Homologação

Pendente de cálculo integral e testes CI.
