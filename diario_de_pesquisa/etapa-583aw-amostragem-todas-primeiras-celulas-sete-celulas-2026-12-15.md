# Etapa 583-AW — amostragem de C⁷ cobrindo todas as primeiras células

**Data:** 15/12/2026  
**CI:** [execução 49672870422](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49672870422), sucesso.  
**Artefato:** `borromean-stage583aw-all-c-c7-sample`, ID `16941752511`.

## Redução do problema

Se (w\in C^7), então existe uma primeira célula (c\in C) tal que
[
\operatorname{red}(c^{-1}w)=p,r,q,qquad p,r,q\in D_2.
]
Foi reutilizado o índice integral corrigido de (D_2) para testar essa condição.

## Amostragem

Todos os 1.123 possíveis valores da primeira célula (c) foram testados. Para cada (c), foram testados 256 valores determinísticos e uniformemente espaçados de (p\in D_2): 287.488 consultas por alvo.

| Alvo | Consultas | Pares candidatos | Acertos em D₂ |
|---:|---:|---:|---:|
| 0 | 287.488 | 8.887 | 0 |
| 1 | 287.488 | 8.348 | 0 |
| 2 | 287.488 | 9.810 | 0 |

O controle positivo sintético de sete células foi recuperado.

## Limites

A primeira célula foi exaurida, mas (p) foi amostrado: 256 de 1.258.837 possibilidades para cada (c). Portanto, nenhum acerto nesta etapa **não** exclui (C^7). A etapa é uma medição de viabilidade e uma amostra negativa, não uma prova de ausência.
