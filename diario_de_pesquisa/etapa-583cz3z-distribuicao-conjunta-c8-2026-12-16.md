# Etapa 583-CZ.3-Z — distribuição conjunta pareada de C8 por classes de holonomia

**Data:** 2026-12-16  
**Estado:** homologada após duas execuções CI independentes e auditoria externa do certificado.  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`.

## Objetivo

Completar a análise da Etapa 583-CZ.3-Y, que forneceu apenas histogramas marginais. Para cada um dos 35.294 componentes com caminhos, calcular o par ordenado
\[
(C_{8,\{1,4\}},C_{8,\{2,3\}}),
\]
sua distribuição conjunta, a dominância componente a componente, a diferença entre classes e a associação estatística entre as duas contagens.

## Método computacional

O programa `scripts/borromean_stage583cz3z_joint_classwise_c8.cpp` percorre os componentes da matriz rotulada auditada. A contagem ponderada usa convolução de assinaturas em \(\mathbb F_5^*\), inclusão-exclusão por linhas, colunas e pares, e remove os extremos opostos antes da agregação. As primeiras 10.000 junções são verificadas contra enumeração direta. O código exige igualdades globais para caminhos, pares, junções, decomposições e totais das duas classes antes de emitir o certificado.

A distribuição conjunta é construída sobre todos os registros de componente antes de truncar a lista dos dez maiores componentes. As somas dos produtos e dos quadrados são acumuladas em inteiros de 128 bits; covariância e correlação são derivadas desses momentos.

## Resultados certificados

- Componentes com caminhos: **35.294**.
- Pares distintos \((C_{8,\{1,4\}},C_{8,\{2,3\}})\): **22**.
- Componentes em que a classe \(\{1,4\}\) domina: **20.909**.
- Componentes em que a classe \(\{2,3\}\) domina: **0**.
- Empates: **14.385** (todos com par \((0,0)\)).
- Total da classe \(\{1,4\}\): **98.306.121.241**.
- Total da classe \(\{2,3\}\): **59.129.717.577**.
- Diferença agregada: **39.176.403.664**.
- Soma ponderada dos produtos \(\sum_i C_{14,i}C_{23,i}\): **277.869.980.759.215.731.248**.
- Soma dos quadrados da classe \(\{1,4\}\): **461.419.656.948.833.378.079**.
- Soma dos quadrados da classe \(\{2,3\}\): **167.339.320.069.396.965.481**.
- Covariância populacional: **7.868.342.603.180.399** (valor exato racional \(1400190041104384195416265/177952348\)).
- Correlação de Pearson: aproximadamente **0,999987525**.

A distribuição das diferenças \(C_{14,i}-C_{23,i}\) tem 22 valores distintos e soma ponderada de contagens igual a 35.294. A soma ponderada das diferenças é exatamente a diferença entre os totais globais das classes.

## Auditoria aritmética independente

O certificado JSON foi lido e recalculado independentemente em Python a partir dos 22 pares conjuntos. Foram confirmados:

1. as frequências dos pares somam 35.294;
2. as somas ponderadas das duas coordenadas reproduzem exatamente os totais globais das classes;
3. as somas dos quadrados e a soma dos produtos reproduzem os momentos declarados;
4. a distribuição das diferenças também soma 35.294;
5. as contagens de dominância (20.909, 0, 14.385) particionam todos os componentes;
6. a soma ponderada das diferenças é 39.176.403.664, igual a \(98.306.121.241-59.129.717.577\).

A covariância foi recalculada como fração exata. O campo decimal do JSON é uma representação em ponto flutuante; a fração acima é o resultado exato da auditoria independente.

## Reprodução CI

Duas execuções completas, em commits distintos, terminaram com sucesso em todas as etapas:

| Execução | Run | Job | Commit |
|---|---:|---:|---|
| 1 | `49761167591` | `153296161024` | `8bf70f6239ae5ac6e2c71d76681786d867420205` |
| 2 | `49761185010` | `153296216959` | `0def1796c5c2bc1cecbdb1d4d7de791c3a2eb317` |

Artefatos:
- Execução 1: `16981830563`, SHA-256 do arquivo ZIP informado pelo GitHub: `10374177e6f689b8a39c348aff4ba0ca7206f49ac1d233ac1332cc34ba98abb0`.
- Execução 2: `16981293449`, SHA-256 do arquivo ZIP informado pelo GitHub: `a3458c717463b39bfb963728401dce862574e64da018563c1e5719f0aedffe78`.

Os arquivos JSON extraídos têm hashes próprios diferentes por causa dos campos de tempo de execução. Após remover exclusivamente `elapsed_ms` e `peak_rss_KiB`, os objetos JSON são **idênticos em todos os campos substantivos**.

## Interpretação e limites

Na matriz rotulada estudada, a classe \(\{1,4\}\) nunca é superada pela classe \(\{2,3\}\) em um componente; em 14.385 componentes ambas são nulas. A correlação muito alta é uma propriedade empírica da distribuição conjunta desta matriz, não uma relação universal entre as classes.

**Não se afirma que as contagens, a dominância ou a correlação sejam invariantes topológicos do link de Borromeu.** Os resultados são exatos para a matriz rotulada e para o procedimento combinatório especificado.

## Próxima questão

Investigar a estrutura dos 22 pares conjuntos: em particular, se a sequência finita de pares não nulos admite uma descrição aritmética ou combinatória explicável a partir dos blocos/componentes da matriz, e separar padrões estruturais de coincidências numéricas da instância.
