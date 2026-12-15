# Etapa 583-D — busca de van Kampen com até quatro células

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49644483622](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49644483622), concluída com sucesso.  
**Artefato:** `borromean-stage583d-four-cell-van-kampen-audit` (ID 16927819506; SHA-256 do ZIP: `4a383f0316f0881a50b2c054abb01073e558ea94c5d7ec9fd001b9f4b1af9454`).

## Objetivo

Refinar os 684 mapas que sobreviveram ao teste integral de todos os 3.168 homomorfismos válidos do grupo de Borromeu em (S_4). Para cada mapa, testar as imagens dos três relatores no fecho normal gerado pelos relatores, com um orçamento limitado de até quatro células de van Kampen.

## Método

A família de mapas examinada é
[
m_i\longmapsto w_i m_{i+1}^{\epsilon_i}w_i^{-1},
]
com os três padrões de sinais já fixados nas etapas anteriores e conjugadores dos geradores de comprimento reduzido até 2.

Para as células de van Kampen, foram usados os 37 conjugadores reduzidos de comprimento até 2. Com três relatores e duas orientações, isso produz 222 células conjugadas orientadas.

Foi construído o dicionário exato (D) de todas as palavras reduzidas que são produtos ordenados de zero, uma ou duas dessas células. O dicionário contém 49.279 palavras distintas. Para cada palavra-alvo (W), a busca percorre (A\in D) e consulta (B=A^{-1}W\in D). Assim, toda fatoração em até quatro células é coberta, pois qualquer produto de até quatro fatores pode ser dividido em dois blocos de até dois fatores.

Foram feitas 2.052 consultas de pertinência, equivalentes a 101.120.508 sondagens ao dicionário. A validação da CI confirmou as dimensões e os totais do certificado.

## Resultado

Dos 684 sobreviventes de (S_4):
- 594 também são automorfismos do grupo livre (F_3), conforme a auditoria de Stallings da Etapa 583-A;
- 90 não são sobrejetivos em (F_3);
- 2.052 imagens de relatores foram testadas;
- 213 imagens de cada relator, consideradas separadamente, admitem preenchimento com até quatro células;
- **nenhum dos 684 candidatos** tem simultaneamente as três imagens dos relatores certificadas nesse orçamento.

| Padrão de sinais | Candidatos | Automorfismos de (F_3) | Passam R1 | Passam R2 | Passam R3 | Passam os três |
|---|---:|---:|---:|---:|---:|---:|
| ((+,-,-)) | 228 | 198 | 198 | 0 | 15 | 0 |
| ((-,+,-)) | 228 | 198 | 15 | 198 | 0 | 0 |
| ((-,-,+)) | 228 | 198 | 0 | 15 | 198 | 0 |
| **Total** | **684** | **594** | **213** | **213** | **213** | **0** |

O histograma por padrão de sinais confirma que 45 candidatos passam em dois relatores (15 em cada padrão), 549 passam em exatamente um e 90 não passam em nenhum. Nenhum passa nos três.

## Auditoria dos testemunhos explícitos

O certificado guarda preenchimentos testemunhais para exemplos de imagens que passam individualmente. Recalculei independentemente os seis testemunhos armazenados: em cada caso, a palavra-alvo coincide com a imagem do relator sob o mapa correspondente, e o produto reduzido das células conjugadas fornecidas coincide exatamente com essa palavra-alvo. Os testemunhos auditados usam uma ou duas células.

Essa checagem confirma os exemplos positivos guardados no certificado; não altera o resultado global de zero candidatos aprovados nos três relatores.

## Interpretação e limites

O resultado é uma exclusão **apenas dentro da família finita examinada**: 684 sobreviventes de (S_4), conjugadores de geradores e de células com comprimento reduzido até 2, e produtos de até quatro células.

A ausência de preenchimento nesse orçamento não prova que uma palavra não pertença ao fecho normal completo. Podem existir diagramas com mais células ou conjugadores maiores. O teste tampouco classifica automorfismos gerais do grupo de Borromeu, nem estabelece transporte periférico ou realização por homeomorfismo.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583d_four_cell_van_kampen_audit.py`.
- Workflow: `.github/workflows/borromean-stage583d-four-cell-van-kampen-audit.yml`.
- Entradas: arquivo da Etapa 582 (run `49638601743`), teste completo em (S_4) da Etapa 583 (run `49641941291`), auditoria de Stallings da Etapa 583-A (run `49642903414`) e apresentação de Wirtinger da Etapa 329.
- CI: run `49644483622`, job `verify`, success.
- Certificado: `certificados/borromean_stage583d_four_cell_van_kampen_audit.json`.

## Próximo passo

Aumentar o orçamento de forma controlada, começando por uma análise de comprimento e por uma busca de conjugadores de célula de raio 3. A próxima etapa deve preservar testemunhos explícitos e distinguir cuidadosamente falha em uma busca limitada de não-pertinência no fecho normal completo.
