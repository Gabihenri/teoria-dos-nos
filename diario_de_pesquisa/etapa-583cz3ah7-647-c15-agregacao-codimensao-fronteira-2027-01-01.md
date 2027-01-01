# AH.7.647-C15 — agregação por codimensão de fronteira

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53079710608` — job `164366290940` concluído com sucesso.

## Objetivo

Agregar a partição disjunta de AH.646 pelo número de faces do domínio adaptado incidentes em cada vértice comum, mantendo o sinal de
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]

## Resultado

| Codimensão de fronteira | Assinaturas distintas | Gap positivo | Gap nulo | Gap negativo | Vértices |
|---:|---:|---:|---:|---:|---:|
| 0 (interior) | 1 | 3 | 0 | 0 | 3 |
| 1 | 6 | 12 | 0 | 0 | 12 |
| 2 | 16 | 23 | 2 | 0 | 25 |
| 3 | 17 | 16 | 3 | 1 | 20 |
| 4 | 7 | 3 | 4 | 0 | 7 |
| **Total** | **47** | **57** | **9** | **1** | **67** |

A agregação recupera exatamente os totais globais de AH.646: 57 gaps positivos, 9 nulos e 1 negativo, em 67 vértices e 47 assinaturas distintas.

## Interpretação e limites

- Os 3 vértices interiores têm gap positivo.
- Nos estratos de codimensão 1, os 12 vértices têm gap positivo.
- Os 2 gaps nulos de codimensão 2 aparecem entre 25 vértices.
- O único gap negativo está no estrato de codimensão 3.
- Na codimensão 4, 4 dos 7 vértices têm gap nulo; os outros 3 têm gap positivo.

A distribuição mostra que a diferença de multiplicidade não está restrita a vértices de alta codimensão: aparece também no interior e na fronteira de codimensão 1. A igualdade de multiplicidades concentra-se nos estratos de codimensão 2 a 4, dentro deste conjunto finito.

**Conclusão demonstrada computacionalmente:** a agregação por codimensão é consistente com a partição disjunta de AH.646 e reconcilia todos os 67 vértices.

**Limite:** os dados são apenas dos vértices comuns de posto quatro e das assinaturas de faces do domínio adaptado. Não constituem o poset completo, não determinam as colagens toroidais e não provam equivalência ou não-equivalência topológica global.

## Reprodutibilidade

- Verificador: `verificadores/ah7647_c15_boundary_codimension_aggregation.py`
- Workflow: `.github/workflows/ah7647-c15-boundary-codimension-aggregation.yml`
- CI: `53079710608` — sucesso.
