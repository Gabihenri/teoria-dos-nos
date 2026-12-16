# Etapa 583-CZ.3-AH.7.14 — associação entre recorrência e invariantes estruturais

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação e pergunta

AH.7.13 identificou recorrência de raízes específicas nos rankings interclasses. Esta etapa testa se a frequência de aparição top-1/top-5/top-10 está descritivamente associada a atributos estruturais já medidos independentemente no censo do grafo bipartido de incidência sobre F5.

Pergunta: os componentes que reaparecem como dominantes nas contribuições KL têm tamanhos, densidades, números ciclomáticos, perfis de graus, perfis de coeficientes ou totais C8 sistematicamente diferentes dos demais componentes?

## Crosswalk e universos

Três fontes fixas:
- AH.7.1: 35.294 componentes com caminhos, identificados por `component_root`, com `C8_total`.
- 583-AB: 40.709 componentes não triviais, identificados por `root`, com invariantes do grafo bipartido e histogramas de graus/rótulos.
- AH.7.13: contagens de recorrência por raiz nos rankings top-1/top-5/top-10, por classe D8, sinal e direção.

O cruzamento é feito pelo valor exato da raiz DSU. Critérios: unicidade das raízes em cada fonte; inclusão de todos os 35.294 roots AH.7.1 nos 40.709 roots AB; diferença exata de 5.415 componentes AB sem caminhos AH.7.1. A raiz é chave operacional dependente da ordem de união, não identificador canônico.

## Atributos estruturais derivados

Para cada componente com caminhos:
- (r): vértices-linha; (c): vértices-coluna; (e): arestas; (v=r+c);
- número ciclomático (eta=e-v+1);
- razão arestas/vértices (e/v);
- grau máximo em cada lado bipartido;
- entropia dos histogramas de graus de linhas e colunas;
- entropia do histograma de rótulos de aresta (1,2,3,4inmathbb F_5^*);
- (C8_{total}) do AH.7.1.

As identidades (sum d_R=e), (sum d_C=e), (sum h_{F5}=e) e (etage0) são verificadas por componente.

## Desfechos de recorrência

Para cada raiz, preencher com zero quando ausente nos rankings AH.7.13:
- contagem de classes em que aparece no top-1;
- contagem no top-5;
- contagem no top-10.

Análise primária: grupo global, contribuições positivas, direções H={1,4} e H={2,3}. Análises secundárias: contribuições negativas em módulo e grupo de MI local positiva. O grupo positivo é aninhado no global, portanto não constitui replicação independente. O complemento de MI local nula não tem comparações de suporte comum definidas.

## Estatísticas

- Correlação de Spearman com postos médios para empates entre contagens de recorrência e cada atributo, em dois universos: todos os 35.294 componentes e os 20.909 com (C8_{total}>0).
- Resumo de medianas e quartis dos atributos para componentes que aparecem ao menos uma vez no top-10 e para os que nunca aparecem.
- Tabelas dos componentes com recorrência top-1 ou top-10 mais alta, mantendo raízes como chaves operacionais.
- Sem p-valores, intervalos inferenciais, testes IID ou linguagem causal.

## Controles

- AH.7.1 fixo: run 49803451685, artifact 17008002286; SHA-256 JSON esperado `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053; SHA-256 JSON esperado `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.13: run 49908566904, artifact 17050436602; SHA-256 JSON esperado `cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d`.
- Testar crosswalk completo, raízes duplicadas/ausentes, histogramas inconsistentes, entropia, Spearman com empates e vetores constantes.
- Recalcular os resultados de recorrência AH.7.13 a partir das listas existentes sem alterar os rankings.
- Reconciliar os denominadores 35.294, 20.909, 14.385 e 40.709.

## Limites

A análise é um cruzamento descritivo entre censos finitos e rankings truncados top-10. Os atributos estruturais foram medidos no grafo de incidência rotulado, não no enlace topológico abstrato. Correlação de postos não demonstra mecanismo, causalidade, significância, independência ou invariância topológica. A raiz DSU não é canônica.


## Implementação e homologação

**CI final:** [49909772195 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49909772195).  
**Artefato:** `17051336197`, `borromean-stage583cz3ah7-14-structural-recurrence-association`.  
**SHA-256 ZIP:** `d721dc144907722efd7a399a4352533d814362f8d1bb8e17207c714836dc14e7`.  
**SHA-256 JSON:** `2076d74a4e4d1dfbe74bea324c644cdb2693f0c9e2e5fe8d094b90423d195a19`, conferido com o manifesto interno.

Quatro testes sintéticos passaram. A CI validou os três hashes de entrada, os histogramas estruturais por componente e a reconstrução dos rankings AH.7.13 a partir das listas por classe. A primeira execução AH.7.14 foi aprovada; uma segunda execução adicionou o contraste selecionados/não selecionados também restrito a (C8>0), mantendo as demais métricas, e foi homologada como execução final.

## Crosswalk exato

- 35.294 raízes AH.7.1.
- 40.709 raízes 583-AB.
- **35.294/35.294 raízes AH.7.1 encontradas em 583-AB; zero ausentes.**
- 5.415 componentes 583-AB não aparecem no censo AH.7.1 porque não pertencem ao universo com caminhos usado na contagem C8.
- 20.909 componentes com (C8>0); 14.385 com (C8=0).

A junção por `component_root = root` é exata dentro da execução auditada. A raiz DSU continua sendo uma chave operacional não canônica.

## Associação estrutural — grupo global, contribuições positivas

As correlações de Spearman são pequenas para medidas de tamanho/densidade e moderadas para heterogeneidade dos graus e rótulos. Considerando o universo completo, para a contagem de aparições no top-10:

