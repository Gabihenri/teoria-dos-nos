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
