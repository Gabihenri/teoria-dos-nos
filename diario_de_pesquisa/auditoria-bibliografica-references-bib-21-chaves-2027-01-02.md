# Auditoria bibliográfica de references.bib — 02/01/2027

## Escopo

Arquivo auditado: `latex/volume-I/references.bib` no branch `main`. Foram contadas 21 chaves distintas. Esta auditoria separa (i) presença e processamento BibTeX, (ii) conferência externa de metadados, e (iii) adequação da fonte à afirmação citada. A existência de uma entrada não demonstra que ela sustente a passagem em que é citada.

## Correção aplicada

A chave `Queffelec2025` trazia o prenome incorreto `Hugo`. A página da Cambridge University Press identifica o autor como **Hoel Queffelec**, título “Reidemeister's theorem using transversality”, publicação online em 14 October 2024 e publicação em Bulletin of the Australian Mathematical Society, volume 111, issue 2 (April 2025). O campo `author` foi corrigido para `Hoel Queffelec` no commit `5d2092170289e28ec5a9b2aa04b6d59a84d433c8`. Não foram alterados título, volume, número, páginas ou DOI nesta correção.

Fonte primária consultada: https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/abs/reidemeisters-theorem-using-transversality/456D77EE57131625AA7419E093A26CE4

## Conferências externas adicionais

- `Landvoy1998`: autor Ryan A. Landvoy; *Topology and its Applications* 83 (1998), pp. 135–147; DOI 10.1016/S0166-8641(97)00100-4. Conferido na página Elsevier e no PDF do artigo.
- `HanselmanRasmussenWatson2022`: autores Jonathan Hanselman, Jacob Rasmussen e Liam Watson; *Proceedings of the London Mathematical Society* 125(4), 879–967 (2022); DOI 10.1112/plms.12473. Conferido no editor e em repositórios universitários.
- `Washington1997`: Lawrence C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., GTM 83, Springer, 1997. Conferido na página Springer; o DOI da edição eletrônica é 10.1007/978-1-4612-1934-7. A entrada não declara DOI, o que não é erro.
- `Bass1966`: Hyman Bass, “The Dirichlet unit theorem, induced characters, and Whitehead groups of finite groups”, *Topology* 4 (1966), 391–410. Conferido no PDF/editor Elsevier.
- `Quillen1973`: o registro bibliográfico em LNM 341, pp. 85–147, foi corroborado por bibliografia acadêmica consultada. A forma exata do título/booktitle e a atribuição ao volume coletivo ainda devem ser cotejadas com a folha de rosto do volume.

## Inventário das 21 chaves

| Chave | Estado desta rodada |
|---|---|
| `Reidemeister1932` | Presente; metadados completos não cotejados individualmente |
| `Kawauchi1996` | Presente; metadados completos não cotejados individualmente |
| `Queffelec2025` | Prenome corrigido por fonte do editor |
| `Landvoy1998` | Conferido em fonte do editor |
| `Alexander1928` | Presente; metadados completos não cotejados individualmente |
| `Fox1953` | Presente; metadados completos não cotejados individualmente |
| `Jones1985` | Presente; metadados completos não cotejados individualmente |
| `Milnor1954` | Presente; metadados completos não cotejados individualmente |
| `Moser1971` | Presente; metadados completos não cotejados individualmente |
| `HanselmanRasmussenWatson2022` | Conferido no editor e repositórios universitários |
| `Birman1974` | Presente; metadados completos não cotejados individualmente |
| `Rolfsen1976` | Presente; metadados completos não cotejados individualmente |
| `Adams2004` | Presente; metadados completos não cotejados individualmente |
| `Lickorish1997` | Presente; metadados completos não cotejados individualmente |
| `Washington1997` | Conferido na Springer |
| `Cohen1993` | Presente; metadados completos não cotejados individualmente |
| `Neukirch1999` | Presente; metadados completos não cotejados individualmente |
| `Bass1966` | Conferido no artigo/editor |
| `Milnor1971` | Presente; metadados completos não cotejados individualmente |
| `Quillen1973` | Volume e páginas corroborados; conferir folha de rosto |
| `DavisKirk2001` | Presente; metadados completos não cotejados individualmente |

## Estado do processamento

No artefato anterior `18450845666`, o BibTeX processou 19 itens e as cinco chaves previamente sinalizadas (`Milnor1971`, `Quillen1973`, `Neukirch1999`, `Cohen1993`, `DavisKirk2001`) constavam no `.bbl`; o `main.log` não indicava citações ou referências cruzadas indefinidas. A recompilação atual iniciada em `53260887381` ainda estava em andamento quando este registro foi escrito e antecede a correção do prenome no commit `5d209217`. Portanto, a correção bibliográfica ainda precisa ser confirmada por novo artefato.

## Limites

Esta é uma auditoria parcial, não uma certificação de todas as 21 referências. Os itens marcados como “presentes” não receberam conferência externa individual nesta rodada. Ainda falta cotejar cada obra com fonte editorial ou catálogo confiável, verificar se a citação sustenta a afirmação específica e revisar edições, paginação, DOI/ISBN e convenções BibTeX. Nenhum metadado foi completado por inferência.
