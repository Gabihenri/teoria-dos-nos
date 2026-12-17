# Etapa 583-CZ.3-AH.7.480 — cancelamento de observáveis ímpares

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Motivação

A AH.479 demonstrou que a reversão de uma troca válida é uma involução sem pontos fixos e inverte o sinal da variação. O passo seguinte é explicitar a consequência para qualquer observável ímpar da variação, e não apenas para o histograma.

## Resultado teórico

Para qualquer função ímpar \\(\\varphi\\), a soma sobre todas as trocas direcionadas válidas é zero:
[
\sum_{x\in\mathcal X}\varphi(\Delta(x))=0.
]
Em particular, todos os momentos ímpares da distribuição finita de variações se anulam. A prova agrupa as trocas em pares reversos, cujos valores são opostos.

Por classes de incidência, classes auto-reversas têm momentos ímpares nulos individualmente; classes em pares reversos têm momentos que se cancelam duas a duas.

## Artefatos

- Lema: `fundamentals/corolario-cancelamento-observaveis-impares-reversao.md`
- Verificador: `scripts/verify_stage583cz3ah7_480_odd_moment_cancellation.py`
- Testes: `scripts/tests/test_stage583cz3ah7_480_odd_moment_cancellation.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-480.yml`

O verificador audita a simetria global e os momentos ímpares de ordens 1, 3, 5 e 7, além do cancelamento por classe reversa.

## Estado

Pendente de cálculo, artefato, testes e CI verde.
