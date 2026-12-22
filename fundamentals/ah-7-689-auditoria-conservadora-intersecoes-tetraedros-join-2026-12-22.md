# AH.7.689 — auditoria conservadora das interseções entre tetraedros do join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Avançar da não degenerescência individual (AH.688) para uma primeira auditoria de pares de tetraedros. A meta é detectar quando duas células que compartilham uma face triangular estão em lados opostos do plano dessa face.

## Critério exato para pares que compartilham uma face

Se dois tetraedros compartilham os vértices (a,b,c), sejam (d) e (e) os vértices opostos. Calculamos
[
Delta_d=det(d-a,b-a,c-a),qquad
Delta_e=det(e-a,b-a,c-a).
]
Se (Delta_dDelta_e<0), os vértices opostos estão em lados estritamente opostos do plano comum. Como os tetraedros são não degenerados, sua interseção é exatamente a face triangular comum.

Se o produto é positivo, há sobreposição local do mesmo lado e o par é rejeitado. Se algum determinante é zero, o caso é inconclusivo.

## Pares que compartilham menos de três vértices

A auditoria não tenta inferir a interseção geométrica apenas a partir de vértices comuns. Esses pares são marcados como inconclusivos. Isso é deliberadamente conservador: não se afirma que a interseção seja apenas a aresta ou o vértice comum.

## Implementação

Criados:
- `scripts/audit_join_tetrahedron_pair_incidence.py`
- `scripts/tests/test_join_tetrahedron_pair_incidence.py`

Atualizado o workflow para incluir o módulo e os testes. O relatório separa:
- número total de pares;
- pares que compartilham uma face;
- pares com interseção facial certificada;
- pares inconclusivos;
- pares de face no mesmo lado.

## Limite matemático

Mesmo que todos os pares que compartilham uma face sejam certificados, os pares que compartilham somente uma aresta ou vértice ainda precisam ser analisados. A etapa não prova que a união de tetraedros seja uma 3-bola geometricamente embutida. Não prova isotopia R1 e não altera o estado de G2.

## CI

CI **Verify oriented tangle transcription**, execução `51067436965`, job `157679061413`: `Ran 149 tests in 0.040s`, `OK`, conclusão `success`.
