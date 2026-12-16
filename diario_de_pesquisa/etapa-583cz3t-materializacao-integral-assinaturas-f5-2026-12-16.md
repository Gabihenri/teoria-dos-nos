# Etapa 583-CZ.3-T — materialização integral das assinaturas F5 nos caminhos

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada para materialização integral de assinaturas de caminhos; censo global de holonomia C8 ainda pendente.

## Objetivo

Estender a CSR compactada da etapa CZ.3-M para preservar, em cada caminho simples de três arestas, os dois vértices internos e a assinatura multiplicativa em (\mathbb F_5^*\).

Para o caminho orientado (C_1-R_a-C_a-R_1), a assinatura armazenada é:
[
s(P)=\frac{a_{R_a,C_1}\,a_{R_1,C_a}}{a_{R_a,C_a}}\pmod 5.
]

Os coeficientes são lidos diretamente dos pares `[coluna, coeficiente]` da matriz esparsa original. A codificação em um `uint64` usa 21 bits para a linha interna, 20 bits para a coluna interna e 3 bits para a assinatura (valores 1 a 4). Assim, a assinatura é adicionada sem aumentar o payload de oito bytes por caminho.

## Resultado integral

Fonte original: 1.629.156 linhas, 791.676 colunas e 2.984.225 coeficientes não nulos. A fonte gzip foi validada pelo SHA-256:
`ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

A execução processou 35.294 componentes com caminhos e materializou:
- 188.735.227 caminhos simples de comprimento três;
- 41.436.748 pares distintos de extremos;
- multiplicidade máxima 355 caminhos por par de extremos.

Histograma das assinaturas dos caminhos:
| Assinatura | Quantidade |
|---:|---:|
| 1 | 71.393.001 |
| 2 | 23.262.945 |
| 3 | 23.616.409 |
| 4 | 70.462.872 |
| **Total** | **188.735.227** |

A soma das quatro classes coincide exatamente com o número de caminhos. Esse histograma descreve caminhos, não ciclos C8, e não deve ser interpretado como a distribuição de holonomia dos ciclos.

## Memória e compactação

- Maior componente: 26.626.772 caminhos e 6.689.209 pares de extremos.
- Maior payload CSR simultâneo: 333.754.914 bytes (0,310833486 GiB).
- Soma dos payloads por componente: 2.262.519.952 bytes.
- Pico de RSS: 580.288 KiB.
- Checksum FNV-1a dos registros compactados: `5001a4388cda394b`.

O payload máximo permaneceu igual ao da CSR sem assinatura: os dois vértices internos e o elemento de (\mathbb F_5^*\) couberam no mesmo `uint64`.

## CI e artefato

- Run: `49743391307`
- Job: `153237144612`
- Conclusão: `success`
- Artefato: `16972269943`
- SHA-256 ZIP: `04e9fd9a8c76865a4ae2bd826194b84554daee16140e1c0b88b6a4fe2c09945f`
- Script: `scripts/borromean_stage583czt_component_local_f5_path_signatures.cpp`
- Workflow: `.github/workflows/verify-stage583czt.yml`

## Limite e próxima etapa

A etapa materializa assinaturas em todos os caminhos da matriz completa, mas **não realiza os joins ponderados entre pares de extremos**. Portanto, não produz ainda a distribuição de ({1,4}) e ({2,3}) nos 157.435.838.818 ciclos C8.

A próxima etapa CZ.3-U deverá agrupar registros por assinatura e por coordenadas dos vértices internos, executar a inclusão-exclusão ponderada em cada junção e validar as somas por componente contra o censo CZ.3-P e contra oráculos diretos em amostras determinísticas. Não há, nesta etapa, alegação de invariante topológico do enlace.
