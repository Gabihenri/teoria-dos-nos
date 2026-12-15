# Etapa 248 — Errata na rotulagem da última linha da Tabela 2.2 — 15/12/2026

## 1. Achado documental

A inspeção visual direta da página 4 do artigo de Ibarra, Mathews e Purcell revela uma inconsistência que passou despercebida na Etapa 245.

Na Tabela 2.2, as sete primeiras linhas apresentam os rótulos:
\[
\Delta^1_1,\Delta^1_2,\Delta^1_3,\Delta^1_4,
\Delta^2_1,\Delta^2_2,\Delta^2_3.
\]
A última linha, associada ao tetraedro numérico 7, aparece impressa novamente como \(\Delta^1_4\), duplicando o rótulo da quarta linha e deixando ausente \(\Delta^2_4\).

A Figura 2.3(b), na página 5, usa o rótulo \(\Delta^2_4\) entre os triângulos da cúspide da strand. A estrutura da tabela, com tetraedros numerados 0 a 7, também mostra que a última linha é o tetraedro 7.

Fonte primária: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, Tabela 2.2, p. 4, e Figura 2.3(b), p. 5.
PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. Correção necessária

A correspondência utilizada no código,
\[
\Delta^2_4\longmapsto t=7,
\]
não deve ser descrita como uma bijeção fornecida literalmente pela Tabela 2.2. A formulação rigorosa é:

- A Tabela 2.2 associa explicitamente o índice numérico 7 à última linha, mas imprime nela um rótulo duplicado \(\Delta^1_4\).
- A Figura 2.3(b) apresenta \(\Delta^2_4\) na posição correspondente ao último tetraedro.
- Portanto, identificar \(\Delta^2_4\) com \(t=7\) é uma correção editorial inferida pelo confronto entre as duas figuras/tabela, não uma leitura literal e sem ressalvas da tabela.

A tabela de trabalho permanece:
| Rótulo corrigido | Tetraedro t | Base documental |
|---|---:|---|
| \(\Delta^1_1\) | 0 | Tabela 2.2 |
| \(\Delta^1_2\) | 1 | Tabela 2.2 |
| \(\Delta^1_3\) | 2 | Tabela 2.2 |
| \(\Delta^1_4\) | 3 | Tabela 2.2 |
| \(\Delta^2_1\) | 4 | Tabela 2.2 |
| \(\Delta^2_2\) | 5 | Tabela 2.2 |
| \(\Delta^2_3\) | 6 | Tabela 2.2 |
| \(\Delta^2_4\) | 7 | Tabela 2.2 + Figura 2.3(b), com correção da duplicação tipográfica |

## 3. Impacto sobre etapas anteriores

A conclusão computacional de que os oito tetraedros são numerados 0,…,7 não muda. A linha de face-pairings do tetraedro 7 também não muda. O mapa usado no script \(\texttt{FIGURE\_LABEL\_TO\_TETRAHEDRON}\) continua sendo o mapa de trabalho correto para comparar a Figura 2.3(b) com a tabela de Regina.

O que muda é a força da justificativa: a Etapa 245 exagerou ao dizer que a bijeção era determinada sem ambiguidade pela Tabela 2.2. A partir desta errata, toda referência à correspondência \(\Delta^2_4\leftrightarrow 7\) deve mencionar a inconsistência tipográfica e a confirmação cruzada pela Figura 2.3(b).

A Etapa 247 também deve ser lida com essa ressalva: o rótulo da última classe de triângulos está normalizado para \(\Delta^2_4\), não copiado literalmente da última linha da tabela.

## 4. Limites

Esta correção não identifica os índices locais \(v=1,2,3\) dos três triângulos de cada tetraedro. Tampouco produz edge-paths periféricos \(\mu,\lambda\) ou calcula sua interseção no complexo semissimplicial.

## 5. Classificação

- **Observação documental confirmada:** duplicação de \(\Delta^1_4\) na última linha impressa da Tabela 2.2.
- **Correção editorial fortemente sustentada:** a última linha deve ser lida como \(\Delta^2_4\), conforme a Figura 2.3(b) e o índice numérico 7.
- **Dados combinatórios preservados:** face pairings e numeração t=0,…,7.
- **Não realizado:** auditoria com os autores/errata oficial; identificação dos cantos locais; ciclos periféricos.

Esta etapa corrige explicitamente uma afirmação excessiva da Etapa 245. Não é alegação de novidade matemática.