| Atributo | H={1,4} | H={2,3} |
|---|---:|---:|
| (C8_{total}) | 0,0446 | 0,0538 |
| número de vértices | 0,0433 | 0,0523 |
| arestas | 0,0433 | 0,0523 |
| número ciclomático (eta) | 0,0446 | 0,0539 |
| máximo grau de linha | 0,2587 | 0,3114 |
| entropia dos graus de linha | 0,2565 | 0,3094 |
| entropia dos rótulos F5 | 0,2570 | 0,3104 |

Restrito aos 20.909 componentes com (C8>0), os resultados são semelhantes:
- H={1,4}: (ho(C8,	ext{recorrência top-10})=0,0561); entropia de graus de linha 0,2550; máximo grau de linha 0,2588; entropia dos rótulos F5 0,2558.
- H={2,3}: (ho(C8,	ext{recorrência top-10})=0,0678); entropia de graus de linha 0,3076; máximo grau de linha 0,3111; entropia dos rótulos F5 0,3094.

A associação com tamanho bruto, C8 e número ciclomático é fraca em correlação de postos, enquanto os perfis de graus de linha e os rótulos de coeficientes apresentam associação positiva moderada com a frequência top-10. Isso não significa que esses atributos causem dominância; descreve somente uma ordenação conjunta na população finita.

## Contraste entre componentes que aparecem e não aparecem no top-10

Na direção H={1,4}, 22 componentes distintos aparecem em pelo menos um top-10; na direção H={2,3}, 32. Mesmo restringindo aos componentes com (C8>0), os contrastes de medianas são grandes:

| Atributo | H={1,4}: aparecem | H={1,4}: nunca | H={2,3}: aparecem | H={2,3}: nunca |
|---|---:|---:|---:|---:|
| (C8_{total}) | 152.886.472 | 4 | 152.886.472 | 4 |
| vértices | 4.173 | 23 | 4.173 | 23 |
| arestas | 7.507 | 26 | 7.507 | 26 |
| (eta) | 3.335 | 4 | 3.335 | 4 |
| máximo grau de linha | 39 | 2 | 32 | 2 |
| entropia dos graus de linha (bits) | 1,058 | 0 | 1,052 | 0 |
| entropia dos rótulos F5 (bits) | 1,293 | 1,000 | 1,293 | 1,000 |

O contraste de medianas e a correlação fraca não são contraditórios: o grupo que aparece é extremamente pequeno em relação ao universo, e as contagens de recorrência são muito esparsas e cheias de empates em zero. A mediana descreve a separação dos grupos selecionados; Spearman resume a ordenação global de todos os componentes.

## Componentes dominantes e atributos

As quatro raízes mais recorrentes no sinal positivo correspondem a componentes multicíclicos grandes:

| Raiz DSU | C8 total | Vértices | Arestas | (eta) |
|---:|---:|---:|---:|---:|
| 82674 | 7.514.389.521 | 109.231 | 240.468 | 131.238 |
| 175358 | 19.156.096.300 | 102.743 | 240.668 | 137.926 |
| 332438 | 18.804.173.848 | 76.763 | 183.524 | 106.762 |
| 545423 | 18.451.760.024 | 50.783 | 126.380 | 75.598 |

O resultado também mostra que a estrutura de graus e o histograma de coeficientes são mais informativos para a recorrência top-10 do que as medidas simples de tamanho nesta comparação descritiva. A raiz não é canônica; os atributos pertencem ao grafo bipartido de incidência rotulado sobre F5.

## Sinais negativos e estratos

As contribuições negativas em módulo têm somente três classes D8 elegíveis por direção. Os coeficientes de associação correspondentes são reportados no artefato, mas tratados como exploratórios devido ao pequeno número de classes que alimenta os rankings.

O grupo de MI local positiva reproduz as mesmas raízes recorrentes principais do grupo global; como é subconjunto do global, não é replicação independente. O complemento de MI local nula tem zero classes elegíveis por ausência de suporte comum entre holonomias.

## Conclusão AH.7.14

1. O crosswalk estrutural é completo e sem perda: todos os 35.294 componentes AH.7.1 foram associados a registros 583-AB.
2. Os componentes que aparecem nos rankings top-10 têm medianas de tamanho, C8, número ciclomático e graus muito superiores às dos demais.
3. Na população inteira, a frequência de recorrência tem correlação de postos fraca com tamanho e C8 ((ho) em torno de 0,04–0,07), mas associação positiva moderada com entropia dos graus de linha, máximo grau de linha e entropia dos coeficientes ((ho) em torno de 0,25–0,31).
4. O sinal da contribuição importa: a análise negativa tem apenas três classes elegíveis e não deve ser misturada à positiva.
5. Não há base para declarar mecanismo causal ou topológico. A regularidade encontrada orienta uma etapa futura: testar se os componentes recorrentes pertencem às famílias de perfis exatos de 583-CQ/583-CX e se a recorrência é explicada por coortes estruturais repetidas.

A conclusão é descritiva e finita. Não há p-valores, inferência IID, causalidade, independência ou invariância topológica demonstradas.

## Retificação interpretativa — AH.7.17

As correlações desta etapa usam contagens de aparição por raiz em listas top-10. AH.7.17 provou que os membros de uma classe exata têm matrizes C8 idênticas e que o top-10 seleciona apenas prefixos por raiz crescente dentro de empates. Portanto, as correlações e contrastes selecionado/não selecionado são sensíveis ao desempate e não constituem evidência de associação estrutural substantiva. Devem ser tratados como auditoria do comportamento do ranking truncado, não como propriedade dos componentes. A análise corrigida deve usar escores por classe exata.
