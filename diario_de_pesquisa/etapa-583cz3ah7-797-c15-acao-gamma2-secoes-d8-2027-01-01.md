# AH.7.797-C15 — ação de Gamma(2) nas órbitas de seções D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53139365441, job verify, etapa Verify Gamma2 action on D8 section orbits.

## Resultado

A busca limitada da AH.796 (matrizes U com entradas em [-2,2])
não é invariante sob Gamma(2). Para M2 e M3, k=1, os quatro
geradores foram testados nas 32 órbitas observadas sob H:

| Gerador | Órbitas cujas imagens permaneceram na busca |
|---|---:|
| -I | 32/32 |
| [[1,2],[0,1]] | 16/32 |
| [[1,0],[2,1]] | 0/32 |
| diag(-1,1) | 32/32 |

O mesmo padrão ocorreu em M2 e M3. Portanto, o conjunto
enumerado na AH.796 não é fechado sob conjugação por Gamma(2).
A CI 53139365441 verificou todos os 64 casos de gerador/modelo
(4 geradores × 2 modelos, sobre as 32 órbitas).

## Interpretação correta

O resultado não classifica a ação de Gamma(2) sobre todas as
seções D8. Mostra que a faixa |U_ij|≤2 é insuficiente para
formar um conjunto invariante: metade das classes escapa sob
o gerador superior e todas escapam sob o gerador inferior.
Isso invalida qualquer tentativa de deduzir a órbita total
apenas da enumeração finita da AH.796.

## Próximo passo

Construir uma parametrização integral das soluções para os
levantamentos de r e s, ou ampliar a busca de modo adaptativo
sob os geradores de Gamma(2), até que a ação seja fechada.
Apenas então se poderá classificar as órbitas sob C0.

Wh(C15) e a cisão da extensão topológica original permanecem
em aberto.

Verificador: verificadores/ah7797_c15_gamma2_action_d8_sections.py.
Workflow: .github/workflows/ah7797-c15-gamma2-d8-sections.yml.
