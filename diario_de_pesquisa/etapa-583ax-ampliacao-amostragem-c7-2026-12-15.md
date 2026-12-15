# Etapa 583-AX — ampliação da amostragem de C⁷ com todas as primeiras células

**Data:** 15/12/2026  
**CI principal:** [execução 49673115950](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673115950), sucesso.  
**Execução inicial equivalente:** [49673087969](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673087969), sucesso.  
**Artefato principal:** `borromean-stage583ax-expanded-c7-sample`, ID `16941792415`.  
**Artefato da execução inicial:** ID `16942286280`. Os dois certificados foram baixados e comparados: os campos matemáticos e os resultados coincidem.

## Método

A etapa amplia 583-AW: todos os 1.123 valores possíveis da primeira célula (c\in C) foram testados, com 1.024 valores determinísticos e uniformemente espaçados de (p\in D_2) para cada (c) e alvo.

- (|C|=1.123).
- (|D_2|=1.258.837).
- Consultas por alvo: (1.123\times1.024=1.149.952).
- Três alvos; total de 3.449.856 consultas.
- A amostra em (p) é determinística e parcial; não é enumeração integral nem amostragem aleatória.

## Resultados auditados

| Alvo | Consultas | Pares candidatos | Acertos |
|---:|---:|---:|---:|
| 0 | 1.149.952 | 16.696 | 0 |
| 1 | 1.149.952 | 15.781 | 0 |
| 2 | 1.149.952 | 17.605 | 0 |

O controle positivo sintético de sete células foi recuperado (`recovered=true`, comprimento do alvo 70). Em ambas as execuções, compilação, busca, validação e upload do certificado terminaram com sucesso.

## Interpretação e limites

A busca cobre todos os primeiros fatores (c), mas apenas 1.024 dos 1.258.837 valores possíveis de (p) para cada (c). Não percorre todas as combinações de (p,r).

**Conclusão estrita:** nenhuma testemunha de sete células foi encontrada na amostra ampliada. Isso não prova que os alvos estejam fora de (C^7), não estabelece obstrução geral e não decide a pertinência ao fecho normal completo.

## Reprodutibilidade

- Implementação: [`scripts/borromean_stage583ax_c7_sample.cpp`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/scripts/borromean_stage583ax_c7_sample.cpp)
- Validador: [`scripts/borromean_stage583ax_finalize.py`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/scripts/borromean_stage583ax_finalize.py)
- Workflow: [`.github/workflows/borromean-stage583ax-c7-sample.yml`](https://github.com/Gabihenri/teoria-dos-nos/blob/main/.github/workflows/borromean-stage583ax-c7-sample.yml)
- CI principal: [49673115950](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673115950)
- Certificado principal: artefato 16941792415, SHA-256 `219f45f8bfc1cc3a7ba8c2748555223d7800f756804578373dd04db1b7486521`.
- Certificado da execução inicial: artefato 16942286280, SHA-256 `de65a283580f7a0b6854cb53b43ce9d8c07c0a630ab7e20093186daa7f69b262`.

