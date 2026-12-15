# Etapa 245 — Correspondência dos rótulos Δᵢʲ com os tetraedros — 15/12/2026

## 1. Fonte primária

Foram confrontadas a Figura 2.3(b) e a Tabela 2.2 do artigo de Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, p. 4–5.

PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A Figura 2.3(b) rotula os triângulos do toro da cúspide da strand por símbolos Δᵢʲ. A Tabela 2.2 associa cada rótulo de tetraedro a um índice numérico t e fornece os quatro mapas de face desse tetraedro.

## 2. Correspondência inequívoca

| Rótulo | Tetraedro t |
|---|---:|
| Δ₁¹ | 0 |
| Δ₂¹ | 1 |
| Δ₃¹ | 2 |
| Δ₄¹ | 3 |
| Δ₁² | 4 |
| Δ₂² | 5 |
| Δ₃² | 6 |
| Δ₄² | 7 |

Assim, cada triângulo da Figura 2.3(b) que traz o rótulo Δᵢʲ pode ser associado sem ambiguidade ao tetraedro t correspondente acima.

Cada tetraedro tem quatro vértices ideais. Pela identificação das cúspides estabelecida nas etapas anteriores, o vértice local 0 pertence a uma das cúspides de crossing circle, enquanto os vértices locais 1,2,3 pertencem à cúspide da strand. Portanto, cada tetraedro contribui com exatamente três triângulos para o toro da strand, indexados por (t,1), (t,2), (t,3).

## 3. O que a correspondência resolve — e o que não resolve

**Resolvido:** a parte t do índice (t,v) de cada ocorrência triangular pode ser lida diretamente do rótulo Δᵢʲ da Figura 2.3(b), usando a tabela acima.

**Ainda não resolvido:** o rótulo Δᵢʲ não distingue, sozinho, qual das três ocorrências do mesmo tetraedro está sendo mostrada, isto é, não identifica v=1,2,3. Para obter v, é necessário identificar qual vértice truncado/canto geométrico da figura corresponde a cada vértice local do tetraedro.

A Figura 2.1(c) mostra o octaedro truncado com os rótulos geométricos r,r′,p,x,y, mas não apresenta uma tabela que associe explicitamente cada canto triangular desenhado ao índice local 1,2,3 da numeração Regina. A construção textual (remoção de uma aresta entre vértices ideais da strand e stellation) explica a origem da triangulação, mas também não imprime essa bijeção local.

## 4. Consequência para a reconstrução

A comparação entre os dois modelos pode agora ser organizada em duas etapas separadas:

1. **Tetraedro de origem:** determinado pela bijeção Δᵢʲ ↔ t acima.
2. **Vértice local de origem:** ainda requer uma correspondência marcada entre os cantos geométricos da Figura 2.1(c)/2.3(b) e os índices locais v=1,2,3.

Isso reduz a ambiguidade: não precisamos mais descobrir qual tetraedro gerou cada triângulo; resta determinar qual dos três vértices da strand o gerou.

## 5. Auditoria computacional

O script `scripts/borromean_strand_cusp_link.py` foi atualizado para registrar explicitamente a bijeção entre os rótulos da figura e os índices dos tetraedros e verificar que os oito valores são distintos e cobrem {0,…,7}. O script mantém as verificações anteriores de 24 triângulos, 8 classes de arestas ideais, 72 incidências laterais recíprocas e perfil de valências (6,6,6,6,8,8,16,16).

A atualização do script foi registrada no GitHub. Não foi executada nesta etapa uma verificação Python local ou CI; a asserção adicionada está no arquivo, mas não deve ser descrita como teste executado.

## 6. Conclusão

A associação Δᵢʲ ↔ t está agora explícita e determinada pela Tabela 2.2. A associação v=1,2,3 ↔ cada canto geométrico permanece em aberto. Não foram construídos ciclos periféricos nem calculada a interseção μ·λ no complexo semissimplicial.

Esta é uma redução combinatória verificável do problema de correspondência, não uma alegação de resultado original.
