# Etapa 583-CZ.3-M — assinaturas compactas de caminhos por componente

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49737776837`, job `153218922192` — sucesso.  
**Artefato:** `16969928661`; SHA-256 do ZIP: `cddcba18975c8e2d573117e3f744172cb5677ad2f987900558041823443d1dbb`.

## Objetivo

Materializar, sem matriz densa, os caminhos simples de comprimento três agrupados por seus pares ordenados de extremos. Cada caminho é representado pelos seus dois vértices internos, codificados em um único inteiro de 64 bits. A estrutura CSR permite recuperar o conjunto de caminhos associado a cada par de extremos.

## Método

A implementação percorre a base esparsa em duas passagens, **um componente conexo por vez**:
1. conta os caminhos por par de extremos e constrói os offsets CSR;
2. preenche os registros compactos dos vértices internos;
3. verifica os limites dos índices e o preenchimento exato de cada fatia;
4. descarta os buffers do componente antes de avançar ao próximo.

A codificação usa 21 bits para o índice de linha interno e 20 bits para o índice de coluna interno. O processamento por componente substituiu a tentativa de manter todos os registros globais simultaneamente. As primeiras tentativas de materialização global não produziram certificado; não se atribui a elas um resultado homologado.

## Resultado integral

| Grandeza | Resultado |
|---|---:|
| Linhas / colunas | 1.629.156 / 791.676 |
| Arestas | 2.984.225 |
| Componentes com caminhos de comprimento 3 | 35.294 |
| Caminhos simples de comprimento 3 | 188.735.227 |
| Pares distintos de extremos | 41.436.748 |
| Máximo de caminhos por par de extremos | 355 |
| Maior componente em caminhos | 26.626.772 |
| Maior componente em pares de extremos | 6.689.209 |
| Maior payload CSR simultâneo | 333.754.914 bytes (0,310833486 GiB) |
| Soma dos payloads CSR por componente | 2.262.519.952 bytes |
| Pico de RSS do processo | 561.844 KiB |

O checksum FNV-1a dos registros compactados, na ordem determinística do processamento, foi `11ddd2e80568c6b8`.

## Interpretação

A representação compacta é viável em memória quando particionada por componente: o maior payload CSR simultâneo medido foi aproximadamente 0,311 GiB e o pico de RSS do processo foi aproximadamente 549 MiB. A soma dos payloads por componente não é memória simultânea; representa o volume acumulado das estruturas que foram construídas e descartadas ao longo do processamento.

## Limites

Esta etapa materializa e verifica os caminhos e seus vértices internos na base integral. **Ainda não calcula as junções entre pares de extremos, não aplica a disjunção interna entre dois caminhos, não conta pares válidos e não determina o número global de ciclos (C_8).** A etapa seguinte deverá usar essa estrutura local por componente para avaliar a fórmula de inclusão-exclusão e medir o custo real de consulta.

**Conclusão:** Etapa 583-CZ.3-M homologada como materialização CSR compacta e perfil de memória integral por componente, sem alegação de censo de ciclos de comprimento oito.
