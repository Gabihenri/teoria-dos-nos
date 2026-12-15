# Etapa 249 — Contagem espacial dos rótulos triangulares na Figura 2.3(b) — 15/12/2026

## 1. Fonte examinada

A Figura 2.3(b) foi inspecionada diretamente na página 5 do PDF de Ibarra, Mathews e Purcell. A imagem em resolução de página permite distinguir os rótulos repetidos que a extração textual linear mistura.

Fonte: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, Figura 2.3(b), p. 5; Tabela 2.2, p. 4.
PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. Contagem por rótulo

A figura contém 24 regiões triangulares rotuladas. Cada um dos oito rótulos de tetraedro ocorre três vezes:
| Rótulo normalizado | Tetraedro | Ocorrências triangulares na figura |
|---|---:|---:|
| Δ₁¹ | 0 | 3 |
| Δ₂¹ | 1 | 3 |
| Δ₃¹ | 2 | 3 |
| Δ₄¹ | 3 | 3 |
| Δ₁² | 4 | 3 |
| Δ₂² | 5 | 3 |
| Δ₃² | 6 | 3 |
| Δ₄² | 7* | 3 |
| **Total** | **8** | **24** |

* O rótulo Δ₄² para t=7 é a normalização corrigida da Etapa 248: a última linha da Tabela 2.2 imprime Δ₄¹ duplicadamente, enquanto a Figura 2.3(b) mostra Δ₄².

A contagem 3 por tetraedro coincide com a descrição combinatória: cada tetraedro tem três vértices locais 1,2,3 na cúspide da strand e, portanto, contribui com três triângulos no link.

## 3. O que a contagem resolve

A Figura 2.3(b) não usa um rótulo por tetraedro apenas uma vez. Ela repete o mesmo rótulo de tetraedro em suas três regiões triangulares de link. Logo, cada ocorrência visual de Δᵢʲ pode ser tratada como uma das três ocorrências locais associadas ao tetraedro t.

Isso reduz o problema restante a uma correspondência entre:
- as três posições triangulares da figura com rótulo Δᵢʲ;
- os três índices locais v=1,2,3 no tetraedro t.

A contagem valida a cardinalidade das fibras do mapa “triângulo da cúspide → tetraedro de origem”: cada fibra tem cardinalidade 3.

## 4. O que permanece em aberto

A contagem, isoladamente, não identifica qual das três regiões de um mesmo rótulo é (t,1), (t,2) ou (t,3). Para isso, ainda é preciso transcrever os três cantos de cada triângulo e as identificações de seus lados, comparando-os com os mapas de face da Tabela 2.2.

Também não foram construídos edge-paths para μ ou λ. As setas da figura continuam sendo direções geométricas, não uma transcrição combinatória de ciclos.

## 5. Classificação

- **Observação visual confirmada:** 24 regiões triangulares rotuladas na Figura 2.3(b), três ocorrências por rótulo de tetraedro.
- **Consistência combinatória:** 8 tetraedros × 3 vértices locais da strand = 24 triângulos.
- **Normalização documental:** Δ₄² ↔ t=7 permanece corrigida pelo confronto entre Figura 2.3(b) e Tabela 2.2, conforme Etapa 248.
- **Não realizado:** correspondência das três ocorrências com v=1,2,3, isomorfismo marcado, ciclos periféricos e interseção μ·λ.

A etapa estabelece uma verificação de multiplicidade e não reivindica resultado novo.
