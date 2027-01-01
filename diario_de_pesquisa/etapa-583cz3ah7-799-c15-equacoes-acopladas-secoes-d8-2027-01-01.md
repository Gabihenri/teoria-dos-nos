# AH.7.799-C15 — equações acopladas das seções D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53140327813, job verify, etapa Verify coupled D8 section equations.

## Resultado

Nos dois casos M2/M3, k=1, a busca integral na janela
|U_ij|≤2 encontrou:
- 256 levantamentos R do gerador r que satisfazem R⁴=1;
- 64 levantamentos S do gerador s que satisfazem S²=1;
- 1024 pares (R,S) que satisfazem também SRSR=1.

Como S²=1, a última igualdade equivale a SRS=R⁻¹.
Assim, todos os 1024 pares retidos definem seções da
apresentação D8 no conjunto finito pesquisado. Os mesmos
números foram obtidos em M2 e M3.

CI 53140327813: sucesso, job verify e etapa Verify coupled
D8 section equations concluídos.

## Interpretação

A equação acoplada não elimina nenhum dos pares que já
satisfaziam os filtros individuais no conjunto pesquisado:
os 256×64 pares possíveis reduzem-se a 1024 pares válidos.
Isto é um resultado exato dentro da janela de matrizes usada.

## Limites

A busca percorre somente matrizes U com entradas em [-2,2].
Os cosets integrais de AH.798 são infinitos; não se demonstrou
que todo par integral de levantamentos possa ser conjugado
ou reduzido a essa janela. Portanto, 1024 não é o número
global de seções e não prova cisão da extensão integral.

A próxima etapa deve estudar a estrutura diofantina de
SRSR=1 no produto dos dois cosets de congruência, procurando
invariantes que controlem os parâmetros fora da janela.

Wh(C15) permanece em aberto.
