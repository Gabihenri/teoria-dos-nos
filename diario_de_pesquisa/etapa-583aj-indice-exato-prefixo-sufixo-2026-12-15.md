# Etapa 583-AJ — protótipo de índice exato prefixo-sufixo

**Data:** 15/12/2026  
**CI:** [execução 49667839667](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49667839667), job concluído com sucesso.  
**Artefato:** `borromean-stage583aj-index-validation`, ID `16940496323`.

## Estrutura do índice

Para cada palavra \(r\in D_2\), cada comprimento de cancelamento possível \(l\), e cada comprimento de prefixo comum \(h\leq26\), o protótipo indexa:
\[
\bigl(l,\ r[0:l],\ h,\ (r[l:])^{-1}[0:h],\ \text{símbolo seguinte ou sentinela de fim}\bigr).
\]
A consulta para uma palavra \(p\) fixa o prefixo de \(r\) exigido pelo cancelamento:
\[
r[0:l]=(p[|p|-l:|p|])^{-1}.
\]
Para cada \(h<26\), consulta todos os símbolos seguintes diferentes de \(w[h]\), além da sentinela de fim. Isso enumera exatamente os casos em que o LCP com \(w\) termina em \(h\). Para \(h=26\), consulta todos os símbolos seguintes, pois o alvo já terminou. O caso em que o sufixo inverso termina antes do alvo é representado pela sentinela.

Cada ocorrência é então verificada novamente: o cancelamento \(l\) precisa ser máximo e o complemento reduzido precisa ter comprimento no máximo 32. Assim, a consulta não depende de aproximações para aceitar candidatos.

## Validação exaustiva restrita

O protótipo construiu \(D_2\) completo (1.258.837 palavras), mas restringiu a validação do índice às primeiras 2.500 palavras em ordem lexicográfica. Para cada alvo, foram usados 16 valores de \(p\), examinando por força bruta todos os 2.500 valores de \(r\) para cada \(p\).

| Alvo | Pares comparados | Força bruta | Índice | Igualdade |
|---|---:|---:|---:|---|
| 0 | 40.000 | 3 | 3 | exata |
| 1 | 40.000 | 3 | 3 | exata |
| 2 | 40.000 | 4 | 4 | exata |

Foram construídas 868.902 chaves de índice. Os tempos medidos por alvo foram aproximadamente 0,032 s. Em todos os casos, os conjuntos de candidatos do índice coincidiram exatamente com os conjuntos obtidos por força bruta.

## Interpretação

A validação confirma a lógica de enumeração e a implementação no domínio restrito testado. A chave separa o cancelamento na fronteira do LCP do sufixo inverso com o alvo; a sentinela distingue corretamente o término do sufixo antes do término do alvo.

**Ainda não é uma busca integral em \(D_2^2\).** O índice construído para o teste cobre apenas 2.500 palavras e a comparação cobre 16 valores de \(p\). Não há conclusão sobre pertinência dos alvos em \(C^6\).

## Próxima etapa — 583-AK

Medir custo e memória da estrutura indexada em escalas crescentes (por exemplo, 5k, 10k, 25k, 50k palavras), verificar a estabilidade da distribuição de tamanhos dos buckets e só então tentar a construção integral para \(D_2\). A etapa seguinte deve incluir validação cruzada em amostras aleatórias determinísticas e testes positivos sintéticos com fatorizações conhecidas.
