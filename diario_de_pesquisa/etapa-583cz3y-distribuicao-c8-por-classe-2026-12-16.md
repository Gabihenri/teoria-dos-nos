# Etapa 583-CZ.3-Y — distribuição de C8 por classe de holonomia — 16/12/2026

## Objetivo

Refinar a distribuição global homologada em 583-CZ.3-X, separando as contribuições das classes de holonomia {1,4} e {2,3} nos mesmos 35.294 componentes com caminhos. Calcular histogramas, HHI e Gini por classe e comparar as concentrações sem confundir distribuições marginais com informação conjunta componente a componente.

## Homologação independente

Duas execuções independentes do workflow específico terminaram com sucesso:

- CI **49756822109**, commit `f50d30361ca8b63782d1c6d7109bea5d1432f20e`, artefato **16978898937**, SHA-256 do ZIP `37b729366794392e07358cbc2acda9018a735e70e5221b934a9abc330dde7d51`.
- CI **49758699095**, commit `202a4dd54569dc9b5a8f9c0aee4b47153b3d86d1`, artefato **16979863078**, SHA-256 do ZIP `4a3891e3fe67ae3b84dc21ce7e96b514f2ecd75e6be4faa630c9b1513023ed9a`.

Os dois certificados JSON foram comparados integralmente. Todos os campos substantivos — dados globais, histogramas, métricas exatas, método e escopo — são idênticos. Apenas `elapsed_ms` (295.139 e 347.825) e `peak_rss_KiB` (1.050.572 e 1.050.768) diferem, por serem medidas de execução.

## Totais por classe

| Classe | Total C8 | Participação |
|---|---:|---:|
| {1,4} | 98.306.121.241 | 62,4420% |
| {2,3} | 59.129.717.577 | 37,5580% |
| **Total** | **157.435.838.818** | **100%** |

A soma das duas classes reproduz exatamente o total global homologado em etapas anteriores.

## Histograma de C8 por componente

### Classe {1,4}

Total: **98.306.121.241**; 22 valores distintos; 14.385 componentes com valor zero.

| C8 | Componentes |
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
| 2.584.575 | 45 |
| 5.174.930 | 35 |
| 7.765.285 | 35 |
| 10.355.640 | 35 |
| 60.451.258 | 35 |
| 95.803.066 | 35 |
| 491.394.373 | 35 |
| 495.179.392 | 35 |
| 498.947.147 | 35 |
| 4.718.195.573 | 1 |
| 11.528.360.806 | 1 |
| 11.731.472.460 | 1 |
| 11.934.187.042 | 1 |

HHI = **0,04774577752341434**; numerador exato `461419656948833378079`; denominador exato `9664093473450191380081`. Gini = **0,9977046584579412**; numerador `3461652288782111`; denominador `3469616243079854`.

### Classe {2,3}

Total: **59.129.717.577**; 14 valores distintos; 34.965 componentes com valor zero.

| C8 | Componentes |
|---:|---:|
| 0 | 34.965 |
| 1.983.759 | 45 |
| 3.968.840 | 35 |
| 5.953.921 | 35 |
| 7.939.002 | 35 |
| 35.627.312 | 35 |
| 57.083.406 | 35 |
| 293.833.335 | 35 |
| 296.727.155 | 35 |
| 299.616.875 | 35 |
| 2.796.193.948 | 1 |
| 6.923.399.218 | 1 |
| 7.072.701.388 | 1 |
| 7.221.909.258 | 1 |

HHI = **0,04786150939241786**; numerador exato `167339320069396965481`; denominador exato `3496323500735782750929`. Gini = **0,9976847279173953**; numerador `2082092454703095`; denominador `2086924252162638`.

## Interpretação

- A classe {1,4} responde por aproximadamente **62,44%** do C8 total; {2,3}, por **37,56%**.
- O HHI é ligeiramente maior em {2,3} (0,04786151 contra 0,04774578): por essa métrica, sua massa está marginalmente mais concentrada.
- O Gini é ligeiramente maior em {1,4} (0,99770466 contra 0,99768473): por essa métrica, a desigualdade entre componentes é marginalmente maior.
- Não há contradição: HHI e Gini medem aspectos diferentes da concentração.
- A distribuição de {2,3} é muito mais esparsa: 34.965 zeros, contra 14.385 na classe {1,4}.

Os dez maiores componentes no ranking pelo C8 total apresentam contribuição positiva de ambas as classes. O maior, raiz 175358, contém 11.934.187.042 em {1,4} e 7.221.909.258 em {2,3}; as raízes 332438 e 545423 também têm ambas as contribuições positivas. Isso descreve apenas o topo do ranking.

**Limite lógico importante:** os histogramas por classe são marginais; não preservam o pareamento entre os dois valores de cada componente. Portanto, não permitem contar quantos componentes têm {1,4} maior que {2,3}, calcular a distribuição das diferenças ou determinar a covariância entre classes. O ranking dos dez maiores não resolve essa questão global. Uma distribuição conjunta pareada é necessária para responder isso rigorosamente.

## Verificações aritméticas e método

- Cada histograma soma exatamente **35.294 componentes**.
- A soma de valor × frequência reproduz exatamente o total de cada classe.
- A soma dos totais de classe reproduz **157.435.838.818**.
- O certificado registra 188.735.227 caminhos simples de comprimento 3, 41.436.748 pares de extremos distintos, 747.421.394 junções candidatas, 629.743.355.272 decomposições válidas e 10.000 verificações contra oráculo direto.
- Método: convolução de assinaturas sobre \(\mathbb F_5^*\), com inclusão-exclusão exata por linhas, colunas e pares internos; extremos opostos são removidos antes da agregação.

**Escopo:** resultados exatos para a matriz bipartida rotulada fornecida e para a classificação de holonomia nela definida. Não se afirma que esses histogramas ou índices sejam invariantes topológicos do enlace Borromeano.

## Conclusão e homologação

A Etapa **583-CZ.3-Y está homologada**: duas CIs independentes aprovadas e certificados substantivamente idênticos. A separação marginal por classe está concluída. A comparação componente a componente entre classes permanece uma pergunta distinta, que exige preservar os pares ordenados `(C8_{1,4}, C8_{2,3})` por componente.
