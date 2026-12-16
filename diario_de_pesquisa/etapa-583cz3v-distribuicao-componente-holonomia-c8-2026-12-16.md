# Etapa 583-CZ.3-V — distribuição componente a componente da holonomia C8 sobre F5

**Data:** 16/12/2026  
**Estado:** homologada após duas execuções independentes aprovadas.

## Objetivo

Distribuir o censo ponderado de ciclos simples C8 por componente conexa do grafo bipartido rotulado, mantendo a classificação de holonomia nas classes de inversão {1,4} e {2,3}. O escopo é a matriz rotulada fornecida pelo sistema de equações da Etapa 583-CC.

## Certificação e reprodução

Duas execuções GitHub Actions independentes concluíram com sucesso:

- Execução 1: workflow run **49748333520**, run number 1, commit `b0b800819cbcbc88f2811606d315f8421f9575e5`.
- Execução 2: workflow run **49748356281**, run number 2, commit `d2d7a6d2bfe86701e61e6002e5936628d16b22a3`.

Ambas executaram o job `componentwise-weighted-c8-census`, com todas as etapas concluídas e sem falhas. Os artefatos JSON foram baixados e comparados campo a campo. Todos os campos matemáticos, contagens, ranking, método e escopo coincidem exatamente. Diferem apenas os campos operacionais `elapsed_ms` e `peak_rss_KiB`, como esperado em execuções distintas.

Tempos e memória:
- Execução 1: 359.799 ms; pico RSS 1.050.736 KiB.
- Execução 2: 351.273 ms; pico RSS 1.050.644 KiB.

## Resultados globais

- Componentes com caminhos: **35.294**.
- Caminhos simples de comprimento 3: **188.735.227**.
- Pares distintos de extremos: **41.436.748**.
- Junções candidatas: **747.421.394**.
- Decomposições válidas: **629.743.355.272**.
- Ciclos simples C8: **157.435.838.818**.
- Classe de holonomia {1,4}: **98.306.121.241**.
- Classe de holonomia {2,3}: **59.129.717.577**.
- Verificações por oráculo direto: **10.000**.

A identidade de decomposição é satisfeita:
`4 × 157.435.838.818 = 629.743.355.272`.

## Dez maiores componentes por C8

| Raiz | C8 | Classe {1,4} | Classe {2,3} |
|---:|---:|---:|---:|
| 175358 | 19.156.096.300 | 11.934.187.042 | 7.221.909.258 |
| 332438 | 18.804.173.848 | 11.731.472.460 | 7.072.701.388 |
| 545423 | 18.451.760.024 | 11.528.360.806 | 6.923.399.218 |
| 82674 | 7.514.389.521 | 4.718.195.573 | 2.796.193.948 |
| 187437 | 798.564.022 | 498.947.147 | 299.616.875 |
| 189537 | 798.564.022 | 498.947.147 | 299.616.875 |
| 189462 | 798.564.022 | 498.947.147 | 299.616.875 |
| 189312 | 798.564.022 | 498.947.147 | 299.616.875 |
| 189237 | 798.564.022 | 498.947.147 | 299.616.875 |
| 189162 | 798.564.022 | 498.947.147 | 299.616.875 |

Os quatro maiores componentes concentram aproximadamente 41,2% do total; os dez maiores, aproximadamente 43,65%. A distribuição é bastante concentrada, mas isso é uma observação combinatória sobre a matriz rotulada, não uma afirmação de invariância topológica.

## Método

Convolução de assinaturas sobre F5* com inclusão-exclusão exata por linha, coluna e par interno. Extremos opostos são removidos antes da agregação. As primeiras 10.000 junções são confrontadas com enumeração direta.

## Limites de interpretação

O certificado demonstra o censo exato ponderado componente a componente para a matriz rotulada fornecida. Não demonstra que os totais, a distribuição ou o ranking sejam invariantes do enlace borromeano sob isotopia, mudanças de apresentação ou transformações topológicas. A interpretação topológica permanece em aberto.

## Homologação

A concordância campo a campo dos dois certificados, com duas execuções CI aprovadas, satisfaz o protocolo de reprodução independente. Etapa **583-CZ.3-V homologada**.

Próxima etapa autorizada: **583-CZ.3-W**, análise de concentração, participação percentual e distribuição acumulada dos componentes, sem extrapolar para invariantes topológicos.
