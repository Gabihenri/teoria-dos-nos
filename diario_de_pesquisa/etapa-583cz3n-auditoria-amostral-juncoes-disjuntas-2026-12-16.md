# Etapa 583-CZ.3-N — auditoria amostral de junções disjuntas no maior componente

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49738127183`, job `153220065974` — sucesso.  
**Artefato:** `16971052141`; SHA-256 do ZIP: `016e8d71dc97a8ac57fd7656898580aaa109b1c99bca09a1b5161adec3b0bab0`.  
**SHA-256 do JSON interno:** `02915143b82f90576b16281643cdeca667f9efdab041386a124cf262fe4ca56f`.

## Objetivo

Testar, na escala do maior componente da base integral, o cálculo de pares de caminhos de comprimento três que são internamente disjuntos, usando a identidade de inclusão-exclusão homologada em CZ.3-L. A etapa não tenta inferir o total global a partir de uma amostra.

## Componente-alvo

O maior componente em número de caminhos contém:
- 26.626.772 caminhos simples de comprimento três;
- 6.689.209 pares distintos de extremos;
- 151.431.985 junções candidatas entre pares de extremos.

O número de junções candidatas foi recontado pelo predicado exato de cruzamento dos dois extremos e conferiu com o perfil anterior.

## Método

Foi construída a representação CSR compacta por componente, preservando para cada par de extremos os pares de vértices internos. Sobre as 151.431.985 junções candidatas foi feita amostragem reservoir determinística de 100.000 junções, semente 5830313.

Para cada junção amostrada, primeiro foram removidos os caminhos que usam como vértice interno um extremo do outro caminho. Em seguida foram contados:
[
N_{mathrm{válidos}}=N_{mathrm{produto}}-N_{mathrm{linha}}-N_{mathrm{coluna}}+N_{mathrm{ambos}}.
]
O resultado foi comparado, junção a junção, com um oráculo direto que percorre todos os pares de caminhos filtrados e testa explicitamente a disjunção dos dois vértices internos.

## Resultado da amostra

| Grandeza | Resultado |
|---|---:|
| Junções candidatas no componente | 151.431.985 |
| Junções na amostra reservoir | 100.000 |
| Produtos de caminhos após exclusão dos extremos opostos | 56.051.178 |
| Pares que compartilham vértice interno linha | 4.004.967 |
| Pares que compartilham vértice interno coluna | 3.430.653 |
| Pares que compartilham ambos | 221.861 |
| Pares disjuntos pela inclusão-exclusão | **48.837.419** |
| Pares disjuntos pelo oráculo direto | **48.837.419** |
| Comparações diretas de pares de caminhos | 56.051.178 |
| Maior produto bruto em uma junção amostrada | 125.315 |
| Pico de RSS | 546.032 KiB |

A identidade fechou exatamente na amostra:
[
56.051.178-4.004.967-3.430.653+221.861=48.837.419.
]

## Interpretação e limites

A implementação e a identidade coincidem em 100.000 junções selecionadas por reservoir no maior componente. Isso é uma validação amostral e uma medida de custo local, não uma contagem completa do componente. Não se multiplica a média amostral pelo total de junções para fabricar um total: tal estimativa exigiria análise estatística de incerteza e, ainda assim, não substituiria a contagem exata.

**Não foi calculado o total de pares internamente disjuntos do maior componente, dos demais componentes ou da base integral. Também não foi calculado o número global de ciclos (C_8).**

**Conclusão:** Etapa 583-CZ.3-N homologada como auditoria amostral determinística com comparação exata ao oráculo direto, restrita a 100.000 junções do maior componente.
