# Etapa 583-CW — fingerprint escalar mínimo das 26 classes

**Data:** 16/12/2026  
**Estado:** homologada; CI 49727924538 aprovada; artefato 16967211362 auditado independentemente.

## Resultado principal

O par
\[
(m_0,m_1)=(\text{número de vértices-coluna},\text{número de arestas})
\]
distingue todas as 26 classes exatas de componentes do grafo bipartido rotulado sobre F5.

Como (m_1) é a soma dos graus dos vértices-coluna, esse par é exatamente o prefixo dos dois primeiros momentos não normalizados do histograma de graus do lado-coluna. Assim, a Etapa 583-CV pode ser comprimida: não é necessário armazenar o histograma inteiro para identificar univocamente cada uma das 26 classes deste conjunto.

## Minimalidade coordenada a coordenada

Cada coordenada isolada produz apenas 25 assinaturas distintas:
- número de vértices-coluna: 25/26; colisão na cardinalidade 4, componentes representativas 183137 e 297418;
- número de arestas: 25/26; colisão no valor 8, componentes 119401 e 297418.

O par ordenado (colunas, arestas) produz 26/26 assinaturas distintas, sem colisões.

Comparações de controle:
- (número de vértices-linha, número de arestas): 25/26, colisão (4,8) entre 119401 e 297418;
- (número total de vértices, número de arestas): 26/26, sem colisões.

Portanto, a dupla (colunas, arestas) é um fingerprint escalar mínimo no sentido coordenado: nenhum dos dois números isolados separa todas as classes, mas o par separa.

## Abrangência e consistência

- 26 classes exatas, provenientes da Etapa 583-CU e descritas na 583-CV.
- 40.709 componentes não triviais cobertos pelas multiplicidades dos representantes.
- Soma das multiplicidades: 40.709.
- Todos os histogramas de graus de coluna somam o número de vértices-coluna e têm soma ponderada igual ao número de arestas.
- Totais dos histogramas de rótulos e dos perfis conjuntos também coincidem com as arestas em cada representante.

A CI baixa o artefato 583-CV, verifica o digest SHA-256 do ZIP de origem, revalida os totais dos descritores e produz o certificado de colisões e assinaturas. O artefato da 583-CW foi então inspecionado independentemente; as contagens de assinaturas e colisões foram recalculadas a partir das 26 linhas do certificado.

## Proveniência

- CI: [49727924538](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49727924538), conclusão success.
- Artefato: 16967211362, `borromean-stage583cw-minimal-scalar-fingerprint-f5`.
- SHA-256 do ZIP 583-CW: `e06b7151c29bb468d766c9eff29b25545c3f5d81352faddc4f65c37892468d3e`.
- SHA-256 do JSON de entrada 583-CV: `91bf0f81c4202c0e877b32f5f3752596eda2c8ff7328e2f2e7c6beebdcd368a8`.
- SHA-256 do ZIP de entrada 583-CV: `bded0360491db7ff77e19c2c876be5bd0fdb748341e134167941d022088e6790`.
- SHA-256 da fonte original: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- SHA-256 das equações comprimidas: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

## Arquivos

- `scripts/borromean_stage583cw_minimal_scalar_fingerprint.py`
- `.github/workflows/verify-stage583cw.yml`
- `certificados/borromean_stage583cw_minimal_scalar_fingerprint_f5.json`

## Limites

A dupla (número de vértices-coluna, número de arestas) é um fingerprint completo apenas para as 26 classes exatas deste conjunto finito. Não é um critério universal de isomorfismo de grafos. O resultado permanece no nível dos grafos bipartidos de incidência rotulados em F5 e não implica equivalência matricial geral, conjugação não linear, levantamento de soluções linearizadas ou equivalência geométrica do sistema original.
