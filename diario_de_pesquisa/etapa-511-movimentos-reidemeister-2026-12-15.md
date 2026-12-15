# Etapa 511 — movimentos de Reidemeister — 15/12/2026

## Objetivo

Introduzir os três movimentos locais que caracterizam a equivalência por isotopia ambiente de enlaces em diagramas regulares: tipos I, II e III. Esta etapa prepara os exemplos básicos, sem ainda alegar classificação.

## Diagramas

O esquema vetorial `diagramas/reidemeister-moves.svg` apresenta os três movimentos. É um desenho didático esquemático; os sinais dos cruzamentos dependem da convenção de orientação e não são fixados pelo esquema.

## Verificação algébrica

O verificador `scripts/reidemeister_stage511.py` implementa palavras reduzidas no grupo livre e a ação de Artin das tranças:
- Tipo I: a relação de Wirtinger local de um laço que retorna à mesma aresta reduz à identidade;
- Tipo II: dois cruzamentos consecutivos de sinais opostos induzem automorfismos inversos em F2, cuja composição é a identidade;
- Tipo III: os dois lados induzem a mesma automorfismo de F3, verificando a relação de Yang–Baxter/Artin `sigma1 sigma2 sigma1 = sigma2 sigma1 sigma2`.

## Limites matemáticos

O cálculo certifica identidades algébricas locais na convenção de ação de Artin especificada. Não substitui o teorema de Reidemeister (a equivalência de diagramas regulares por uma sequência finita desses movimentos), cuja formulação e prova serão estudadas em seguida. Tampouco identifica por si só qualquer diagrama específico com um enlace nomeado.

## Bibliografia preliminar

- C. C. Adams, *The Knot Book*, capítulos introdutórios sobre diagramas e movimentos de Reidemeister.
- D. Rolfsen, *Knots and Links*, seção inicial sobre diagramas e equivalência.
- J. S. Birman, *Braids, Links, and Mapping Class Groups*, para a ação de Artin e relações de tranças.

Referências registradas como bibliografia preliminar, a conferir em edição e paginação antes de citações formais. Nenhuma alegação de originalidade ou prioridade. Estudo em andamento.

## Homologação

Aguardar a CI e inspecionar o resultado antes de marcar a etapa como concluída.
