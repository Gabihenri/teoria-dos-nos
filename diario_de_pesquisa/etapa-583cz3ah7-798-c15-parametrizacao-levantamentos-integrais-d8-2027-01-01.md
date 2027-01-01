# AH.7.798-C15 — parametrização integral dos levantamentos individuais D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53139932105, job verify, etapa Verify integral D8 lift parametrization.

## Resultado

Nos casos M2/M3, k=1, cada um dos geradores r (ordem 4)
e s (ordem 2) possui um único dado central residual módulo 2
compatível com a ação quadrática. Na base integral usada pelo
verificador, os dados são:

| Modelo | Gerador | B | U mod 2 | F |
|---|---|---|---|---|
| M2 | r | [[1,0],[1,1]] | [[1,0],[1,1]] | 0 |
| M2 | s | I | [[1,0],[1,1]] | 0 |
| M3 | r | [[0,1],[1,0]] | [[1,0],[1,1]] | 0 |
| M3 | s | I | [[1,0],[1,1]] | 0 |

Portanto, para cada gerador, os levantamentos integrais
individuais são parametrizados por:
- U∈GL(2,Z) na classe de congruência U≡[[1,0],[1,1]] (mod 2);
- τ∈F₂⁶, os seis twists centrais discretos.

A classe de congruência é um coset de Gamma(2), não o próprio
Gamma(2). A distinção é importante: os geradores r e s têm
ação residual não trivial no bloco livre, embora compartilhem
a mesma redução U mod 2.

A CI testou 1024 levantamentos individuais por gerador e modelo
(16 matrizes U na janela |Uij|≤2, com determinante ±1, vezes
64 valores de τ), verificando as relações de quadrado e
comutador que definem o levantamento integral. O argumento
paramétrico decorre da unicidade do dado residual módulo 2 e
da fórmula exact_lift, válida para qualquer U integral na
classe de congruência; a amostra de 1024 é uma verificação
finita da implementação, não uma enumeração da classe infinita.

## Próxima lacuna

Ainda é preciso resolver simultaneamente os parâmetros
(U_r,τ_r,U_s,τ_s) sujeitos a
\[
R^4=1,\quad S^2=1,\quad (SR)^2=1.
\]
A parametrização individual não classifica as seções D8
e não decide a cisão da extensão integral.

## Escopo

Somente os modelos auxiliares M2/M3, k=1. Não identifica
esses grupos com a colagem topológica original C15 e não
determina Wh(C15).

Verificador: verificadores/ah7798_c15_integral_d8_lift_parametrization.py.
Workflow: .github/workflows/ah7798-c15-integral-d8-lift-parametrization.yml.
