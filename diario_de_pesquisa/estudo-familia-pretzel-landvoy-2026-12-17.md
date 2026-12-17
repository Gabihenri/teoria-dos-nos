# Diário — auditoria computacional da família de Landvoy

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Resultado bibliográfico
Landvoy (1998), Proposição 5.1, prova que (P(c,-2c-1,-2c+1)) tem Jones não trivial para todo ímpar (c<-1), embora a família tenha Alexander trivial. A exceção (c=-1) é (P(-1,1,3)), o unknot.

## Cálculo computacional
O verificador generalizado calculou bracket, writhe e Jones completo para (c=-3,-5,-7,-9,-11). Em todos os casos o writhe é (3c), e o Jones é diferente de 1. A exceção (c=-1) foi calculada separadamente e deu Jones 1.

Nas cinco amostras, observou-se:
[
operatorname{span}V_1=-4c-1.
]
Este padrão permanece **conjectura/observação empírica** até prova algébrica geral. Não se confunde a CI finita com a prova geral de Landvoy.

## Arquivos
- `fundamentals/alexander-trivial-pretzel-family-jones.md`
- `scripts/verify_landvoy_pretzel_family.py`
- `scripts/tests/test_landvoy_pretzel_family.py`
- `.github/workflows/verify-landvoy-pretzel-family.yml`

## CI corrigida e homologada

- Primeira execução `50134114776` falhou antes dos testes por importação do módulo auxiliar (`ModuleNotFoundError: scripts`). A falha foi de caminho de importação, não de matemática.
- Corrigido o caminho do projeto em `verify_landvoy_pretzel_family.py`.
- Execução final: `50134250795` — **success**.
- Cálculo e cinco testes unitários passaram.

Saídas registradas pela CI:
| c | Pretzel | graus mínimos/máximos | span | Jones não trivial |
|---:|---|---:|---:|---|
| -3 | P(-3,5,7) | -12 a -1 | 11 | sim |
| -5 | P(-5,9,11) | -20 a -1 | 19 | sim |
| -7 | P(-7,13,15) | -28 a -1 | 27 | sim |
| -9 | P(-9,17,19) | -36 a -1 | 35 | sim |
| -11 | P(-11,21,23) | -44 a -1 | 43 | sim |

A exceção (c=-1), (P(-1,1,3)), foi verificada separadamente e retornou (V_1(t)=1).

A regularidade de span ( -4c-1) está confirmada apenas nesses cinco casos por cálculo; não foi elevada a teorema geral.
