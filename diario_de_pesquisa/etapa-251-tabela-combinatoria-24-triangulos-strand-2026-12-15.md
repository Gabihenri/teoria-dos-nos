# Etapa 251 — Tabela combinatória explícita dos 24 triângulos da cúspide da strand — 15/12/2026

## 1. Objetivo

Executar de forma independente a reconstrução por união das arestas ideais induzida pelos 32 mapas de faces da Tabela 2.2 e explicitar, para cada ocorrência (t,v), as três classes globais que formam seus cantos.

Fonte dos dados: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, Tabela 2.2, p. 4.
PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A normalização do rótulo do tetraedro 7 segue a ressalva da Etapa 248: a tabela impressa duplica Δ₄¹ na última linha; a Figura 2.3(b) sustenta a leitura corrigida Δ₄².

## 2. Convenção de leitura

Para cada tetraedro t e vértice ideal local v∈{1,2,3} pertencente à cúspide da strand, o triângulo de link tem três cantos indexados pelos outros vértices locais w≠v. O canto correspondente a w é a classe global da aresta ideal {v,w} no quociente dos tetraedros.

A notação da tabela abaixo é:
\[
(t,v):\quad w=0\mapsto C_i,\quad w=1\mapsto C_j,\quad\ldots
\]
O valor C_k é um dos oito vértices do link (classes globais de arestas ideais), não um rótulo geométrico r,r′,x,y,p.

## 3. Tabela reconstruída

| t | v | Cantos: w ↦ classe C |
|---:|---:|---|
| 0 | 1 | 0→C₀, 2→C₂, 3→C₃ |
| 0 | 2 | 0→C₀, 1→C₂, 3→C₄ |
| 0 | 3 | 0→C₁, 1→C₃, 2→C₄ |
| 1 | 1 | 0→C₀, 2→C₃, 3→C₄ |
| 1 | 2 | 0→C₁, 1→C₃, 3→C₂ |
| 1 | 3 | 0→C₁, 1→C₄, 2→C₂ |
| 2 | 1 | 0→C₁, 2→C₂, 3→C₅ |
| 2 | 2 | 0→C₁, 1→C₂, 3→C₄ |
| 2 | 3 | 0→C₀, 1→C₅, 2→C₄ |
| 3 | 1 | 0→C₀, 2→C₄, 3→C₂ |
| 3 | 2 | 0→C₁, 1→C₄, 3→C₅ |
| 3 | 3 | 0→C₀, 1→C₂, 2→C₅ |
| 4 | 1 | 0→C₆, 2→C₄, 3→C₃ |
| 4 | 2 | 0→C₆, 1→C₄, 3→C₂ |
| 4 | 3 | 0→C₇, 1→C₃, 2→C₂ |
| 5 | 1 | 0→C₆, 2→C₃, 3→C₂ |
| 5 | 2 | 0→C₇, 1→C₃, 3→C₄ |
| 5 | 3 | 0→C₇, 1→C₂, 2→C₄ |
| 6 | 1 | 0→C₇, 2→C₄, 3→C₅ |
| 6 | 2 | 0→C₇, 1→C₄, 3→C₂ |
| 6 | 3 | 0→C₆, 1→C₅, 2→C₂ |
| 7 | 1 | 0→C₆, 2→C₂, 3→C₄ |
| 7 | 2 | 0→C₇, 1→C₂, 3→C₅ |
| 7 | 3 | 0→C₆, 1→C₄, 2→C₅ |

## 4. Verificações da reconstrução

A reconstrução independente dos mapas de face produz:
- 8 classes globais de arestas ideais C₀,…,C₇;
- 24 triângulos (t,v);
- 3 cantos por triângulo, totalizando 72 incidências de canto;
- 72 incidências laterais dirigidas, pareadas em 36 arestas do link;
- classes recíprocas de lados conforme os mapas de face da Tabela 2.2.

Esta etapa explicita a tabela de cantos que o script existente já imprime ao executar. A tabela foi recalculada nesta etapa por uma implementação independente do mesmo procedimento de union-find; isso não equivale a executar o arquivo Python no repositório nem a obter um resultado de CI.

## 5. Limite decisivo

A tabela acima é uma descrição do link combinatório em índices locais Regina. Ela ainda não fornece a correspondência entre:
- C₀,…,C₇ e os rótulos geométricos r,r′,x,y,p;
- cada ocorrência (t,v) e sua posição específica na Figura 2.3(b);
- as sequências ordenadas de arestas que representam μ e λ.

Portanto, não se declara construído o isomorfismo marcado com a figura nem se calcula μ·λ. A próxima etapa deverá confrontar esta tabela com uma transcrição de incidências geométricas da figura, sem confundir classes C_k com os cinco rótulos visuais.

## 6. Classificação

- **Resultado computacional reproduzível nesta etapa:** tabela explícita de 24 triângulos e suas classes de canto, derivada dos face pairings da Tabela 2.2.
- **Consistência com etapas anteriores:** 8 classes globais e 24 triângulos; o perfil de valências previamente reportado não foi recalculado aqui.
- **Não realizado:** identificação geométrica das classes, isomorfismo marcado, ciclos periféricos e produto de interseção.
- **Sem alegação de novidade:** reconstrução combinatória específica de uma triangulação publicada.

Esta tabela é a base concreta para o próximo teste de correspondência.
