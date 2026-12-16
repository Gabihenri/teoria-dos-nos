# Etapa 583-CZ.3-AF — proveniência pré-soma das arestas da matriz CC

**Data:** 16/12/2026  
**Estado:** homologada; CI 49773114008 aprovada e artefato inspecionado independentemente.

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
## 6. Resultado homologado

A execução `49773114008` terminou com sucesso. O artefato contém 2.984.225 arestas não nulas, cada uma registrada com suas duas contribuições pré-soma. A leitura independente de todos os registros confirmou:

- 1.307.830 arestas `left_only` (contribuição positiva do primeiro somatório);
- 1.676.395 arestas `right_only` (contribuição negativa do segundo somatório);
- zero arestas com ambas as contribuições não nulas;
- zero cancelamentos entre os dois somatórios no suporte final;
- para cada registro, o coeficiente final coincide com `left + right (mod 5)`;
- as contagens por operador são X: 605.476 à esquerda e 778.896 à direita; Y: 702.354 à esquerda e 897.499 à direita.

A soma das duas classes é exatamente 2.984.225. A auditoria independente percorreu todos os registros, confirmou 1.026.774 linhas com pelo menos uma aresta e grau máximo de linha 56, em concordância com o censo AE.

**Conclusão exata desta etapa:** no sistema CC exportado, o suporte não nulo dos dois somatórios é disjunto. Cada aresta do grafo de incidência tem proveniência única: um dos dois termos, nunca a soma de ambos. Portanto, a redução módulo 5 não está escondendo cancelamentos entre esses dois termos nas arestas que permanecem no grafo. Isso é uma propriedade da exportação matricial finita auditada, não uma prova topológica.

## 7. Reprodutibilidade e certificados

- CI: `49773114008` — `success`.
- Artefato: `16986338817`, ZIP SHA-256 `4af6c9b6c8dbebfa8b77c5ec0ec5f4bff52dd5937bec4bc310bed88dafcede1`.
- Arquivo comprimido de proveniência: 13.286.735 bytes; SHA-256 `979a8e0d6802df998d3637bec5aef65311d8a6b5e4794c03018cf03946b315ce`.
- SHA-256 do fluxo descompactado: `073659c36b5731cb228a432cd5231f3b14aa42adc194c2fd63944bcb86ecdd9e`.
- Certificado versionado: `certificados/borromean_stage583cz3af_edge_provenance_f5.json`.

A próxima etapa pode agora atribuir a cada aresta um tipo binário de proveniência (L/R) e estudar as palavras de oito letras induzidas nos ciclos C8. O primeiro teste deve ser a distribuição dessas palavras e de suas órbitas sob rotações e reversão, sem pressupor que qualquer padrão implique produto quadrado.
