# Etapa 416 — busca de conjugadores de comprimento até dois — 15/12/2026

## Pergunta

A classificação da Etapa 414 e a busca de raio um da Etapa 415 mudam quando cada meridiano pode ser enviado a um conjugado de outro meridiano assinado,
\[
m_i\longmapsto q_i m_{p(i)}^{\varepsilon_i}q_i^{-1},
\]
com conjugadores livres de comprimento até dois?

## Espaço de busca e método

Usamos os seis símbolos assinados \(m_1^{\pm1},m_2^{\pm1},m_3^{\pm1}\). O número de palavras livres reduzidas de comprimento até dois é
\[
1+6+6\cdot5=37.
\]
Para cada uma das 48 permutações assinadas, escolhemos independentemente três conjugadores, totalizando
\[
48\cdot37^3=2,431,344
\]
candidatos.

A apresentação de Wirtinger é lida diretamente do certificado da Etapa 329. As imagens dos relatores são calculadas como palavras livres reduzidas. O critério de aceitação exige que cada imagem seja conjugada ciclicamente a exatamente um relator definidor ou ao seu inverso, e que a correspondência dos três relatores seja bijetiva. A verificação é exata e usa conjuntos pré-computados de rotações cíclicas.

## Resultado certificado

Foram examinados os 2.431.344 candidatos. O critério aceitou 750 escolhas sintáticas de conjugadores, mas elas induzem somente seis aplicações distintas nos geradores:
\[
m_i\mapsto m_{p(i)}^{\varepsilon_i}.
\]
As seis são exatamente as aplicações da Etapa 414: a permutação é arbitrária e os três sinais são iguais à paridade da permutação.

Portanto, dentro do raio dois e sob o critério de correspondência cíclica bijetiva dos relatores, nenhuma imagem meridiana genuinamente conjugada sobrevive: todas as aplicações distintas resultantes reduzem a permutações assinadas simples.

## Interpretação e limites

Este resultado amplia a busca da Etapa 415 de comprimento um para comprimento dois. Não é uma classificação de conjugadores de comprimento arbitrário, nem de todos os automorfismos do grupo Borromeano.

O critério de relator usado é suficiente para certificar os candidatos aceitos; a ausência de aceitação não demonstra, por si só, que uma transformação não preserve o fecho normal por produtos arbitrários de conjugados dos relatores.

Ainda não se compararam as palavras de longitude periférica baseadas completas sob todas as aplicações encontradas, nem se provou extensão a homeomorfismo do exterior ou isotopia ambiente dos pares de enlaces.

## Reprodutibilidade

- Script: `scripts/borromean_stage416_conjugator_radius_two_search.py`.
- Certificado: `certificados/borromean_stage416_conjugator_radius_two_search.json`.
- Workflow: `.github/workflows/borromean-stage416.yml`.
- Execução de verificação da busca: [49522246688](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49522246688) — cálculo aprovado; etapa de publicação inicialmente falhou por conflito de sincronização do certificado. A publicação foi corrigida no workflow e submetida a nova execução.

**Classificação:** busca exaustiva de raio dois; 2.431.344 candidatos, 750 descrições aceitas e seis aplicações distintas, coincidentes com a Etapa 414. Nenhuma conclusão de completude fora do limite declarado.
