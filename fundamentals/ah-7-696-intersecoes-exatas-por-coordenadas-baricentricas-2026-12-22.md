# AH.7.696 — interseções exatas por coordenadas baricêntricas

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Resolver pares de tetraedros sem vértices combinatórios comuns que permanecem inconclusivos no teste SAT estrito. A ausência de eixo separador não é usada como prova de interseção.

## Formulação

Dois tetraedros convexos (T=operatorname{conv}(p_0,ldots,p_3)) e (S=operatorname{conv}(q_0,ldots,q_3)) se intersectam se e somente se existem pesos baricêntricos não negativos tais que

\[
\lambda_i\ge0,\quad \mu_j\ge0,\quad \sum_i\lambda_i=1,\quad \sum_j\mu_j=1,\quad \sum_i\lambda_i p_i=\sum_j\mu_j q_j.
\]

Isso é um sistema linear racional com oito variáveis e cinco igualdades. Se é viável, há uma solução básica viável com no máximo cinco variáveis básicas positivas. Enumeramos todos os subconjuntos de cinco colunas (no máximo 56), resolvemos cada sistema quadrado por eliminação gaussiana racional e verificamos não negatividade e as igualdades originais.

Se nenhum sistema básico produz solução admissível, o sistema de interseção é inviável e os tetraedros são disjuntos. Se uma solução é encontrada, ela fornece pesos e um ponto de interseção exato.

## Implementação

- `scripts/audit_tetrahedron_exact_barycentric_intersection.py` — enumeração exata de bases e reconstrução de testemunha.
- `scripts/audit_join_ball_pair_inventory.py` — aplica o teste aos pares sem vértices comuns e registra `intersection_status` e testemunha quando há interseção.
- `scripts/tests/test_tetrahedron_exact_barycentric_intersection.py` — casos disjuntos, com interseção e tangência pontual.
- Workflow de CI atualizado.

## Limites

A etapa resolve a interseção geométrica de pares disjuntos combinatoriamente. Ela não classifica por si só se a interseção de pares com vértices comuns é exatamente o simplex compartilhado ou se é maior; esse controle permanece nos critérios de face/aresta/vértice. Também não prova que a união global seja uma 3-bola embutida nem demonstra isotopia ambiente R1.

## CI

CI **Verify oriented tangle transcription**, execução `51070945623`, job `157691066676`: `Ran 166 tests in 0.325s`, `OK`, conclusão `success`. A execução anterior falhou porque a fixture de tangência não compartilhava o ponto indicado; a fixture foi corrigida para compartilhar a origem, e a execução seguinte passou.