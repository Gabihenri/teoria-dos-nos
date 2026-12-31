# AH.7.542-C15 — núcleo inteiro de I+H

**Data:** 31/12/2026

## Objetivo

Calcular exatamente o núcleo sobre os inteiros de I+H para as três matrizes H do ansatz C15. Isso fornece a condição vetorial necessária para que uma mudança de seção x=(v,k) satisfaça x phi(x)=1.

## Cálculo

Resolver (I+H)v=0 em Z^4 dá:

| Modelo | Base Z do núcleo | Posto de I+H |
|---|---|---:|
| M1 | (-1,0,1,0), (0,-1,0,3) | 2 |
| M2 | (2,0,-3,0), (0,-1,0,1) | 2 |
| M3 | (-2,0,3,0), (-1,-3,0,3) | 2 |

As bases são primitivas: o máximo divisor comum dos menores 2x2 das matrizes de base é 1. O posto é exatamente 2, pois existe menor 2x2 não nulo e todos os menores 3x3 são nulos. Com a resolução explícita das equações lineares, as bases acima descrevem os núcleos inteiros completos, não apenas sub-redes.

## Consequência para o estabilizador

Para x=(v,k), a condição x phi(x)=1 exige primeiro (I+H)v=0. Portanto, o vetor v deve pertencer a uma das redes de posto dois listadas acima.

Isso reduz a parte livre da busca, mas não conclui o cálculo do estabilizador: ainda é necessário impor simultaneamente a centralidade de x em N_c e a equação da coordenada central de x phi(x)=1, que dependem de c e b. A presente etapa não afirma que todos os vetores da rede pertençam ao estabilizador.

## Verificação

O verificador verificadores/ah7542_c15_integral_kernel_I_plus_H.py calcula os menores, confirma o posto e testa as bases primitivas. O CI deve confirmar a reprodução computacional.

## Classificação

- **Demonstrado por resolução inteira:** bases completas de ker_Z(I+H) para M1, M2 e M3.
- **Verificado computacionalmente:** posto, menores e primitividade.
- **Em aberto:** interseção com o centro de N_c; equação central x phi(x)=1; estabilizador completo por representante; equivalência geral de extensões; classe de Whitehead em C15.

## Próximo passo

AH.543 deve restringir cada rede inteira à condição de centralidade, expressa pelos comutadores com os quatro geradores, e então calcular a condição central restante modulo 2.
