# Etapa 583-CX — estrutura das famílias das 26 classes exatas

**Data:** 16/12/2026  
**Estado:** homologada; CI 49728400052 aprovada; artefato 16967555356 auditado independentemente.

## Resultado principal

A decomposição das 40.709 componentes não triviais em 26 classes exatas revela três tipos topológicos, definidos pelo número ciclomático \\(\\beta=e-(r+c)+1\\):

| Tipo | Classes | Componentes | Participação das componentes | Arestas ponderadas |
|---|---:|---:|---:|---:|
| Árvores (β=0) | 4 | 19.800 | 48,64% | 93.780 |
| Unicíclios (β=1) | 1 | 1.505 | 3,70% | 12.040 |
| Multicíclicos (β≥2) | 21 | 19.404 | 47,67% | 2.878.405 |
| **Total** | **26** | **40.709** | **100%** | **2.984.225** |

O resultado mais marcante é a concentração de arestas: as componentes multicíclicas representam 47,67% do número de componentes, mas concentram 96,45% das arestas.

## Famílias por multiplicidade

| Multiplicidade por classe | Classes | Componentes totais |
|---:|---:|---:|
| 1 | 4 | 4 |
| 35 | 8 | 280 |
| 45 | 1 | 45 |
| 1.365 | 1 | 1.365 |
| 1.505 | 2 | 3.010 |
| 2.485 | 3 | 7.455 |
| 2.870 | 2 | 5.740 |
| 3.010 | 1 | 3.010 |
| 3.735 | 1 | 3.735 |
| 5.235 | 1 | 5.235 |
| 5.415 | 2 | 10.830 |
| **Total** | **26** | **40.709** |

As oito classes de multiplicidade 35 somam 280 componentes, mas são estruturalmente distintas entre si — cada uma é uma classe exata diferente. Multiplicidade alta não significa componente grande: as duas classes de multiplicidade 5.415 têm apenas 5 e 3 vértices, respectivamente.

## As quatro componentes gigantes

As quatro classes de multiplicidade um têm:
- 109.231, 102.743, 76.763 e 50.783 vértices;
- 240.468, 240.668, 183.524 e 126.380 arestas.

Em conjunto, são apenas 4/40.709 componentes (0,00983%), mas reúnem 339.520 vértices (18,72%) e 791.040 arestas (26,51%). Todas são multicíclicas.

## Totais ponderados e auditoria

A ponderação pelas multiplicidades recupera exatamente:
- vértices-linha: 1.026.774;
- vértices-coluna: 787.326;
- vértices totais: 1.814.100;
- arestas: 2.984.225;
- componentes não triviais: 40.709.

O número ciclomático foi recalculado para cada representante conectado e ponderado pela multiplicidade. As três classes topológicas particionam todas as 26 classes e todas as 40.709 componentes. O certificado foi produzido pela CI e inspecionado fora do runner; o ZIP foi recalculado por SHA-256 e os totais globais e subtotais foram conferidos.

## Proveniência

- CI: [49728400052](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49728400052), conclusão success.
- Artefato: 16967555356, `borromean-stage583cx-class-family-structure-f5`.
- SHA-256 do ZIP: `d8f286b7cbb420f600bad07ffbab7c87475751c9ce6a9ea0b30e3729a56094b4`.
- SHA-256 do JSON de entrada 583-CW: `0058146eeb9fdd8d6d4e5251e0bc1a25dcbbfbafaa7e4c55136ab0fa84d50113`.
- SHA-256 do ZIP 583-CW: `e06b7151c29bb468d766c9eff29b25545c3f5d81352faddc4f65c37892468d3e`.
- SHA-256 da fonte original: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- SHA-256 das equações comprimidas: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

## Arquivos

- `scripts/borromean_stage583cx_class_family_structure.py`
- `.github/workflows/verify-stage583cx.yml`
- `certificados/borromean_stage583cx_class_family_structure_f5.json`

## Limites

O número ciclomático e as quantidades tabuladas são invariantes combinatórios dos grafos bipartidos de incidência rotulados sobre F5. A classificação é descritiva da decomposição já certificada e não demonstra equivalência matricial geral, conjugação não linear, levantamento de soluções linearizadas ou equivalência geométrica do sistema de origem.
