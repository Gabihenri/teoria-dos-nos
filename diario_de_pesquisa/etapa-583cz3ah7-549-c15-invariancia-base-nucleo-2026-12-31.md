# AH.7.549-C15 — invariância por mudança de base do núcleo

**Data:** 31/12/2026

## Objetivo

Separar propriedades intrínsecas dos estabilizadores dos rótulos que dependem da base escolhida para o reticulado integral ker_Z(I+H).

## Ideia matemática

Se B=(b1,b2) é uma base integral do núcleo e U pertence a GL(2,Z), então B'=BU é outra base do mesmo reticulado. Reduzida módulo 2, U induz uma permutação invertível dos quatro resíduos de F2². Logo, o subgrupo projetado é transportado por um automorfismo: sua cardinalidade e tipo abstrato permanecem, embora os rótulos das três linhas de ordem dois possam permutar.

O verificador usa seis matrizes unimodulares cujas reduções representam os seis elementos de GL(2,F2), e verifica a correspondência entre os resíduos nas duas bases para todas as tuplas admissíveis.

## Frequências de cardinalidade a conferir

Com base na enumeração de AH.548:
- M1: 88 estabilizadores triviais, 36 de ordem 2 (12 por linha) e 4 iguais a F2²;
- M2 e M3: 24 triviais, 36 de ordem 2 (12 por linha) e 4 iguais a F2².

Essas contagens são sobre tuplas do ansatz, não sobre classes de extensões. AH.549 verifica a invariância por reparametrização integral da base, sem transformar os rótulos de coordenadas em invariantes absolutos.

## Verificador

O arquivo verificadores/ah7549_c15_kernel_basis_invariance.py testa as seis mudanças de base em cada tupla admissível, comparando os subgrupos por transporte de coordenadas e confirmando a preservação da cardinalidade.

## Classificação e limites

- **Estrutural:** mudanças de base unimodulares não alteram o reticulado integral.
- **Computacional:** a correspondência dos subgrupos é testada exaustivamente no ansatz finito.
- **Não concluído:** classificação de extensões centrais gerais, identificação com H² e determinação da classe de Whitehead em C15.

## Próximo passo

AH.550 deve comparar as três apresentações M1–M3 por isomorfismos integrais compatíveis com H e a, antes de interpretar as contagens como dados de modelos distintos.
