# Etapa 583-AI — filtro refinado por cancelamento de fronteira

**Data:** 15/12/2026  
**CI:** [execução 49667333850](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49667333850), job concluído com sucesso.  
**Artefato:** `borromean-stage583ai-refined-filter-benchmark`, ID `16939522244`.

## Derivação refinada

Escreva, após o cancelamento máximo na fronteira,
\[
\operatorname{red}(pr)=p'r',\qquad
(\operatorname{red}(pr))^{-1}=(r')^{-1}(p')^{-1}.
\]
Defina
\[
h=\operatorname{LCP}((r')^{-1},w),\qquad
m=\operatorname{LCP}((r')^{-1}(p')^{-1},w).
\]
Se \(h<|r'|\), a primeira discrepância ocorre dentro de \((r')^{-1}\), logo \(m=h\). Se \(h=|r'|\), a coincidência pode continuar na parte \((p')^{-1}\), mas \(m\leq h+|p'|\).

Como \(|q|=|\operatorname{red}(pr)|+|w|-2m\) e \(|q|\leq32\) é necessário para \(q\in D_2\), defina
\[
T=\max\left(0,\left\lceil\frac{|\operatorname{red}(pr)|+|w|-32}{2}\right\rceil\right).
\]
A condição necessária refinada é:
- se \(h<|r'|\), então \(h\geq T\);
- se \(h=|r'|\), então \(h+|p'|\geq T\).

A distinção é essencial: quando a discrepância já ocorre dentro de \((r')^{-1}\), o trecho \((p')^{-1}\) não pode reparar o prefixo comum.

## Benchmark

A amostra determinística usou 32 valores de \(p\), uniformemente espaçados, e todos os 1.258.837 valores de \(r\), por alvo.

| Alvo | Pares amostrados | Complementos ≤32 | Candidatos após filtro | Falsos negativos |
|---|---:|---:|---:|---:|
| 0 | 40.282.784 | 675 | 738 | 0 |
| 1 | 40.282.784 | 675 | 735 | 0 |
| 2 | 40.282.784 | 676 | 736 | 0 |

O filtro reteve aproximadamente 0,00183% dos pares amostrados (redução superior a 99,998%). Tempo por alvo: 11,08 s; 11,05 s; 11,11 s. Foram novamente observados 92 casos por alvo com cancelamento completo de \(r'\).

## Avaliação e próximo passo

A desigualdade refinada é necessária por construção e foi conferida nos pares amostrados, sem falsos negativos. A queda de aproximadamente 40,3 milhões para menos de 740 candidatos por amostra indica que o filtro pode sustentar um índice eficiente.

**Ainda não existe busca integral em \(C^6\).** O próximo passo é indexar \(D_2\) por:
1. comprimento e prefixo de cancelamento na fronteira;
2. comprimento máximo \(H(r)=\operatorname{LCP}(r^{-1},w)\) do sufixo de \(r\) compatível com o início do alvo;
3. sufixo correspondente e comprimento restante após cancelamento.

A implementação deverá provar que a consulta indexada enumera todos os pares que passam pela condição necessária, inclusive o caso \(r'=\varnothing\), e comparar a saída com força bruta em subconjuntos exaustivos.

## Limites

O benchmark não decide pertinência de nenhum alvo em \(C^6\), nem no fecho normal completo dos relatores. Não implica preservação periférica nem realização geométrica.
