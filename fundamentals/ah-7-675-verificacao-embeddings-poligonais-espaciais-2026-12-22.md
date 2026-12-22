# AH.7.675 — verificação conservadora de embeddings poligonais espaciais

**Data:** 22/12/2026  
**Branch:** main

## Motivação

Os certificados R1/R2/R3 existentes verificam configurações diagramáticas planas. Eles não verificam uma família contínua de embeddings espaciais, necessária para sustentar uma isotopia ambiente. AH.675 estabelece uma camada geométrica espacial exata, sem declarar que já existe uma isotopia.

## Implementação

Criados:
- `scripts/verify_spatial_polygonal_embedding.py`
- `scripts/tests/test_spatial_polygonal_embedding.py`

A estrutura `SpatialPolygonalLink` representa componentes poligonais em coordenadas racionais 3D. A função `spatial_embedding_errors` verifica:
- número de componentes e indicadores de fechamento;
- quantidade mínima de vértices;
- segmentos de comprimento não nulo;
- ausência de retrocesso colinear em segmentos adjacentes;
- ausência de vértices compartilhados proibidos entre segmentos não adjacentes;
- separação certificada entre pares não adjacentes quando o produto misto escalar é não nulo.

Para direções (u,v) e deslocamento (w), usa-se
[
[u,v,w]=u\cdot(v\times w).
]
Se esse produto é não nulo, as retas suporte são reversas (skew), logo não se intersectam. O cálculo é exato em `Fraction`.

## Conservadorismo e limites

Se o produto misto é zero, o par é classificado como **inconclusivo/rejeitado**, não como interseção real. Isso inclui pares coplanares disjuntos e paralelos disjuntos. A restrição é deliberada para evitar falsos certificados positivos.

A rotina não certifica ainda todos os pares de segmentos coplanares disjuntos, não valida uma isotopia parametrizada e não prova que uma sequência de configurações seja um caminho de embeddings. Também não substitui uma verificação completa de interseção em 3D.

## Testes

Cinco testes cobrem:
1. segmentos não adjacentes com retas suporte reversas;
2. segmentos coplanares disjuntos rejeitados conservadoramente;
3. vértice compartilhado proibido;
4. segmento de comprimento zero;
5. retrocesso colinear adjacente.

**Classificação:** certificado parcial e conservador de separação espacial para instâncias racionais. Não é certificado de isotopia ambiente. G2 permanece sem homologação.

## CI

CI **Verify oriented tangle transcription #87**, execução `51062968534`, job `157663760995`: `Ran 114 tests in 0.027s`, `OK`, conclusão `success`.
