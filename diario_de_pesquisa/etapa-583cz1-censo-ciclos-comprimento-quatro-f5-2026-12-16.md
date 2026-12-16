# Etapa 583-CZ.1 — censo inicial de ciclos de comprimento quatro

**Data:** 16/12/2026  
**Estado:** homologada; CI 49729203220 aprovada; certificado 16966433646 auditado independentemente.

## Objetivo

Iniciar a passagem da dimensão global do espaço de ciclos para a estrutura dos ciclos simples nos grafos bipartidos de incidência das equações esparsas sobre F5. Esta subetapa limita-se a reconstruir o grafo de incidência certificado e contar ciclos simples de comprimento quatro (quadrados), com distribuição por componente.

## Fonte e proveniência

- Repositório: `Gabihenri/teoria-dos-nos`, branch `main`.
- Fonte: artefato da Etapa 583-CC, run **49709895701**, artifact **16957779751**, `borromean-stage583cc-sparse-equations-f5`.
- SHA-256 do ZIP de origem: `d067c3ee8067f671390cc287c6ea7bba95c0c43a8447356a26f772500640a426`.
- SHA-256 do JSONL gzip: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- Entrada: 1.629.156 linhas escalares, 791.676 colunas e 2.984.225 coeficientes não nulos.

O grafo é bipartido: um lado representa as equações escalares e o outro as incógnitas globais. Cada coeficiente não nulo representa uma aresta. Os rótulos em F5 são preservados na fonte, mas a contagem de ciclos desta etapa considera apenas a incidência (presença/ausência da aresta).

## Método exato

1. Reconstrução das adjacências diretamente dos pares coluna/coeficiente do JSONL, usando a linha como vértice-equação e a coluna global como vértice-incógnita.
2. Recalculo das componentes conexas e do número ciclomático por componente, conferindo os totais homologados em 583-CX/583-CY.
3. Enumeração de cada par de vizinhos em ambos os lados bipartidos. Um ciclo simples de comprimento quatro é determinado por dois vértices de um lado que compartilham dois vizinhos distintos do outro lado.
4. Contagem canônica por pares ordenados de vértices, sem duplicação de orientação ou ponto inicial.
5. Dupla contagem independente: uma enumeração pelo lado das equações e outra pelo lado das incógnitas. Os totais devem coincidir exatamente.
6. Agregação da quantidade de quadrados por componente conexa.

## Resultado preliminar observado localmente

A reconstrução reproduziu:
- 1.629.156 vértices-equação;
- 791.676 vértices-incógnita;
- 2.984.225 arestas;
- 40.709 componentes não triviais e 606.732 vértices isolados;
- soma dos números ciclomáticos: 1.210.834;
- partição das componentes não triviais: 19.800 árvores, 1.505 unicíclicas e 19.404 multicíclicas.

A contagem de ciclos simples de comprimento quatro foi **13.564.794**. As duas enumerações independentes concordaram exatamente:
- lado das equações: 13.564.794;
- lado das incógnitas: 13.564.794.

Foram identificadas 329 componentes com pelo menos um quadrado; as outras 40.380 componentes não triviais não contêm ciclos de comprimento quatro. A distribuição por componente foi exportada no JSON preliminar local. Estes números ainda aguardam reprodução pela CI e auditoria do certificado publicado.

## Arquivos

- Código: `scripts/borromean_stage583cz_cycle_census.cpp`.
- Workflow: `.github/workflows/verify-stage583cz1.yml`.
- Certificado esperado: `artifacts/borromean_stage583cz_cycle_census_f5.json`.
- Artefato esperado: `borromean-stage583cz1-cycle-census-f5`.

## Limites e ressalvas

- Esta subetapa conta somente ciclos simples de comprimento quatro. Não conta ciclos de comprimento 6, 8 ou superiores.
- A dimensão do espaço de ciclos (1.210.834) não determina o número de ciclos simples; não há contradição em haver muito mais ciclos simples do que a dimensão.
- A contagem é um invariante combinatório do grafo de incidência não orientado. Não é a nulidade da matriz original sobre F5, nem um invariante topológico de nós ou enlaces.
- A redução de coeficientes a presença/ausência de aresta descarta os valores não nulos como rótulos. Uma análise de ciclos rotulados exigirá uma etapa distinta.
- Não se conclui equivalência de matrizes, conjugação não linear, levantamento de soluções ou equivalência geométrica do sistema de origem.
- Não homologar até a CI aprovar e o certificado ser conferido independentemente.

## Homologação e auditoria

- CI: [49729203220](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49729203220), conclusão `success`; sete etapas operacionais concluídas, incluindo download, verificação SHA-256, compilação, censo e upload.
- Artefato: 16966433646, `borromean-stage583cz1-cycle-census-f5`.
- SHA-256 do ZIP do certificado CI: `da9235a26baa8b6357cef183bb97b64b09b8131694feb336d2219e4be59d6dca`.
- SHA-256 do certificado JSON do artefato: `5df784cb316d2ed21ec6da2411c9ee9d8cfd431473f01ce516c2bbe44bb9154e`.
- A auditoria independente recuperou novamente o artefato 583-CC, verificou o hash do JSONL gzip, reconstruiu as adjacências e repetiu a enumeração pelos dois lados bipartidos. Os dois totais foram exatamente 13.564.794.
- A soma do histograma por componente reproduz 13.564.794; as frequências somam exatamente 40.709 componentes.
- As quatro componentes gigantes concentram 5.770.074 quadrados (42,54% do total), apesar de serem apenas quatro componentes. Ao todo, 329/40.709 componentes (0,8082%) contêm quadrados.
- Certificado versionado: `certificados/borromean_stage583cz_cycle_census_f5.json`.

A etapa fica homologada somente para o censo exato de ciclos simples de comprimento quatro, com os limites acima preservados. Ciclos de comprimento 6 ou maior permanecem em aberto para a próxima subetapa.
