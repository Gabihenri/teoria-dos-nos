# Etapa 583-AG — benchmark de viabilidade para seis células

**Data:** 15/12/2026  
**CI:** [execução 49666696990](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49666696990), job `benchmark` concluído com sucesso.  
**Artefato:** `borromean-stage583ag-six-cell-feasibility`, ID `16939701322`.

## Formulação

Como cada palavra de \(D_2\) é produto de duas células de \(C\), um preenchimento com seis células pode ser escrito
\[
w=p\,r\,q,\qquad p,r,q\in D_2.
\]
A consulta exata, fixados \(p,r\), é
\[
q=\operatorname{red}((pr)^{-1}w),\qquad q\in D_2.
\]
Com \(|D_2|=1.258.837\), a varredura ingênua exigiria
\[
|D_2|^2=1.584.670.592.569
\]
pares \((p,r)\) por alvo.

## Benchmark determinístico

Para cada um dos três alvos, foram escolhidos 32 elementos de \(D_2\), uniformemente espaçados na ordem lexicográfica. Para cada \(p\) amostrado, todos os 1.258.837 valores de \(r\) foram examinados. O complemento só foi materializado quando seu comprimento reduzido era no máximo 32, limite necessário para pertencer a \(D_2\).

| Alvo | Pares amostrados | Complementos de comprimento ≤32 | Acertos exatos em D₂ | Tempo |
|---|---:|---:|---:|---:|
| 0 | 40.282.784 | 675 | 0 | 3,96506 s |
| 1 | 40.282.784 | 675 | 0 | 4,00815 s |
| 2 | 40.282.784 | 676 | 0 | 3,99219 s |

A taxa observada é de aproximadamente 10,1 milhões de pares por segundo. Extrapolação linear indicaria cerca de 43,4 horas por alvo, ou aproximadamente 130 horas para os três alvos, sem considerar variações de execução. O fator de extrapolação do certificado é 39.338,65625.

## Decisão

A varredura ingênua integral não é apropriada para a CI atual. A amostra não cobre todos os valores de \(p\); portanto, os zero acertos não decidem a pertinência em \(C^6\).

A próxima etapa deve desenvolver uma junção exata mais eficiente — por exemplo, indexação por prefixos/sufixos e limites de comprimento derivados da redução livre — e validá-la contra o benchmark e controles positivos antes de qualquer busca completa. Qualquer poda deverá ser demonstrada sem falsos negativos.

## Limites

Este resultado é exclusivamente de viabilidade. Não afirma ausência de preenchimento em seis células, nem não-pertença ao fecho normal completo. Também não conclui preservação periférica ou realização geométrica.
