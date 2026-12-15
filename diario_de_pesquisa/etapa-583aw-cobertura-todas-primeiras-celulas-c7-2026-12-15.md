# Etapa 583-AW — amostragem de C⁷ cobrindo todas as primeiras células

**Data:** 15/12/2026  
**Estado:** CI aprovada; certificado baixado e auditado; resultado amostral, não exaustivo.

## Método

Conjunto C com 1.123 elementos e D₂ = C C com 1.258.837 elementos. Para cada alvo, o programa percorreu todas as 1.123 escolhas de primeira célula c e selecionou 256 valores de p uniformemente espaçados pelo índice na ordenação de D₂. Foram 287.488 consultas por alvo.

## Resultados

| Alvo | Consultas | Pares candidatos | Acertos |
|---|---:|---:|---:|
| 0 | 287.488 | 8.887 | 0 |
| 1 | 287.488 | 8.348 | 0 |
| 2 | 287.488 | 9.810 | 0 |

Controle positivo sintético recuperado: true; comprimento do alvo sintético: 70. Nenhuma testemunha de sete células foi reportada.

## Certificação e limites

CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49672870422 (sucesso).  
Artefato: borromean-stage583aw-all-c-c7-sample, ID 16941752511.  
Commit de implementação/workflow: https://github.com/Gabihenri/teoria-dos-nos/commit/c4fd5e2aaa012aed6b0f8acb9c363348fdd578e5.

Todas as primeiras células c foram percorridas, mas somente 256 de 1.258.837 valores de p por c foram amostrados. A seleção é determinística e uniformemente espaçada na ordenação lexicográfica de D₂; isso não equivale a amostragem aleatória uniforme sobre estruturas algébricas. Zero acertos não decide C⁷ nem o fecho normal completo. O controle positivo verifica a recuperação de um caso sintético, não a completude da busca.

## Próxima direção

Ampliar a cobertura de p mantendo todas as primeiras células, mas registrar explicitamente a natureza determinística da seleção e os limites de cobertura. Não apresentar resultados negativos amostrais como teoremas.