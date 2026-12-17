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


## Resultado e homologação

**Homologada** na CI `50115920868`: 8.712 árvores geradoras, 828.696 trocas válidas, 4.560 triplas ordenadas distintas e **8 padrões** de incidência (em vez dos nove do censo misto AH.474). As 18 arestas aparecem nos três papéis: retida, retirada e inserida. O histograma global reproduz exatamente a AH.476: 358.072 variações positivas, 358.072 negativas e 112.552 nulas, com simetria exata em torno de zero. A identidade de fronteira bruta foi confirmada em todas as trocas válidas. Artefato `ah478-valid-exchange-stratification` publicado e testes aprovados.

### Padrões de incidência corrigidos

| ((|e\cap f|,|e\cap g|,|f\cap g|,|V(e)\cup V(f)\cup V(g)|)) | Trocas | Sinal dominante | Soma assinada |
|---|---:|---|---:|
| (0,0,0,6) | 50.352 | equilibrado | 0 |
| (0,0,1,5) | 112.728 | equilibrado | 0 |
| (0,1,0,5) | 112.728 | negativo | -307.104 |
| (0,1,1,4) | 124.248 | negativo | -251.336 |
| (1,0,0,5) | 112.728 | positivo | +307.104 |
| (1,0,1,4) | 124.248 | positivo | +251.336 |
| (1,1,0,4) | 124.248 | equilibrado | 0 |
| (1,1,1,3) | 67.416 | equilibrado | 0 |

As duas classes com assinaturas ((0,1,0,5)) e ((1,0,0,5)), bem como ((0,1,1,4)) e ((1,0,1,4)), apresentam histogramas mutuamente refletidos. A etapa AH.479 investigará a involução de reversão que pode explicar esse padrão.
