# Etapa AH.7.661-C15 — diagnóstico das classes residuais de vizinhança dos hiperplanos

**Data:** 01/01/2027  
**Estado:** Verificado computacionalmente; homologado por CI.  
**Verificador:** `verificadores/ah7661_c15_residual_plane_neighborhood_diagnostics.py`  
**Workflow:** `53084724062` — sucesso.

## Objetivo

Explicar as classes não unitárias encontradas em AH.660, distinguindo coincidência de vizinhança por ausência de incidência com vértices de posto quatro de uma simetria geométrica genuína.

## Resultados

No arranjo transportado, 56 hiperplanos geométricos distintos distribuem-se em 19 classes de vizinhança completa: 18 classes unitárias e uma classe de 38 hiperplanos. Essa classe de 38 tem vizinhança comum de cardinalidade zero; nenhum de seus membros é hiperplano de fronteira.

No arranjo padrão, 36 hiperplanos distribuem-se em 29 classes: 28 unitárias e uma classe de 8 hiperplanos. A classe de 8 também tem vizinhança de cardinalidade zero e nenhum membro é de fronteira.

As classes unitárias têm vizinhanças não vazias. As verificações confirmam que cada hiperplano deduplicado pertence a exatamente uma classe.

## Interpretação e ressalvas

As grandes classes residuais não representam, com base nesses dados, famílias de hiperplanos geometricamente coincidentes: a deduplicação já os separou. Tampouco demonstram automorfismos. A explicação combinatória imediata é que todos os membros da classe não unitária têm a mesma vizinhança vazia no conjunto de vértices de posto quatro considerado.

A ausência de vértices de posto quatro incidentes não permite concluir que os hiperplanos não intersectem o domínio, que sejam redundantes, ou que não tenham interseções de posto inferior. Essas possibilidades exigem auditoria própria dos estratos de dimensão menor e da geometria do recorte.

## Verificação

A CI `53084724062` terminou com sucesso. O log confirma:
- transportado: histograma de classes `{1: 18, 38: 1}`; classe grande com 0 vértices incidentes e 0 planos de fronteira;
- padrão: histograma `{1: 28, 8: 1}`; classe grande com 0 vértices incidentes e 0 planos de fronteira;
- cobertura integral das classes, com `PASS`.

Não se infere equivalência topológica, redundância geométrica, nem grupo de automorfismos.
