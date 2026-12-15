# Etapa 229 — Truncamento ideal e as três superfícies de cúspide — 15/12/2026

## 1. Objetivo

A Etapa 228 registrou a triangulação ideal de oito tetraedros e auditou os emparelhamentos de faces. Nesta etapa construímos combinatoriamente os links dos vértices ideais. Cada link é a superfície que aparece ao truncar a correspondente cúspide; assim obtemos uma descrição triangulada explícita da fronteira do núcleo compacto.

## 2. Construção do link de cada vértice ideal

Para cada tetraedro ideal Δ_t e cada vértice ideal v, introduzimos um triângulo (t,v). Seus três vértices são os germes das arestas que partem de v, e seus três lados correspondem às faces de Δ_t que contêm v.

Se uma face f de Δ_t é colada a uma face f' de Δ_t' pela permutação φ, então, para cada v∈f:
- o lado do triângulo (t,v) correspondente a f é colado ao lado de (t',φ(v)) correspondente a f';
- os dois extremos desse lado são identificados segundo a restrição de φ.

Essa regra é a construção combinatória do link do vértice ideal. Ela usa apenas os emparelhamentos de faces da Tabela 2.2 de Ibarra–Mathews–Purcell, já transcritos e auditados na Etapa 228.

## 3. Resultado da construção

Os 32 cantos dos oito tetraedros produzem 32 triângulos de cúspide. O quociente pelas colagens de lados tem exatamente três componentes conexas, com a seguinte contagem:

| Cúspide | Triângulos F | Arestas E | Vértices V | χ=V−E+F |
|---|---:|---:|---:|---:|
| 1 | 4 | 6 | 2 | 0 |
| 2 | 4 | 6 | 2 | 0 |
| 3 | 24 | 36 | 12 | 0 |

A ordem das componentes na tabela é a ordem computacional das classes de vértices ideais, não uma identificação com os rótulos geométricos das três componentes do enlace. A literatura identifica as duas cúspides de crossing circles como regiões de quatro tetraedros cada; a terceira é a cúspide da strand, formada pelos 24 cantos restantes.

Cada uma das 48 classes de arestas do link contém exatamente dois lados locais. Além disso, o script verifica os links de todos os 16 vértices da triangulação de fronteira: cada link de vértice é um único ciclo. Portanto, as três componentes são superfícies trianguladas fechadas, sem singularidades de vértice.

A orientação das superfícies é induzida pela orientação coerente da triangulação tridimensional. Sendo cada componente conexa, fechada, orientável e de característica de Euler zero, cada uma é um toro:
\[
\partial \overline M \cong T^2\sqcup T^2\sqcup T^2.
\]

## 4. Auditoria computacional exata

O script scripts/borromean_cusp_truncation_audit.py:
1. relê os 32 emparelhamentos de faces e confirma a reciprocidade das aplicações;
2. constrói as identificações dos vértices e arestas dos triângulos de cúspide por estruturas disjoint-set;
3. verifica as três componentes e as contagens (F,E,V)=(4,6,2),(4,6,2),(24,36,12);
4. verifica que cada lado de fronteira é colado exatamente a outro lado;
5. constrói os links combinatórios dos 16 vértices da superfície e confirma que cada um é um ciclo conectado;
6. verifica χ=0 em cada componente.

A execução local do script terminou com código de saída zero e todas as asserções passaram.

## 5. Correção de escopo: o que ainda não foi triangulado

A construção acima triangula integralmente as três superfícies de fronteira que surgem do truncamento dos vértices ideais. Ela **não** constrói ainda uma triangulação simplicial global do núcleo compacto tridimensional M̄.

Para isso ainda é necessário truncar cada tetraedro em três dimensões, subdividir os poliedros truncados e compatibilizar as subdivisões em todas as faces coladas. A subdivisão baricêntrica do complexo celular resultante é uma opção segura, mas precisamos construir explicitamente suas células e mapas antes de afirmar que temos um complexo simplicial ordenado.

Consequentemente, Alexander–Whitney ainda não foi aplicado e nenhum produto cup ou de Massey foi calculado em nível de cochains nesta etapa.

## 6. Relação com a literatura

Ibarra, Mathews e Purcell descrevem a triangulação de oito tetraedros, sua Tabela 2.2 e as três triangulações de cúspide na Figura 2.3. O texto também afirma que cada cúspide de crossing circle é encontrada em quatro tetraedros. Nossa contagem independente 4,4,24 confirma exatamente essa descrição.

Referência:
- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, seção 2.1, Tabela 2.2 e Figura 2.3, arXiv:2504.09901.

A triangulação é importada da literatura; a construção de links e as verificações combinatórias aqui registradas são uma auditoria computacional reproduzível, não uma reivindicação de novidade topológica.

## 7. Próxima etapa

Etapa 230 — construir o núcleo compacto tridimensional por truncamento de cada tetraedro ideal. Gerar explicitamente os poliedros truncados, as identificações de suas faces hexagonais e as triangulações das faces triangulares de fronteira. Em seguida, aplicar uma subdivisão baricêntrica global e verificar a cadeia de fronteira e a característica de Euler. Só então teremos a estrutura simplicial necessária para definir Alexander–Whitney sem ambiguidade.


## 8. Nota de auditoria bibliográfica

A fonte primária consultada nesta etapa confirma a versão arXiv:2504.09901, submetida em 14/04/2025, e o conteúdo da seção 2.1, Tabela 2.2 e Figura 2.3. Não localizamos, nesta verificação, evidência primária suficiente para afirmar que o artigo tenha sido publicado online no *Canadian Journal of Mathematics* em 14/12/2026. A afirmação de publicação com essa data, incluída no registro da Etapa 228, deve ser considerada não verificada e não será repetida como fato. Até confirmação editorial independente, citamos apenas a versão arXiv.
