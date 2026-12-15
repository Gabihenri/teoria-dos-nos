# Etapa 583-AX — amostragem ampliada de viabilidade em C⁷ cobrindo todas as primeiras células

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Workflow:** [49673087969](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673087969)  
**Artefato:** `borromean-stage583ax-expanded-c7-sample`, ID `16942286280`  
**SHA do workflow:** `0e7232702f64af3727a9bfaadc50f7308be7437f`

## Objetivo

Ampliar a amostra de viabilidade para decomposições de sete células, cobrindo todas as primeiras células possíveis (c\in C) e aumentando para 1.024 os valores amostrados de (p\in D_2) para cada (c), em cada alvo.

## Método e domínio

- (|C|=1.123).
- (|D_2|=1.258.837).
- Para cada uma das 1.123 primeiras células, foram selecionados 1.024 índices de (D_2), determinísticos e uniformemente espaçados na ordenação lexical, pela regra de índices documentada no código.
- Consultas por alvo: (1.123\times1.024=1.149.952).
- Três alvos, total de 3.449.856 consultas.
- A validação também exige a recuperação de um controle positivo sintético.

## Resultados do certificado

| Alvo | Consultas | Pares candidatos | Acertos |
|---:|---:|---:|---:|
| 0 | 1.149.952 | 16.696 | 0 |
| 1 | 1.149.952 | 15.781 | 0 |
| 2 | 1.149.952 | 17.605 | 0 |

O controle positivo foi recuperado: `recovered=true`, comprimento do alvo 70.

A execução do workflow e todas as etapas do job `sample` terminaram com sucesso: compilação, busca, validação e upload do certificado.

## Interpretação e limites

O resultado é negativo **somente na amostra determinística especificada**. Embora todas as primeiras células (c) tenham sido percorridas, para cada (c) foram testados apenas 1.024 dos 1.258.837 valores possíveis de (p). A seleção não é uma enumeração integral nem deve ser descrita como amostragem aleatória.

Consequentemente, os zero acertos não demonstram que qualquer alvo esteja fora de (C^7), não estabelecem uma obstrução geral e não decidem pertinência ao fecho normal completo. A etapa é um diagnóstico computacional de viabilidade com cobertura integral da primeira coordenada e cobertura parcial da segunda.

## Reprodutibilidade

- Implementação: [`scripts/borromean_stage583ax_c7_sample.cpp`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/scripts/borromean_stage583ax_c7_sample.cpp)
- Validador: [`scripts/borromean_stage583ax_finalize.py`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/scripts/borromean_stage583ax_finalize.py)
- Workflow: [`.github/workflows/borromean-stage583ax-c7-sample.yml`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/.github/workflows/borromean-stage583ax-c7-sample.yml)
- CI: [execução 49673087969](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673087969)
- Artefato: ID `16942286280`, SHA-256 `de65a283580f7a0b6854cb53b43ce9d8c07c0a630ab7e20093186daa7f69b262`.

## Conclusão

A amostra ampliada foi executada e validada com sucesso, sem testemunhas para os três alvos e com controle positivo recuperado. Nenhuma conclusão de não pertinência a (C^7) ou ao fecho normal completo é autorizada por este experimento.
