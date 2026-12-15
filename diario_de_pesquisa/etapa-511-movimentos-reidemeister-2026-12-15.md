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

## Resultado e homologação

A execução GitHub Actions `49606188989` terminou com **success**; job `verify` (`152762667131`) aprovado. As três verificações algébricas passaram:
- RI: relação de Wirtinger local reduzida à identidade;
- RII: composição dos automorfismos de Artin de cruzamentos inversos é a identidade em F2;
- RIII: os dois lados induzem o mesmo automorfismo de F3, verificando a relação de tranças.

O verificador foi também conferido localmente para as composições em F2 e F3. Etapa 511 homologada no escopo descrito. Não houve artefato binário da CI; o código, os diagramas SVG e o registro textual estão versionados no repositório.
