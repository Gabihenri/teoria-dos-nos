# Etapa 583-AX — ampliação da amostragem de C⁷ com todas as primeiras células

**Data:** 15/12/2026  
**CI:** [execução 49673115950](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673115950), sucesso.  
**Artefato:** `borromean-stage583ax-expanded-c7-sample`, ID `16941792415`.

A etapa amplia 583-AW: todos os 1.123 valores possíveis da primeira célula (c\in C) foram testados, agora com 1.024 valores determinísticos e uniformemente espaçados de (p\in D_2) para cada (c) e alvo.

| Alvo | Consultas | Pares candidatos | Acertos em D₂ |
|---:|---:|---:|---:|
| 0 | 1.149.952 | 16.696 | 0 |
| 1 | 1.149.952 | 15.781 | 0 |
| 2 | 1.149.952 | 17.605 | 0 |

O controle positivo sintético de sete células foi recuperado. A amostra cobre todos os primeiros fatores (c), mas apenas 1.024 dos 1.258.837 valores de (p) para cada (c).

**Conclusão:** nenhuma testemunha de sete células foi encontrada na amostra ampliada. Isso ainda não decide (C^7), pois não esgota (p) nem todas as combinações (p,r); tampouco decide o fecho normal completo.
