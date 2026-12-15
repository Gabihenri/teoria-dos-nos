# Etapa 407 — relatores completos e busca no fecho normal — 15/12/2026

## Objetivo

Depois da inversão \(x_3\mapsto x_3^{-1}\) identificada na Etapa 406, comparar os relatores completos da apresentação candidata do fecho da trança com os dois relatores semissimpliciais da apresentação reduzida da Etapa 329.

A base comum é \((g_{665},g_{68},g_{668})\), codificada por \((1,2,3)\). Primeiro aplica-se a substituição já certificada da Etapa 329 à apresentação de fecho e, em seguida, inverte-se o terceiro gerador dessa base.

## Resultado exato

Comprimentos dos três relatores candidatos após a transformação: \(12,10,22\). Os dois relatores semissimpliciais têm comprimento 10.

O segundo relator candidato coincide com o segundo relator semissimplicial até conjugação cíclica e inversão. A busca registrou deslocamento cíclico 8 e sinal \(-1\). Também foi obtido um testemunho de pertinência em cada direção: cada um desses dois relatores é conjugado ao inverso do outro.

Portanto, **um dos dois geradores normais independentes já está identificado exatamente**.

## Busca limitada de fecho normal

Foram enumerados todos os 43 conjugadores reduzidos de comprimento no máximo 2, em cada relator-fonte e em seus inversos. Para cada alvo, foram testados produtos de até quatro conjugados.

Resultados:
- 1 dos 3 relatores candidatos tem testemunho de pertinência no fecho normal semissimplicial;
- 1 dos 2 relatores semissimpliciais tem testemunho de pertinência no fecho normal candidato;
- os dois testemunhos positivos correspondem ao par de relatores já identificado por conjugação cíclica;
- não foram encontrados testemunhos dentro desses limites para os outros relatores.

A ausência de testemunho é inconclusiva: não prova que os relatores restantes não pertençam ao fecho normal correspondente.

## Consequência

A apresentação candidata tem três relatores de fecho e a apresentação semissimplicial tem dois. A Etapa 407 identifica exatamente um relator comum (até conjugação e inversão), mas **não demonstra igualdade dos fechos normais**. Logo, ainda não há certificado de isomorfismo entre as apresentações completas sob essa marcação.

A Etapa 373 também registra que \(\beta=\gamma^3\) preserva exatamente a palavra de bordo \(x_1x_2x_3\). Essa identidade sugere uma relação explícita de redundância entre os três relatores \(x_i^{-1}\beta(x_i)\), que será formalizada e verificada na etapa seguinte antes de tentar uma busca mais ampla.

## Arquivos e verificação

- Script: `scripts/borromean_stage407_full_relator_normal_closure.py`.
- Certificado: `certificados/borromean_stage407_full_relator_normal_closure.json`.
- Workflow: `.github/workflows/borromean-stage407.yml`.
- CI: [49518528000](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49518528000), conclusão `success`.

**Classificação:** identificação exata de um relator; busca finita inconclusiva para os demais; igualdade dos grupos completos ainda não provada.
