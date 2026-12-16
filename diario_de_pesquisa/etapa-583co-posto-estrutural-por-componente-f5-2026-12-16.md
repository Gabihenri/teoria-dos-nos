# Etapa 583-CO — alocação do posto estrutural por componente

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49714931497; certificado conferido.

## 1. Objetivo

Após a decomposição do grafo bipartido em 40.709 componentes não triviais, alocar exatamente o posto estrutural 751.818 a esses blocos.

## 2. Método

Uma única solução de emparelhamento máximo no grafo desconexo é a união de emparelhamentos máximos de cada componente. Assim, não é necessário executar 40.709 chamadas independentes: calculamos um emparelhamento máximo global e contamos, por rótulo de componente, quantas colunas foram emparelhadas.

O script revalida o hash do arquivo de equações, reconstrói o grafo, identifica componentes, calcula o emparelhamento máximo e agrega:
- número de linhas e colunas por componente;
- posto estrutural alocado a cada bloco;
- nulidade estrutural por bloco.

A soma dos postos estruturais dos blocos deve reproduzir exatamente 751.818; a soma das nulidades estruturais deve reproduzir 39.858.

## 3. Interpretação

Esta etapa localiza quais blocos contribuem para a nulidade estrutural combinatória. Ela ainda não distribui as 56.514 dependências algébricas adicionais, pois isso exige posto exato dos coeficientes em F5 por bloco.

## 4. Limites

O posto estrutural de cada componente depende apenas do padrão de incidência. Nenhuma conclusão sobre a origem algébrica das dependências ou conjugação não linear será extraída sem redução exata dos blocos.

## 5. Resultado homologado

A CI `49714931497` foi aprovada e o artefato `16960119003` foi conferido. A soma dos postos estruturais dos 40.709 blocos não triviais reproduziu exatamente **751.818**.

A nulidade estrutural total 39.858 se divide em:
- 4.350 colunas isoladas;
- 35.508 distribuídas entre os blocos não triviais.

Distribuição da nulidade estrutural entre os blocos não triviais:
| Nulidade estrutural por bloco | Número de blocos |
|---:|---:|
| 0 | 20.685 |
| 1 | 19.800 |
| 13 | 105 |
| 87 | 45 |
| 117 | 35 |
| 299 | 3 |
| 4.211 | 1 |

Assim, 20.685 blocos têm posto estrutural completo em relação às suas colunas, enquanto 19.989 possuem nulidade estrutural positiva. Um único bloco gigante, com 109.231 vértices (59.950 linhas e 49.281 colunas), concentra 4.211 dimensões de nulidade estrutural. Os três blocos seguintes concentram 299 cada.

## 6. Interpretação

O emparelhamento global realmente se decompõe como soma dos emparelhamentos máximos por componente. O resultado localiza onde o padrão de incidência deixa colunas sem emparelhamento, mas ainda não aloca as 56.514 perdas adicionais do posto algébrico em F5. Isso requer reduzir os coeficientes de cada bloco.

O certificado está em `certificados/borromean_stage583co_posto_estrutural_por_componente_f5.json`.
