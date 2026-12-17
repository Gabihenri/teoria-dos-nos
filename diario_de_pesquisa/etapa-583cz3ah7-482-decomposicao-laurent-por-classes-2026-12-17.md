# Etapa 583-CZ.3-AH.7.482 — decomposição da reciprocidade por classes

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A reciprocidade global (P(z)=P(z^{-1})) pode ser decomposta nas classes de incidência identificadas na AH.478?

## Método

Para cada assinatura ((a,b,c,u)), construir seu polinômio de Laurent (P_{a,b,c,u}(z)) a partir do histograma de variações. Comparar com a classe reversa ((b,a,c,u)), verificar reflexão exata dos coeficientes e somar as oito contribuições para recuperar o histograma global.

## Predição teórica

A involução AH.479 implica
[
P_{b,a,c,u}(z)=P_{a,b,c,u}(z^{-1}).
]
Nas classes auto-reversas, cada polinômio é recíproco por si. Nas classes não auto-reversas, a reciprocidade ocorre no par. A soma das oito classes deve recuperar exatamente (P(z)) da AH.481.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_482_classwise_laurent_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_482_classwise_laurent_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-482.yml`

## Estado

Pendente de execução integral, artefato e CI verde. A predição decorre formalmente da involução, mas a decomposição numérica por classe ainda será auditada.
