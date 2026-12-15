# Etapa 415 — busca exaustiva com conjugadores de comprimento até um — 15/12/2026

## Pergunta

A classificação da Etapa 414 muda se permitirmos que cada meridiano seja enviado a um conjugado de um meridiano assinado?
\[
m_i\longmapsto q_i m_{p(i)}^{\varepsilon_i}q_i^{-1}.
\]

Nesta etapa limitamos explicitamente cada conjugador \(q_i\) ao conjunto
\[
\{1,m_1,m_1^{-1},m_2,m_2^{-1},m_3,m_3^{-1}\}.
\]
Portanto, trata-se de uma busca finita de raio um na métrica de palavras livres, não de uma classificação irrestrita.

## Método

Partimos da apresentação de Wirtinger certificada na Etapa 329. Para cada uma das 48 permutações assinadas e cada uma das \(7^3\) escolhas independentes de conjugadores, calculamos exatamente as imagens livres reduzidas dos três relatores.

Um candidato é aceito se cada imagem de relator é uma conjugada cíclica de exatamente um dos três relatores originais ou de seu inverso, e se a correspondência entre os três relatores é bijetiva. Esse critério é suficiente para preservar o fecho normal e induzir um endomorfismo do grupo apresentado.

Número total de candidatos:
\[
48\cdot 7^3=16,464.
\]

## Resultado

Foram aceitos 162 candidatos sintáticos. Entretanto, eles produzem somente seis aplicações distintas nos geradores.

Em todos os 162 candidatos aceitos, cada conjugador \(q_i\) é vazio ou igual a \(m_{p(i)}^{\pm1}\). Como essas palavras comutam com o meridiano que conjugam,
\[
q_i m_{p(i)}^{\varepsilon_i}q_i^{-1}
=m_{p(i)}^{\varepsilon_i}.
\]
Assim, nenhum dos 162 candidatos produz uma imagem genuinamente conjugada por palavra não centralizante.

As seis aplicações distintas são precisamente as seis automorfias por permutações assinadas da Etapa 414: a permutação subjacente é arbitrária e os três sinais são todos iguais à paridade da permutação. Não surgiu nenhuma nova automorfia com imagens meridianas genuinamente conjugadas dentro do raio um.

## Interpretação e limites lógicos

O resultado é uma conclusão exata sobre a busca finita especificada. Não se deve interpretar a ausência de candidatos como prova de que não existem automorfismos com conjugadores de comprimento maior.

Além disso, o critério de relator empregado é suficiente: uma falha nesse teste não prova, por si só, que a transformação não preserve o fecho normal por uma expressão mais complexa como produto de conjugados dos relatores.

A etapa não classifica todas as automorfias do grupo, não compara palavras de longitude baseadas completas e não prova extensão a homeomorfismos do exterior. Nenhuma conclusão sobre isotopia ambiente dos pares de enlaces decorre daqui.

## Reprodutibilidade

- Script: `scripts/borromean_stage415_conjugator_radius_one_search.py`.
- Certificado: `certificados/borromean_stage415_conjugator_radius_one_search.json`.
- Workflow: `.github/workflows/borromean-stage415.yml`.
- CI: [49521699049](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49521699049), `success`.

**Classificação:** busca exaustiva de raio um; 16.464 candidatos examinados, 162 descrições aceitas que colapsam a seis automorfias já conhecidas. Nenhuma imagem meridiana genuinamente conjugada foi encontrada nessa faixa.
