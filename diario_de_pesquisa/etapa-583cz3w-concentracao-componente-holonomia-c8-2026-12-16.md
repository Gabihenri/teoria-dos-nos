# Etapa 583-CZ.3-W — concentração componente a componente da holonomia C8

**Data:** 16/12/2026  
**Estado:** homologada após duas execuções independentes aprovadas.

## Objetivo

Quantificar a concentração da contagem ponderada de ciclos C8 entre as componentes conexas da matriz rotulada, complementando o censo global e o ranking componente a componente da Etapa 583-CZ.3-V.

## Execuções independentes

- Primeira execução: workflow `49750621645`, commit `fa8a0319675c1465a7b0984762199882d421bbb6`, artefato `16976713860`, SHA-256 `e73395f1a6c8cbe15f13f6ff5751fbf9ab23461f56399f6e2c083a5d8a11f116`.
- Segunda execução: workflow `49752456612`, commit `ba08ff631900718b26a94677c0ad989124092d4b`, artefato `16976789018`, SHA-256 `250a0f4d45408ebd84683fccb851ffa7984b57988e0e76cf2fc15a41c0f55a56`.
- Ambas as execuções terminaram com sucesso. Os certificados JSON foram comparados campo a campo: todos os campos matemáticos, estruturais, metodológicos e de escopo coincidem. Diferem apenas `elapsed_ms` e `peak_rss_KiB`, como esperado em execuções independentes.

## Resultados reproduzidos

- Componentes com caminhos: **35.294**; componentes com C8 nulo: **14.385**.
- Caminhos simples de comprimento 3: **188.735.227**.
- Pares distintos de extremos: **41.436.748**.
- Junções candidatas: **747.421.394**.
- Decomposições válidas: **629.743.355.272**.
- C8 ponderado total: **157.435.838.818**.
- Classe `{1,4}`: **98.306.121.241**; classe `{2,3}`: **59.129.717.577**.
- Oráculo direto: **10.000** verificações.
- Maior componente: 26.626.772 caminhos, 6.689.209 pares de extremos e 151.431.985 junções candidatas.

### Concentração

As participações são expressas em pontos-base no certificado:

| Recorte | Pontos-base | Participação |
|---|---:|---:|
| Maior componente | 1.216 | 12,16% |
| Quatro maiores | 4.060 | 40,60% |
| Dez maiores | 4.364 | 43,64% |
| 1% maiores | 9.999 | 99,99% |
| 5% maiores | 9.999 | 99,99% |
| 10% maiores | 9.999 | 99,99% |

Quantis descendentes da contagem por componente: mediana 2; q90 9; q95 12; q99 12. Esses valores devem ser lidos junto ao grande número de componentes de contagem nula e à concentração extrema do total; não se deve inferir distribuição uniforme.

## Método e auditoria

Convolução de assinaturas sobre \(\mathbb F_5^*\), com inclusão-exclusão exata de linhas, colunas e pares internos; extremos opostos removidos antes da agregação. As primeiras 10.000 junções foram conferidas por enumeração direta. A reprodução independente confirmou exatamente as contagens e o resumo de concentração.

## Limites de interpretação

O certificado fornece um censo ponderado componente a componente da matriz rotulada fornecida. A distribuição e os quantis são propriedades desse conjunto de dados e dessa rotulagem. **Não** são apresentados como invariantes topológicos do enlace Borromeano, nem como classificação topológica das componentes.

## Artefatos e código

- Verificador: `scripts/borromean_stage583cz3w_componentwise_c8_concentration.cpp`.
- Workflow: `.github/workflows/verify-stage583cz3w.yml`.
- Certificados: artefatos das execuções acima.

**Conclusão:** Etapa 583-CZ.3-W homologada. A próxima etapa deve partir desta distinção entre concentração combinatória da matriz e invariância topológica, sem extrapolar o certificado para além de seu escopo.
