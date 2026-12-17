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
