# Etapa 583-AH — filtro necessário por comprimento e prefixo comum

**Data:** 15/12/2026  
**CI:** [execução 49667082691](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49667082691), job concluído com sucesso.  
**Artefato:** `borromean-stage583ah-safe-filter-benchmark`, ID `16938984326`.

## Identidade e condição necessária

Para \(p,r\in D_2\), escreva
\[
s=\operatorname{red}(pr),\qquad q=\operatorname{red}(s^{-1}w).
\]
Se \(m=\operatorname{LCP}(s^{-1},w)\), então
\[
|q|=|s|+|w|-2m.
\]
Como todo elemento de \(D_2\) tem comprimento no máximo 32 e \(|w|=26\), uma solução requer
\[
m\geq \max\left(0,\left\lceil\frac{|s|-6}{2}\right\rceil\right).
\]

Se o cancelamento na fronteira \(p|r\) remove \(l\) letras iniciais de \(r\), escreva \(r'=r[l:]\) e \(p'\) para o prefixo restante de \(p\). O início de \(s^{-1}\) é \((r')^{-1}(p')^{-1}\). Defina \(h=\operatorname{LCP}((r')^{-1},w)\). Então
\[
m\leq h+|p'|.
\]
Logo, a condição
\[
h+|p'|\geq \max\left(0,\left\lceil\frac{|s|-6}{2}\right\rceil\right)
\]
é necessária para qualquer complemento de comprimento até 32. Ela também cobre o caso \(r'=\varnothing\), com \(h=0\).

## Benchmark determinístico

Para cada alvo, foram examinados todos os 1.258.837 valores de \(r\) para 32 valores de \(p\) uniformemente espaçados na ordem lexicográfica.

| Alvo | Pares amostrados | Complementos ≤32 | Mantidos pelo filtro | Falsos negativos |
|---|---:|---:|---:|---:|
| 0 | 40.282.784 | 675 | 38.021.452 | 0 |
| 1 | 40.282.784 | 675 | 38.021.452 | 0 |
| 2 | 40.282.784 | 676 | 38.021.452 | 0 |

Tempo por alvo: 7,87 s; 8,05 s; 8,01 s. Foram observados 92 pares por alvo em que \(r\) foi completamente cancelado na fronteira.

## Avaliação

A condição é matematicamente necessária, mas o filtro isolado é fraco: reteve cerca de 94,4% dos pares amostrados. Os zero falsos negativos são uma verificação empírica adicional no conjunto amostrado, não a prova da condição; a prova é a desigualdade acima.

**Decisão:** não usar esse filtro isoladamente para a busca integral. O gargalo agora é indexar os candidatos que satisfazem a condição sem percorrer todos os pares. Próximo passo: construir um índice por prefixos/sufixos de \(D_2\), com tratamento explícito dos comprimentos de cancelamento na fronteira, e comparar a enumeração indexada com a enumeração ingênua em subconjuntos pequenos.

## Limites

Este benchmark não decide se algum alvo pertence a \(C^6\), nem se pertence ao fecho normal completo dos relatores. Nenhuma conclusão periférica ou geométrica é obtida.
