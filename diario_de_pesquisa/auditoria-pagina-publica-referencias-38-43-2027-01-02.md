# Auditoria da página pública e do estado de referências — 02/01/2027

## Fonte pública
Criado `docs/index.md` como página inicial efetiva do MkDocs (antes o `nav` apontava para `index.md` inexistente). O texto apresenta:
- 43 capítulos;
- PDF de prova de 213 páginas do commit `a86e434`, com Capítulo 43 confirmado;
- inspeção visual dedicada dos capítulos 38–43;
- tabela do Capítulo 42 corrigida e visualmente reinspecionada;
- correções posteriores de proveniência dos capítulos 39 e 41 e tabela do Capítulo 43 aguardando novo PDF;
- ressalvas C15, AH.854, AH.886 e PDF/UA.

Atualizado `docs/livro-volume-I/index.md`: removidas afirmações históricas de capítulos 41–43 ainda planejados, atualizados estados 38–43, corrigido o trecho dos capítulos 33–34 e removidos os caracteres literais `\n` que quebravam linhas e tabelas Markdown.

## Compilação e causa fatal
Build `53258177208`, commit `ebc8271`, falhou. O log confirmou processamento de capítulos 38, 39, 40, 41 e 42, iniciou o 43 e encontrou `Misplaced \noalign` na linha 57: a linha de cabeçalho da tabela não terminava com `\\`. Corrigido na fonte do Capítulo 43 no commit `7fd186b`. Novo build `53258468672` (commit `7fd186b`) estava em andamento na última consulta.

O log do build anterior reportou 39 referências cruzadas e 42 ocorrências de citações não resolvidas. O log mostra 21 chaves bibliográficas distintas, incluindo Reidemeister1932, Queffelec2025, Kawauchi1996, Alexander1928, Fox1953, Milnor1954, Jones1985, Landvoy1998, HanselmanRasmussenWatson2022, Moser1971, Birman1974, Lickorish1997, Washington1997, Neukirch1999, Cohen1993, Bass1966, Milnor1971, Quillen1973 e DavisKirk2001. Essas chaves estão presentes em `references.bib`; não foi necessário inventar entradas. O log falhou antes de completar a sequência final de BibTeX/LaTeX, portanto as 42 ocorrências ainda não podem ser declaradas resolvidas. É necessário novo build bem-sucedido e leitura do log final.

As referências cruzadas pendentes incluem rótulos de figuras, lemas, tabela e capítulos, por exemplo `fig:chapter-map`, `fig:generic-crossing`, `lem:type-I/II/III`, `tab:move-comparison`, `sec:ch05-conventions` e vários `ch:...`. Não foram adicionados rótulos substitutos sem verificar que apontam ao objeto correto. As 39 referências permanecem pendentes de mapeamento e reconciliação.

## Auditoria visual
A auditoria visual do PDF de 213 páginas (commit `a86e434`) permanece válida para essa versão:
- Cap.38: legível nas páginas amostradas;
- Cap.39: caminho longo na proveniência excedia a margem; correção posterior aguarda reinspeção;
- Cap.40: legível nas páginas amostradas, mas log posterior mostra overfull severo de 116.9 pt e outro de 145.2 pt na proveniência; correção necessária;
- Cap.41: proveniência simplificada depois da inspeção; novo PDF pendente; tabela com overfull de 1.31 pt;
- Cap.42: tabela corrigida e visualmente mais legível no PDF de 213 páginas;
- Cap.43: presente no PDF, mas tabela foi simplificada depois; o build ebc8271 falhou por linha de tabela, agora corrigida. Reinspeção necessária.

Não há inspeção visual de qualquer artefato posterior às correções 39/41/43. Quando o build `7fd186b` gerar PDF, inspecionar páginas reais dos seis capítulos e atualizar esta auditoria.

## Ressalvas
Torção da colagem geométrica original C15 permanece em aberto. AH.854 não homologada como auditoria completa. AH.886 permanece homologada apenas no escopo restrito. PDF/UA não certificado. O manuscrito não está aprovado para submissão.
