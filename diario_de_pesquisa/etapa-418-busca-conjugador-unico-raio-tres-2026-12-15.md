# Etapa 418 — busca de conjugador único de raio três — 15/12/2026

## Pergunta

A obstrução homológica da Etapa 417 pode ser contornada por uma automorfia que envie um único meridiano a um conjugado não trivial de outro meridiano assinado, usando conjugador de comprimento maior que dois?

## Espaço de busca

Partimos diretamente dos três relatores da apresentação de Wirtinger no certificado da Etapa 329. Para cada uma das 48 permutações assinadas dos três meridianos, escolhemos um dos três lugares e permitimos que somente o conjugador desse lugar seja não trivial; os outros dois conjugadores são a palavra vazia. O conjugador escolhido percorre todas as palavras livres reduzidas de comprimento até três no alfabeto de seis letras assinadas.

O número de conjugadores é
\[
1+6+6\cdot5+6\cdot5^2=187.
\]
Logo, o espaço examinado tem
\[
48\cdot3\cdot187=26,928
\]
candidatos. Os casos com conjugador vazio aparecem uma vez por lugar, uma repetição deliberada e documentada.

O critério, idêntico ao das etapas 415–416, exige que cada imagem de relator seja ciclicamente conjugada a exatamente um relator definidor ou ao seu inverso, com correspondência bijetiva. Todas as operações são feitas com palavras livres reduzidas e comparação exata.

## Resultado

- Candidatos examinados: 26.928.
- Candidatos sintáticos aceitos: 126.
- Aplicações distintas induzidas nos geradores: 6.
- Imagens meridianas genuinamente conjugadas entre as aplicações aceitas: 0.

As seis aplicações distintas coincidem com as seis permutações assinadas da Etapa 414. Portanto, nesta busca de raio três com no máximo um conjugador não vazio, nenhuma imagem meridiana genuinamente conjugada sobrevive ao teste de relatores.

## Interpretação e limites

O resultado amplia o raio dos conjugadores de dois para três, mas restringe a busca a no máximo um conjugador não vazio por candidato. Não testa três conjugadores simultaneamente não triviais, nem classifica automorfismos gerais. A condição de correspondência individual de relatores é um critério suficiente para os mapas aceitos; sua falha não exclui preservação do fecho normal por produtos arbitrários de conjugados.

A Etapa 417 permanece válida: não foi encontrada, nesta faixa adicional, uma automorfia genuína capaz de levantar a correção homológica da Etapa 412. A lacuna periférica continua aberta: ainda faltam comparação de palavras baseadas completas, meridianos e longitudes dos quatro toros periféricos e demonstração de extensão geométrica ao exterior. Não se conclui isotopia ambiente nem se afirma originalidade.

## Reprodutibilidade

- Script: `scripts/borromean_stage418_radius_three_single_conjugator_search.py`.
- Certificado: `certificados/borromean_stage418_radius_three_single_conjugator_search.json`.
- Workflow: `.github/workflows/borromean-stage418.yml`.
- CI: [49523865587](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49523865587), `success` (job `verify-stage418`; busca e publicação aprovadas).
- Certificado publicado pelo workflow: commit [`a7aab50e8dd0b0538191ac8cb8e62a7cf69b2846`](https://github.com/Gabihenri/teoria-dos-nos/commit/a7aab50e8dd0b0538191ac8cb8e62a7cf69b2846).

**Classificação:** busca exaustiva exata no espaço finito declarado; 26.928 candidatos, 126 descrições aceitas, seis aplicações distintas e nenhuma imagem meridiana genuinamente conjugada. Resultado limitado, não classificação geral.
