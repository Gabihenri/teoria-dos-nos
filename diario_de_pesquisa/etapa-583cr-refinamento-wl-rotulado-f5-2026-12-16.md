# Etapa 583-CR — refinamento 1-WL do grafo bipartido rotulado por coeficientes

**Data:** 16/12/2026  
**Estado:** homologada; CI 49716064269 aprovada; artefato 16961108300 baixado e inspecionado.

## Objetivo

Refinar a classificação agregada dos componentes da Etapa 583-CQ por Weisfeiler–Leman unidimensional (1-WL), no grafo bipartido de incidência da matriz esparsa auditada. Os vértices são tipados como linhas ou colunas, e cada aresta recebe como rótulo seu coeficiente não nulo em \(\mathbb F_5\).

## Método executado

A cor inicial registra o lado bipartido e o grau. Em cada rodada, a assinatura de um vértice contém seu lado, sua cor anterior e o multiconjunto ordenado dos pares (rótulo da aresta, cor do vizinho). As cores são canonizadas por ordenação lexicográfica das assinaturas. Foram executadas três rodadas e, ao final, cada componente recebeu um fingerprint formado pelo histograma de cores, separado entre vértices-linha e vértices-coluna.

## Resultado certificado

- Matriz: 1.629.156 linhas, 791.676 colunas e 2.984.225 coeficientes não nulos.
- Grafo: 647.441 componentes totais, das quais 40.709 não triviais.
- Classes de cores após as rodadas 1, 2 e 3: 19.959, 87.693 e 166.853.
- Contagens brutas de IDs de cor numericamente diferentes entre rodadas: 1.813.035, 1.798.650 e 1.807.620. **Ressalva:** como as cores são renumeradas canonicamente em cada rodada, esses números não medem divisões reais das classes; a auditoria correta da partição é realizada na 583-CS.
- Fingerprints distintos entre componentes não triviais: 26.
- Classes de fingerprints repetidos: 22, abrangendo 40.705 componentes.
- Quatro componentes não triviais têm fingerprint único.

### Comparação com a 583-CQ

A comparação dos artefatos da 583-CR e da 583-CQ confirma que os 22 grupos repetidos de 1-WL coincidem, como multiconjunto de (número de linhas, número de colunas, multiplicidade), com as 22 coortes de perfis exatos da 583-CQ. Essa comparação agregada não subdividiu nenhuma das coortes repetidas segundo essas dimensões e multiplicidades. Ela não identifica canonicamente os membros das classes nem certifica equivalência de grafos ou matrizes.

Nas oito coortes de multiplicidade 35 já destacadas na 583-CQ, o refinamento também não as separou em classes menores por fingerprint agregado. Os tamanhos de fingerprint (número de classes de cor) nessas oito famílias são, respectivamente, 672, 1.075, 1.779, 1.475, 1.293, 2.687, 3.050 e 3.514.

## Reprodutibilidade

- Workflow: `49716064269`, conclusão `success`.
- HEAD do workflow: `f3a6473dd8d6bf1c58112818a06e80feb7cf3ca6`.
- Artefato: `borromean-stage583cr-coefficient-labelled-wl`, ID `16961108300`.
- SHA-256 do ZIP: `f84f7943f19b65b04fed01d98e3dbf0236728a6cce579ce9db73e0359304b41e`.
- Hash da entrada original: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- Hash do JSONL comprimido de equações: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- Certificado versionado: `certificados/borromean_stage583cr_wl_f5.json`.

## Interpretação e limites

Fingerprints diferentes provam que os componentes não são isomorfos como grafos bipartidos com rótulos de aresta preservados. Fingerprints iguais significam apenas que não foram distinguidos por estas três rodadas de 1-WL rotulado; não provam isomorfismo. A comparação com 583-CQ é agregada e não constitui certificado canônico de isomorfismo.

Toda a análise permanece restrita ao grafo de incidência da matriz exportada e aos rótulos em \(\mathbb F_5\). Não estabelece base canônica do núcleo, equivalência com a representação original, simetria geométrica ou conjugação não linear.
