# Etapa 583-CZ.3-AF — proveniência pré-soma das arestas da matriz CC

**Data:** 16/12/2026  
**Estado:** implementação registrada; CI 49773114008 em execução no momento desta anotação. Nenhum resultado numérico foi homologado ainda.

## 1. Pergunta

A Etapa 583-CZ.3-AD identificou a fórmula de cada coeficiente final da matriz CC como diferença de até duas contribuições matriciais:
\[ L_{(T,S,t,s),(A,B,a,b)} = \mathbf 1_{S=B}\mathbf 1_{s=b}G[T,A]_{t,a} - \mathbf 1_{T=A}\mathbf 1_{t=a}G[B,S]_{b,s}. \]

A Etapa 583-CZ.3-AE contou os coeficientes depois da soma em F5, sem separar os dois termos. Esta etapa materializa a proveniência de cada aresta não nula, preservando separadamente a contribuição positiva do primeiro somatório e a contribuição negativa do segundo.

## 2. Método implementado

O script `scripts/borromean_stage583cz3af_edge_provenance_f5.py` reutiliza a reconstrução determinística do sistema CC, a partir do input arquivado e verificado pelo hash SHA-256 `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.

Para cada linha escalar e cada coluna compartilhada, calcula:
- `left`: contribuição agregada de G[T,U]N[U,S];
- `right`: contribuição agregada de -N[T,U]G[U,S];
- `final = left + right (mod 5)`.

Cada coeficiente não nulo final é emitido como registro compacto `[row_id, column_id, left, right, final]`. Os pares de contribuição que se anulam em F5 não viram arestas do grafo final, mas são contabilizados separadamente como cancelamentos. A partição distingue `left_only`, `right_only`, `both_sum` e `both_cancel`.

O script exige a reconstrução de exatamente 1.629.156 linhas, 791.676 colunas e 2.984.225 arestas finais não nulas. O workflow `.github/workflows/verify-stage583cz3af.yml` restaura a fonte arquivada, verifica o hash e executa a auditoria.

## 3. Artefato pretendido

- `artifacts/borromean_stage583cz3af_edge_provenance_f5.jsonl.gz`
- `artifacts/borromean_stage583cz3af_edge_provenance_f5.manifest.json`

O artefato preserva a decomposição pré-soma de cada aresta final e será a entrada para a etapa seguinte: enriquecer os ciclos C8 com a sequência de tipos de proveniência de suas oito arestas e testar se a dominância quadrática observada está concentrada em padrões específicos.

## 4. Limites lógicos

Esta etapa não prova que os produtos de rótulos dos ciclos C8 sejam quadrados, não demonstra a positividade universal de C8_{1,4}-C8_{2,3}, e não estabelece um invariante topológico do enlace. A classificação por proveniência é um refinamento do grafo de incidência da matriz CC, não uma identificação com multicurvas de Khovanov de KWZ.

O arquivo contém apenas as arestas finais não nulas com seus dois termos separados; pares que se cancelam são resumidos no manifesto, pois não pertencem ao grafo de incidência final. Se a etapa posterior precisar estudar também tais cancelamentos em células específicas, será necessário preservar uma tabela adicional dos pares cancelados.

## 5. Homologação

- Commit do script: `2a7756a9e8415e05e762eadb2852b22ac9fbd3a4`.
- Commit do workflow: `960064f60ff9af8daef32ad0e41f26154be9f8f4`.
- Execução CI: `49773114008`.
- Estado observado nesta anotação: `in_progress`, etapa de reconstrução e emissão da proveniência.
- Não registrar contagens ou alegar homologação até a conclusão bem-sucedida e inspeção do manifesto/artefato.