# Etapa 583-CU — isomorfismo exato dos componentes bipartidos rotulados

**Data:** 16/12/2026  
**Estado:** homologada após CI aprovada e auditoria independente do artefato.

## Motivação

A Etapa 583-CT estabilizou a partição 1-WL rotulada por coeficientes na rodada 16, produzindo 22 coortes repetidas que abrangem 40.705 componentes não triviais. Fingerprints iguais não garantiam isomorfismo. Esta etapa testou cada componente das 22 coortes por isomorfismo exato de grafos rotulados.

## Método

1. Reconstrução do grafo bipartido a partir do sistema esparso auditado em F5.
2. Recálculo da partição 1-WL até estabilização.
3. Comparação por VF2/GraphMatcher dentro de cada coorte repetida, exigindo preservação do lado bipartido, cor WL estável e rótulo da aresta em F5.
4. Exportação de bijeções explícitas de IDs globais para todas as correspondências positivas, com SHA-256.
5. Registro individual das comparações efetivamente realizadas.

## Execução e resultados

- CI GitHub Actions: **49720789983**, conclusão `success`.
- Artefato: `borromean-stage583cu-exact-isomorphism`, ID `16964402440`.
- SHA-256 do ZIP: `5b885d248946bf14b150ba1aba149f964647340d0f15c772fbb5c9dde2b59390`.
- Entrada: 1.629.156 linhas escalares, 791.676 colunas globais, 2.984.225 coeficientes não nulos; 647.441 componentes, das quais 40.709 não triviais.
- Refinamento 1-WL estabilizado em 16 rodadas, com 288.351 classes finais.
- As 22 coortes repetidas cobrem 40.705 componentes. Em cada coorte, VF2 encontrou exatamente uma classe de isomorfismo: **26 classes exatas entre as 40.709 componentes: 22 classes nas coortes repetidas e quatro fingerprints singleton**.
- Foram processados 40.705 componentes e realizadas 40.683 comparações; todas as 40.683 comparações registradas foram positivas. Não houve comparação negativa registrada.
- Foram emitidas 40.683 testemunhas explícitas, uma para cada componente que correspondeu a um representante.

## Auditoria independente do artefato

O ZIP foi baixado e inspecionado. Foram conferidos:
- 40.683 linhas de comparação e 40.683 testemunhas, com correspondência um-a-um entre componente, representante e hash;
- bijetividade de todas as 40.683 aplicações, sem colisões no domínio ou na imagem;
- SHA-256 de cada lista de pares, sem divergências;
- reconstrução independente do grafo de entrada a partir do artefato 583-CC, conferindo os hashes e os totais de componentes;
- preservação do lado bipartido e pertencimento dos vértices às componentes indicadas;
- preservação de todas as 2.151.338 arestas não orientadas verificadas, incluindo os rótulos dos coeficientes em F5, em todas as 40.683 testemunhas.

Nenhuma falha foi encontrada. A validação das arestas, junto com as bijeções e a igualdade do número de arestas em cada par, confirma os isomorfismos rotulados apresentados.

## Interpretação e limites

O resultado confirma que, dentro de cada uma das 22 coortes 1-WL repetidas, todos os componentes testados são isomorfos como grafos bipartidos com arestas rotuladas por coeficientes em F5. Portanto, os 40.705 componentes dessas coortes se agrupam em 22 classes exatas.

As quatro componentes com fingerprints singleton constituem quatro classes adicionais, distintas entre si e das demais, pois fingerprints 1-WL estáveis diferentes são invariantes sob isomorfismo rotulado. Assim, a classificação global dos 40.709 componentes não triviais resulta em 26 classes: 22 classes repetidas confirmadas por VF2 e quatro classes singleton separadas pelo invariante 1-WL. Não foi necessário executar VF2 entre coortes com fingerprints diferentes.

A saída negativa do algoritmo não constitui certificado formal compacto de não-isomorfismo. Não se conclui equivalência de matrizes sob mudanças gerais de base, equivalência de sistemas não lineares, conjugação não linear, equivalência geométrica ou levantamento ao sistema original. A conclusão é estritamente sobre os grafos bipartidos de incidência rotulados, nos dados e no campo F5 auditados.

## Arquivos

- Código: `scripts/borromean_stage583cu_exact_isomorphism.py`
- Workflow: `.github/workflows/verify-stage583cu.yml`
- Certificado: `certificados/borromean_stage583cu_exact_isomorphism_f5.json`
- Artefatos completos da execução: comparações JSONL gzip e testemunhas JSONL gzip no artefato CI acima.
