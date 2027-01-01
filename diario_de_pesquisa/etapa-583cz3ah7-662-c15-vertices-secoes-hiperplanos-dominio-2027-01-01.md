# Etapa AH.7.662-C15 — vértices das seções dos hiperplanos no domínio

**Data:** 01/01/2027  
**Estado:** Verificado computacionalmente; homologado por CI.  
**Verificador:** `verificadores/ah7662_c15_hyperplane_domain_section_vertices.py`  
**Workflow:** `53084874683` — sucesso.

## Objetivo

Auditar os hiperplanos sem incidência com vértices de posto quatro, determinando se ainda interceptam o cubo adaptado fechado. Para cada hiperplano, foram enumeradas as interseções exatas com triplas de facetas da fronteira do domínio.

## Resultados

**Arranjo transportado**
- 56 hiperplanos geométricos distintos.
- Histograma do número de vértices da seção no domínio: `{0: 38, 4: 2, 8: 14, 12: 2}`.
- Os 38 hiperplanos sem vértices de posto quatro têm todos zero vértices na seção com o domínio.

**Arranjo padrão**
- 36 hiperplanos geométricos distintos.
- Histograma: `{0: 9, 1: 1, 2: 3, 3: 2, 4: 2, 8: 14, 9: 1, 10: 1, 12: 3}`.
- Os 8 hiperplanos sem vértices de posto quatro também têm zero vértices na seção com o domínio.

## Interpretação e ressalvas

Como o domínio é um politopo compacto e convexo, uma seção não vazia por um hiperplano é também um politopo compacto e tem ao menos um vértice. A enumeração exata de todas as interseções com triplas de facetas do cubo adaptado permite concluir, dentro do modelo de recorte usado, que os 38 hiperplanos transportados e os 8 padrão sem vértices de posto quatro não interceptam o domínio fechado.

Isso explica as classes de vizinhança vazia identificadas em AH.661: não se trata apenas de falta de incidência com vértices do arranjo; esses hiperplanos não atingem o domínio recortado. A conclusão é relativa ao domínio adaptado fechado e aos hiperplanos deduplicados definidos nas etapas anteriores. Não é uma afirmação sobre seus prolongamentos fora do domínio, nem sobre topologia global ou equivalência entre os arranjos.

## Verificação

A CI `53084874683` terminou com sucesso. O log confirma os histogramas, zero seções não vazias entre os hiperplanos sem incidência de posto quatro e a mensagem `PASS`.
