# Etapa 583-CZ.3-O — censo exato de ciclos de comprimento oito no maior componente

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49738861967`, job `153222456892` — sucesso.  
**Artefato:** `16971082966`; SHA-256 do ZIP: `3feb71b64229700b2c9826c587d8cb5b753553267c2c325d6278402287fe116f`.  
**SHA-256 do JSON interno:** `b7175294bc3945b842f378854b35b7a0d177bea3093604cb8d6597c863069b72`.

## Objetivo

Substituir a amostragem da etapa CZ.3-N por uma soma exata de inclusão-exclusão sobre todas as junções de pares de extremos do maior componente conexo da matriz de incidência.

## Método

Para cada par de extremos (P=(c_1,r_1)), (Q=(c_2,r_2)), com as duas arestas cruzadas presentes, foram considerados os caminhos simples de comprimento três entre cada par. Foram excluídos caminhos cujo vértice interno coincide com um extremo do outro caminho.

Foram construídos dois índices esparsos ordenados por par de extremos:
- ordenação por vértice interno do lado das linhas;
- ordenação por vértice interno do lado das colunas.

As interseções de linhas, colunas e pares exatos foram obtidas por merges ordenados. Para cada junção:
[
N_{mathrm{disj}}=
N_{mathrm{produto}}-
N_{mathrm{linha}}-
N_{mathrm{coluna}}+
N_{mathrm{ambos}}.
]

A soma percorreu todas as junções candidatas, sem extrapolação estatística. Os primeiros 10.000 resultados foram comparados com o oráculo direto de pares de caminhos. A identidade também já havia sido testada exaustivamente em 65.536 grafos bipartidos (4\times4) e em 900 grafos retangulares aleatórios na Etapa CZ.3-L.

## Resultado exato do maior componente

| Grandeza | Resultado |
|---|---:|
| Caminhos simples de comprimento 3 | 26.626.772 |
| Pares distintos de extremos | 6.689.209 |
| Junções candidatas processadas | 151.431.985 |
| Produtos de caminhos após exclusão dos extremos opostos | 87.855.847.671 |
| Pares que compartilham vértice interno linha | 6.214.052.007 |
| Pares que compartilham vértice interno coluna | 5.361.102.299 |
| Pares que compartilham ambos | 343.691.835 |
| Decomposições válidas em dois caminhos disjuntos | **76.624.385.200** |
| Ciclos simples de comprimento oito no componente | **19.156.096.300** |

A soma fechou:
[
87.855.847.671
-6.214.052.007
-5.361.102.299
+343.691.835
=76.624.385.200.
]

Cada ciclo simples de comprimento oito admite exatamente quatro decomposições em dois caminhos de três arestas mais as duas arestas cruzadas. Portanto:
[
C_8=\frac{76.624.385.200}{4}
=19.156.096.300.
]

## Desempenho

- Tempo no processamento de todas as junções: 30.765 ms.
- Pico de RSS: 971.552 KiB.
- Oráculo direto: 10.000 junções, sem divergências.
- CI recompilou, processou a base original com hash conferido e publicou o artefato.

## Limites de interpretação

Este é um **censo exato de (C_8) no maior componente conexo**, não o censo global de toda a matriz. Os outros componentes não isolados ainda precisam ser processados. Também não se afirma que (C_8) do grafo de incidência, isoladamente, seja um invariante topológico do enlace Borromeano: a projeção de incidência não preserva, por si só, todos os rótulos e coeficientes da matriz sobre (\mathbb F_5).

**Conclusão:** Etapa 583-CZ.3-O homologada para o censo exato de ciclos simples de comprimento oito no maior componente: **19.156.096.300**.
