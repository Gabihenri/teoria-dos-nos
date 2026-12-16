# Etapa 583-CZ.3-P — censo global exato de ciclos simples C8

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada por duas execuções CI independentes.

## Objetivo

Completar o censo de ciclos simples de comprimento oito ((C_8)) na matriz bipartida de incidência, processando separadamente todos os componentes conexos não isolados. A etapa sucede o censo exato do maior componente (CZ.3-O), sem extrapolar a partir dele.

## Método

Em cada componente:
1. reconstrução das assinaturas compactas CSR dos caminhos simples de comprimento três por par de extremos;
2. ordenação das assinaturas por vértice interno do lado das linhas, do lado das colunas e pelo par exato;
3. processamento de todas as junções candidatas com exclusão prévia dos vértices internos que coincidem com extremos do caminho oposto;
4. aplicação da inclusão-exclusão:
[
N_{\mathrm{disj}}=N_{\mathrm{produto}}-N_{\mathrm{linha}}-N_{\mathrm{coluna}}+N_{\mathrm{ambos}};
]
5. soma por componente e divisão por quatro, pois cada ciclo C8 possui quatro decomposições válidas em dois caminhos de três arestas e as duas arestas cruzadas.

Os primeiros 10.000 resultados de cada execução foram comparados com o oráculo direto de pares de caminhos. Os totais de caminhos, pares de extremos e junções reproduziram os valores globais já auditados.

## Resultado global exato

| Grandeza | Total |
|---|---:|
| Componentes com caminhos | 35.294 |
| Caminhos simples de comprimento 3 | 188.735.227 |
| Pares distintos de extremos | 41.436.748 |
| Junções candidatas processadas | 747.421.394 |
| Produtos após exclusão dos extremos opostos | 718.757.335.758 |
| Pares com vértice interno de linha compartilhado | 49.058.540.994 |
| Pares com vértice interno de coluna compartilhado | 42.747.171.270 |
| Pares com ambos compartilhados | 2.791.731.778 |
| Decomposições válidas em caminhos internamente disjuntos | 629.743.355.272 |
| **Ciclos simples C8 na matriz bipartida inteira** | **157.435.838.818** |

A identidade global fecha exatamente:
[
718.757.335.758
-49.058.540.994
-42.747.171.270
+2.791.731.778
=629.743.355.272.
]
Logo:
[
C_8=629.743.355.272/4
=\boxed{157.435.838.818}.
]

O maior componente contribui com 19.156.096.300 ciclos, resultado previamente certificado em CZ.3-O. Os demais componentes são incluídos agora, sem estimativa estatística.

## Componentes de maior número de junções candidatas

| Junções | Caminhos | Pares de extremos | C8 |
|---:|---:|---:|---:|
| 151.431.985 | 26.626.772 | 6.689.209 | 19.156.096.300 |
| 119.263.072 | 21.885.534 | 5.765.372 | 7.514.389.521 |
| 116.035.868 | 21.813.013 | 4.972.944 | 18.804.173.848 |
| 76.485.379 | 16.483.608 | 3.095.303 | 18.451.760.024 |

## Reprodutibilidade e desempenho

Duas execuções CI independentes concluíram com sucesso:
- Run `49739291903`, job `153223866894`, artifact `16971143537`; ZIP SHA-256 `738b6a80c0f8cbf7b99cc3b9e6e77f35b2a8a7cd8ff4adfe3cb6867e26d0f651`.
- Run `49739298175`, job `153223887150`, artifact `16971138665`; ZIP SHA-256 `b59601b0589a15201845687d6de6e731689ede5e300afe836d60af51744733e7`.

Os dois artefatos concordam em todos os totais inteiros. Cada execução conferiu 10.000 junções com o oráculo direto. Tempo reportado: aproximadamente 209,6 s; pico de RSS: aproximadamente 966.500 KiB. A fonte original foi conferida pelo SHA-256 gzip já homologado na Etapa 583-CC.

## Limites de interpretação

O valor **157.435.838.818** é a contagem exata de ciclos simples C8 no grafo bipartido de incidência completo definido pela fonte auditada. Não é, por si só, um invariante topológico do enlace Borromeano: a passagem à matriz/grafo de incidência não preserva automaticamente toda a informação de coeficientes e marcações sobre (\mathbb F_5). A interpretação topológica exige uma ponte matemática adicional, ainda não estabelecida por este censo combinatório.

**Conclusão:** Etapa 583-CZ.3-P homologada. O censo global exato de C8 está concluído para a matriz de incidência.
