# Etapa 583-CZ.3-X — distribuição completa componente a componente da holonomia C8 — 16/12/2026

## Objetivo

Completar a análise da Etapa 583-CZ.3-W, calculando o histograma integral de C8 por componente conexa com caminhos, incluindo componentes com C8=0, e medidas exatas de concentração (Herfindahl e Gini).

## Resultado homologado

Duas execuções independentes do workflow específico terminaram com sucesso:

- CI **49754577007**, commit `6452c3b24e9f69c32b015c1b74da3c6b14818968`, artefato **16978354899**, SHA-256 `e3f261cea4c7ec141ddaf66adb44926fe008b980bb7a6a11cf0afacc36996323`.
- CI **49754554504**, commit `98570fa8edfb72c31c93e3518df6dd4a0472b496`, artefato **16978755706**, SHA-256 `43482045c5f13451fa631153d70767db78c3d8c073e81fdd06acff5218dc0ae3`.

Os certificados JSON foram comparados integralmente: todos os campos matemáticos, estruturais, metodológicos e de escopo coincidem. Diferem apenas `elapsed_ms` (378.981 e 490.316) e `peak_rss_KiB` (1.050.500 e 1.050.736).

## Censo e histograma completo

- Componentes com caminhos: **35.294**.
- Valores distintos de C8 por componente: **22**.
- Soma ponderada do histograma: **157.435.838.818**, igual ao total global previamente homologado.
- Caminhos simples de comprimento 3: 188.735.227.
- Pares distintos de extremos: 41.436.748.
- Junções candidatas: 747.421.394.
- Decomposições válidas: 629.743.355.272.
- Verificações contra oráculo direto: 10.000.

| C8 por componente | Número de componentes |
|---:|---:|
| 0 | 14.385 |
| 1 | 1.505 |
| 2 | 3.010 |
| 3 | 2.870 |
| 4 | 3.990 |
| 6 | 2.870 |
| 8 | 2.485 |
| 9 | 1.365 |
| 12 | 2.485 |
| 4.568.334 | 45 |
| 9.143.770 | 35 |
| 13.719.206 | 35 |
| 18.294.642 | 35 |
| 96.078.570 | 35 |
| 152.886.472 | 35 |
| 785.227.708 | 35 |
| 791.906.547 | 35 |
| 798.564.022 | 35 |
| 7.514.389.521 | 1 |
| 18.451.760.024 | 1 |
| 18.804.173.848 | 1 |
| 19.156.096.300 | 1 |

A contagem dos componentes no histograma soma exatamente 35.294; a soma de (C8\_per\_component \times component\_count) reproduz exatamente 157.435.838.818.

## Concentração

**Índice Herfindahl–Hirschman (HHI)**, calculado sobre as participações dos componentes no total de C8:

- Numerador exato: `1184498938536661806056`.
- Denominador exato: `24786043344327275637124`.
- HHI = **0,047788948081854916** (escala 0–1).
- Escala inteira (10^8): **4.778.894**.

**Coeficiente de Gini** sobre a distribuição de C8 entre os 35.294 componentes:

- Numerador exato: `5543744743485206`.
- Denominador exato: `5556540495242492` (= 35.294 × 157.435.838.818).
- Gini = **0,9976971729499242**.

O Gini elevado e o HHI reportam forte concentração: muitos componentes têm valores pequenos ou nulos, enquanto poucos concentram parcelas muito grandes do total. Como medidas descritivas da distribuição, não implicam por si só interpretação topológica.

## Método e escopo

Convolução de assinaturas sobre \(\mathbb F_5^*\), com inclusão-exclusão exata por linhas, colunas e pares; extremos opostos removidos antes da agregação. Os primeiros 10.000 joins foram conferidos contra enumeração direta.

**Escopo estrito:** censo exato componente a componente da holonomia C8 ponderada da matriz rotulada fornecida. A distribuição, o HHI e o Gini caracterizam essa matriz rotulada; **não são apresentados como invariantes topológicos do enlace Borromeano**.

## Homologação

Etapa **583-CZ.3-X homologada** após duas execuções CI independentes aprovadas e concordância integral dos campos substantivos dos certificados. O artefato inclui o histograma completo e os numeradores/denominadores exatos das duas métricas de concentração.
