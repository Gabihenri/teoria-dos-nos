# Etapa 583-AU — busca exata distribuída de seis células

**Data:** 15/12/2026  
**CI:** [execução 49671796188](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49671796188), sucesso.  
**Artefato agregado:** `borromean-stage583au-full-c6-search`, ID `16941761899`.

## Pergunta finita

Para cada um dos três alvos (w), testar se existe
[
w=p,r,q,qquad p,r,q\in D_2=C^2,
]
o que equivale a uma fatoração em seis elementos de (C), com
[
C=\{\text{conjugados reduzidos dos relatores e inversos por conjugadores de raio }\le3\}.
]
O domínio construído e validado tem (|C|=1.123), (|D_2|=1.258.837), e comprimento máximo 32 para palavras em (D_2).

## Completude da consulta indexada

Para cada (p\in D_2), a busca considera todos os comprimentos possíveis (l) de cancelamento máximo entre o sufixo de (p) e o prefixo de (r). Escrevendo
[
p=p'\,u,\qquad r=\operatorname{inv}(u)\,r',
]
a consulta separa dois casos:

1. Se (p') não é prefixo de (w), então o maior prefixo comum entre (pr) e (w) termina dentro de (p'). O índice recupera todas as palavras (r) com o prefixo de cancelamento exigido e símbolo seguinte diferente daquele que prolongaria o cancelamento de fronteira.
2. Se (p') é prefixo de (w), o índice percorre cada comprimento (h) de coincidência entre (r') e o sufixo correspondente de (w), exigindo divergência no símbolo seguinte (ou permitindo qualquer símbolo quando o alvo termina).

Em ambos os casos, as condições de prefixo são filtros de completude; depois da recuperação, o programa revalida o cancelamento máximo e calcula literalmente
[
q=\operatorname{red}((\operatorname{red}(pr))^{-1}w).
]
Apenas então testa a pertença exata (q\in D_2) por busca binária no conjunto completo e ordenado. A poda de comprimento usa somente a condição necessária (|q|\le32), nunca descarta um complemento que possa pertencer a (D_2).

## Cobertura e resultados

A execução distribuiu, para cada alvo, todo o intervalo de (1.258.837) escolhas de (p) em 16 blocos contíguos. Foram 48 blocos no total. O agregador conferiu início, fim e cardinalidade de cada bloco, sem lacunas ou sobreposições.

| Alvo | Valores de (p) exauridos | Pares candidatos (p,r) | Fatorações em (D_2^3) |
|---|---:|---:|---:|
| 0 | 1.258.837 | 1.963.650 | 0 |
| 1 | 1.258.837 | 1.963.650 | 0 |
| 2 | 1.258.837 | 1.963.650 | 0 |

Todos os 48 trabalhos de busca e o trabalho agregador terminaram com sucesso. Os validadores de bloco verificaram os metadados, o intervalo de (p), a contagem de candidatos e, se houvesse testemunha, reconstruiriam seis fatores de (C) e comparariam o produto reduzido com o alvo. Nenhuma testemunha foi emitida.

## Conclusão exata e limites

Para os três alvos, não existe fatoração (w=p r q) com (p,r,q\in D_2). Equivalentemente, nenhum deles pertence a (C^6) para o conjunto finito (C) definido acima. A busca corrigida anterior de 583-AM também não encontrou fatoração em (C^5).

Isso **não** prova ausência no fecho normal completo dos relatores: conjugadores de raio maior e produtos com mais fatores continuam fora do domínio. Também não decide preservação periférica nem realização geométrica. A conclusão é uma exclusão exata em (C^6), não uma obstrução geral ao fecho normal.
