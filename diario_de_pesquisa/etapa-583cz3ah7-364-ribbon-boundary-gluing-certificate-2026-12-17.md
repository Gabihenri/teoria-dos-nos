# Etapa 583-CZ.3-AH.7.364 — certificado de correspondência de fronteiras ribbon

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Dar o próximo passo após AH.7.363: validar a correspondência entre duas componentes de fronteira orientadas, sem confundir essa validação topológica com a reconstrução de um mapa ribbon quociente.

## Correspondência
Para ciclos ordenados (A=(a_0,\ldots,a_{n-1})) e (B=(b_0,\ldots,b_{n-1})), a identificação reversora é
[
a_i\sim b_{(k-i)\bmod n},
]
para um deslocamento (k\in\{0,\ldots,n-1\}). O verificador exige ciclos não vazios, sem estados repetidos, mesmo comprimento e bijeção completa. Comprimentos diferentes são rejeitados até que uma subdivisão comum seja explicitamente fornecida.

## Consequência topológica
Para superfícies conexas orientáveis (S_A,S_B), de gêneros (g_A,g_B) e números de fronteira (b_A,b_B), coladas ao longo de exatamente uma componente circular:
[
g=g_A+g_B,\qquad b=b_A+b_B-2,
]
[
\chi=\chi_A+\chi_B.
]
O programa verifica a correspondência cíclica e certifica a previsão de Euler/gênero.

## Casos
- anel + anel: (g=0,b=2,\chi=0);
- toro com um disco removido + disco: toro fechado, (g=1,b=0,\chi=0);
- par de calças + par de calças: (g=0,b=4,\chi=-2).

## Limitação essencial
Esta etapa **não** identifica darts, não constrói o quociente das rotações (sigma), não recalcula a involução (alpha) e não afirma ter produzido um novo mapa ribbon. É um certificado de correspondência reversora e da consequência topológica, apoiado no teorema de colagem de AH.7.361. A reconstrução combinatória efetiva permanece aberta e será tratada separadamente.

## Arquivos
- `scripts/verify_stage583cz3ah7_364_ribbon_boundary_gluing_certificate.py`
- `scripts/tests/test_stage583cz3ah7_364_ribbon_boundary_gluing_certificate.py`
- `.github/workflows/verify-stage583cz3ah7-364.yml`

**Estado inicial:** CI pendente.
