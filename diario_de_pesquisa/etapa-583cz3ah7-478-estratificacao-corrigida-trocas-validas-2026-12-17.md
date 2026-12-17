# Etapa 583-CZ.3-AH.7.478 — estratificação corrigida das trocas válidas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Objetivo

Refazer a estratificação por aresta retida, retirada, inserida e pela incidência dos extremos, restringindo a enumeração a (T-f+g) que efetivamente são árvores geradoras.

## Critério de validade

Para cada (T,e,f), seleciona-se a orientação em que (e) liga (U) a (B), (f) liga (U) a (W), e (g) liga (W) a (B). Assim (g) cruza o corte fundamental de (f) em (T), e (T-f+g) é árvore. A condição foi auditada independentemente na AH.477.

## Cálculo

Para cada troca válida, o verificador compara a variação direta dos coeficientes de corte com:
[
Delta m=|E(W,B)|-|E(U,W)|.
]
Agrega os resultados por cada papel de aresta, por tripla ordenada ((e,f,g)) e pela assinatura de incidência
[
(|e\cap f|,|e\cap g|,|f\cap g|,|V(e)\cup V(f)\cup V(g)|).
]

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_478_valid_exchange_stratification.py`
- Testes: `scripts/tests/test_stage583cz3ah7_478_valid_exchange_stratification.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-478.yml`

## Estado

Pendente de cálculo, artefato, testes e CI verde. Os perfis AH.473/AH.474 históricos não são substituídos até que esta estratificação corrigida seja homologada.
