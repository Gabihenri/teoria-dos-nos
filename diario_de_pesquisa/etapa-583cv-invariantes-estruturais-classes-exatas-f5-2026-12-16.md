# Etapa 583-CV — invariantes estruturais das classes exatas de componentes

**Data:** 16/12/2026  
**Estado:** execução iniciada; homologação condicionada à auditoria do artefato.

## Pergunta

As 26 classes de isomorfismo exato identificadas na Etapa 583-CU podem ser distinguidas por invariantes combinatórios mais simples, calculáveis diretamente dos grafos bipartidos de incidência rotulados por F5?

## Invariantes investigados

Para cada componente não trivial, o programa calcula:
1. histogramas de graus separados pelos lados linha e coluna;
2. histograma dos rótulos de aresta em F5;
3. histograma conjunto (grau do vértice-linha, grau do vértice-coluna, rótulo F5).

Todos são invariantes necessários sob isomorfismo que preserva bipartição e rótulos. Assinaturas diferentes provam não-isomorfismo; assinaturas iguais não provam isomorfismo.

## Procedimento

O script reconstrói o grafo a partir das equações esparsas auditadas em 583-CC, verifica os hashes de entrada, recalcula a partição 1-WL até estabilização e calcula os invariantes para cada componente não trivial. Os 22 grupos repetidos correspondem às 22 classes confirmadas por VF2 na 583-CU; os quatro fingerprints singleton completam as 26 classes.

## Arquivos

- scripts/borromean_stage583cv_structural_invariants.py
- .github/workflows/verify-stage583cv.yml
- certificados/borromean_stage583cv_structural_invariants_f5.json

## Limites

As assinaturas são invariantes combinatórios exatos, mas não completos: colisões entre classes distintas são possíveis. A etapa não afirma equivalência matricial geral, equivalência não linear, conjugação não linear ou equivalência geométrica. A homologação dependerá da execução CI e da inspeção do certificado produzido.
