# Etapa 583-CV — invariantes estruturais das classes exatas de componentes

**Data:** 16/12/2026  
**Estado:** homologada; CI 49725445412 aprovada; artefato 16966386279 auditado independentemente.

## Pergunta

As 26 classes de isomorfismo exato identificadas na Etapa 583-CU podem ser distinguidas por invariantes combinatórios mais simples, calculáveis diretamente dos grafos bipartidos de incidência rotulados por F5?

## Resultado principal

**Sim. As 26 classes são distinguidas já pelo histograma de graus do lado das colunas.** Os 26 representantes têm histogramas de graus de coluna distintos. Portanto, esse único invariante necessário para isomorfismo de grafos bipartidos que preservam os lados já prova que as 26 classes são duas a duas não isomorfas, sem precisar recorrer aos histogramas mais refinados.

A auditoria também encontrou:
- 26 assinaturas distintas no histograma de graus das linhas? **Não**: apenas 25; uma colisão entre duas classes.
- 26 assinaturas distintas no histograma de rótulos das arestas? **Não**: há colisão entre classes.
- 26 assinaturas distintas no histograma conjunto (grau da linha, grau da coluna, rótulo F5)? **Sim**: 26/26.
- Assinatura composta pelos quatro descritores: 26/26 distintas, sem grupos de colisão.

Assim, o histograma de graus do lado-coluna é suficiente para separar as classes neste conjunto específico; o perfil conjunto também separa todas. Isso é um resultado empírico exato para estas 26 classes, não uma afirmação universal de que o histograma de graus classifica grafos bipartidos em geral.

## Escopo e totais

- Campo: F5.
- Sistema de origem: 1.629.156 linhas, 791.676 colunas, 2.984.225 coeficientes não nulos.
- Componentes conexas totais: 647.441; não triviais: 40.709.
- Classes exatas: 26, conforme classificação 583-CU.
- 22 classes repetidas e 4 classes singleton; a soma das multiplicidades dos 26 representantes é 40.709.
- Refinamento 1-WL: estabilizou na rodada 16, com 288.351 cores finais.
- Multiplicidades das classes: quatro classes de multiplicidade 1; oito de multiplicidade 35; as demais têm multiplicidades 45, 1.365, 1.505 (duas), 2.485 (três), 2.870 (duas), 3.010, 3.735 e 5.235 (uma cada), 5.415 (duas).

## Procedimento e auditoria independente

O script reconstrói o grafo a partir das equações esparsas auditadas em 583-CC, verifica os hashes de entrada, recalcula a partição 1-WL até estabilização e calcula os invariantes para um representante de cada fingerprint estável. O artefato da execução foi inspecionado fora do runner.

Verificações independentes realizadas nos 26 representantes:
1. soma das frequências do histograma de graus de linha = número de vértices-linha;
2. soma ponderada dos graus de linha = número de arestas;
3. as mesmas duas verificações para o lado-coluna;
4. soma das frequências dos rótulos F5 = número de arestas;
5. soma do histograma conjunto = número de arestas;
6. multiplicidades somam exatamente 40.709;
7. contagens de assinaturas distintas recalculadas a partir dos dados serializados.

Todas as verificações passaram. Em particular, foram obtidos 26 histogramas distintos de graus de coluna, 25 histogramas distintos de graus de linha e 26 perfis conjuntos distintos. Não houve colisões na assinatura composta completa.

## Proveniência reproduzível

- CI: [49725445412](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49725445412), conclusão success.
- Artefato: 16966386279, `borromean-stage583cv-structural-invariants-f5`.
- SHA-256 do ZIP: `bded0360491db7ff77e19c2c876be5bd0fdb748341e134167941d022088e6790`.
- SHA-256 da fonte: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- SHA-256 das equações comprimidas: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- Tempo informado pelo programa: 176,928 s.

## Arquivos

- `scripts/borromean_stage583cv_structural_invariants.py`
- `.github/workflows/verify-stage583cv.yml`
- `certificados/borromean_stage583cv_structural_invariants_f5.json`

## Limites e interpretação

A distinção pelas distribuições de graus é uma classificação das 26 classes de componentes rotulados consideradas. Não fornece uma classificação geral de grafos bipartidos. Os invariantes descrevem os grafos bipartidos de incidência com rótulos em F5; não demonstram equivalência matricial geral, conjugação não linear, levantamento de soluções linearizadas, nem equivalência geométrica do sistema original.
