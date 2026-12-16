# Etapa 583-CZ.3-AA — proveniência das componentes nos pares conjuntos C8

**Data:** 16/12/2026  
**Estado:** certificado AA validado; execução de reprodução ampliada com AC em andamento.

## Objetivo

Associar cada par \((C8_{1,4},C8_{2,3})\) à lista das componentes que o produzem, tornando explícita a partição de componentes por resultado conjunto.

## Execução e certificado

- GitHub Actions: **49765584059**, conclusão `success`.
- Job: **153311048564**, conclusão `success`.
- Commit executado: `82e9828df6f616bb28ae4d0201f8457869d8e313`.
- Artefato: **16982148855**, `borromean-stage583czaa-joint-component-membership`.
- SHA-256 do ZIP: `80ea71713e629967371a168c63b322e964e0234522bda6387d4b0d2358e93ebd`.
- SHA-256 do JSON extraído: `9cda5f0de29b7c7eb50ec716a813150b7e1214cf2c5041e49dbb5301ddf3bc9a`.
- Rótulo interno confirmado: `583-CZ.3-AA-component-provenance-joint-C8`.
- Estado interno: `passed`.

## Auditoria independente do artefato

O JSON foi extraído e reanalisado fora do runner:
- 22 pares conjuntos;
- 35.294 componentes com caminhos;
- 35.294 raízes listadas, todas distintas;
- soma das multiplicidades = 35.294;
- em cada par, `component_count` coincide com o comprimento da lista de raízes;
- todos os valores `gcd` coincidem com o máximo divisor comum recalculado;
- partição das raízes completa e sem sobreposição;
- totais C8: **157.435.838.818**;
- classe \(\{1,4\}\): **98.306.121.241**;
- classe \(\{2,3\}\): **59.129.717.577**;
- dominância por componente: 20.909 para \(\{1,4\}\), zero para \(\{2,3\}\), 14.385 empates.

Os quatro valores agregados e as 22 multiplicidades reproduzem o censo Z. O certificado não transforma a raiz DSU em identificador canônico: ela é usada somente como chave operacional para referenciar a componente dentro desta execução.

## Interpretação e limites

O certificado estabelece proveniência operacional dos pares C8 para as componentes do grafo bipartido de incidência construído a partir da matriz rotulada sobre \(\mathbb F_5\). A lista de raízes permite cruzamentos com outras análises que reconstruam a mesma matriz e a mesma convenção DSU, mas não constitui uma rotulagem intrínseca dos grafos.

Esta etapa não demonstra que C8 seja invariante sob isomorfismo abstrato dos grafos rotulados; essa é precisamente a questão da Etapa AC. Também não demonstra equivalência matricial geral, equivalência geométrica ou invariante topológico do enlace de Borromeu.

## Arquivos

- Código: `scripts/borromean_stage583czaa_component_membership.cpp`
- Workflow: `.github/workflows/verify-stage583czaa.yml`
- Certificado: artefato CI `16982148855`.
