# Etapa 583-CZ.2 — censo de ciclos simples de comprimento seis

**Data:** 16/12/2026  
**Estado:** homologada; CI 49729652416 aprovada; certificado 16967084014 auditado independentemente.

## Objetivo

Contar ciclos simples de comprimento seis no grafo bipartido de incidência reconstruído da fonte esparsa homologada na Etapa 583-CC. O objeto contado é o grafo não rotulado por coeficientes: cada não nulo da matriz original produz uma aresta.

## Fonte

- Artefato de origem 583-CC: run 49709895701, artifact 16957779751.
- SHA-256 do JSONL gzip: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- 1.629.156 vértices-equação; 791.676 vértices-incógnita; 2.984.225 arestas; 40.709 componentes não triviais.

## Método combinatório

Em cada lado do grafo bipartido, constrói-se o grafo de projeção: dois vértices do lado-base são adjacentes quando compartilham ao menos um vizinho no lado oposto. Um ciclo de comprimento seis corresponde a um trio não ordenado de vértices-base que forma um triângulo de projeção, junto com uma escolha injetiva de três vértices opostos distintos, um para cada par do trio.

Para conjuntos de vizinhos compartilhados A, B, C, o número de escolhas injetivas é calculado por inclusão-exclusão:
[
|A||B||C|-|A\cap B||C|-|A\cap C||B|-|B\cap C||A|+2|A\cap B\cap C|.
]
Cada hexágono é contado uma vez pelo trio de vértices de um lado. O procedimento é repetido independentemente trocando os lados bipartidos. Comparam-se a contagem total e o histograma de ciclos por componente.

## Resultado local preliminar

A execução independente no ambiente local produziu:
- triângulos no grafo de projeção do lado das equações: 36.765.931;
- triângulos no grafo de projeção do lado das incógnitas: 31.116.438;
- ciclos simples de comprimento seis, enumerados pelo lado das equações: **1.221.937.183**;
- ciclos simples de comprimento seis, enumerados pelo lado das incógnitas: **1.221.937.183**;
- os histogramas por componente também coincidem exatamente;
- 40.709 componentes não triviais.

O histograma por componente no resultado local:
`0:40380; 122801:45; 245602:35; 368403:35; 491204:35; 1079856:35; 1776100:35; 5244688:35; 5447600:35; 5650512:35; 86955692:1; 130254425:1; 139605557:1; 148956689:1`.

A soma ponderada do histograma reproduz exatamente 1.221.937.183. As quatro componentes de maior contagem concentram 505.772.363 hexágonos, aproximadamente 41,39% do total.

## Correção explícita do ensaio inicial

Um primeiro protótipo exploratório produziu 152.892 e 851 triângulos. A auditoria do código revelou que ele construiu pares no lado errado e, portanto, não enumerou os trios de vértices de equação pretendidos. Esse número é **inválido e está formalmente retirado**. O código versionado nesta etapa constrói os pares corretos e executa as duas enumerações independentes; os valores válidos preliminares são os registrados acima. A CI deverá reproduzi-los antes da homologação.

## Arquivos

- Implementação: `scripts/borromean_stage583cz2_six_cycle_census.cpp`.
- Workflow: `.github/workflows/verify-stage583cz2.yml`.
- Certificado esperado: `certificados/borromean_stage583cz2_six_cycle_census_f5.json`.

## Ressalvas

- Esta etapa conta somente ciclos simples de comprimento seis, não ciclos de comprimento 8 ou superior.
- Triângulos nos dois grafos de projeção podem ter totais diferentes; o invariante que deve coincidir é o número de ciclos de comprimento seis e sua distribuição por componente.
- A dimensão do espaço de ciclos (1.210.834) não é o número de ciclos simples.
- Trata-se de invariante combinatório do grafo de incidência sem rótulos de coeficientes; não é nulidade da matriz sobre F5, nem invariante de nó ou enlace.
- Não homologar sem CI aprovada e auditoria independente do certificado publicado.

## Homologação e auditoria

- CI: [49729652416](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49729652416), conclusão `success`; download, hash da fonte, compilação estrita, contagens nos dois lados e upload concluídos.
- Artefato CI: 16967084014, `borromean-stage583cz2-six-cycle-census-f5`.
- SHA-256 do ZIP do certificado CI: `456cda5ee2f58479014c2d1a522249ba41e2da5e8d68256509d2057d035e5f90`.
- SHA-256 do JSON extraído: `0e49b14cdb01c9321ec206a69976b77cac0d967a3c7ea8d5462a4db164b20b47`.
- Auditoria independente: o artefato foi baixado e descompactado; os hashes foram recalculados; a reconstrução local a partir da fonte 583-CC reproduziu as duas contagens, os dois números de triângulos de projeção e o histograma completo por componente.
- O histograma contém 40.709 componentes e sua soma ponderada é exatamente 1.221.937.183.
- As quatro maiores componentes concentram 505.772.363 hexágonos (41,3910%).
- Certificado versionado: `certificados/borromean_stage583cz2_six_cycle_census_f5.json`.

A Etapa 583-CZ.2 fica homologada exclusivamente para o censo de ciclos simples de comprimento seis, com as ressalvas de escopo acima.
