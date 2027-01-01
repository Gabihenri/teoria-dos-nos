# AH.7.797-C15 — ação de Gamma(2) na amostra de seções D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53139246898, job 164552994922, etapa Verify Gamma2 action on bounded D8 sample.

## Resultado

A amostra da AH.796 **não é invariante** sob a ação de Gamma(2).
Nos dois casos M2/M3, k=1, os quatro geradores padrão produzem:

| Gerador U | Imagens dentro da amostra (de 32) |
|---|---:|
| -I | 32 |
| [[1,2],[0,1]] | 16 |
| [[1,0],[2,1]] | 0 |
| diag(-1,1) | 32 |

O padrão é idêntico em M2 e M3. Portanto, alguns geradores levam
representantes das 32 órbitas H observadas a seções que não
estão na lista finita construída com |U_ij|≤2. Isso confirma
que a busca AH.796 não pode ser tratada como classificação
exaustiva nem como conjunto fechado sob o núcleo integral.

## Interpretação

A saída da amostra não é falha da ação de Gamma(2), nem prova
de que existam novas classes integrais distintas: a seção
conjugada pode ser equivalente a uma seção já observada por
uma transformação H que não foi representada na busca finita,
ou pode pertencer a uma classe nova. É necessário ampliar a
parametrização dos levantamentos ou construir invariantes
que classifiquem as órbitas sem depender de um limite arbitrário
sobre entradas de U.

## CI

Run 53139246898 concluído com sucesso. A etapa verificou os
quatro geradores em ambos os modelos, com 32 representantes
de órbitas H por modelo.

## Limites

Não se classificou a ação completa de Gamma(2) no conjunto
exaustivo de seções D8. A cisão integral e Wh(C15) continuam
em aberto; M2/M3 seguem sendo modelos auxiliares, não uma
identificação demonstrada com a colagem topológica original.
