

### Fechamento da auditoria visual do Capítulo 4 — 02/01/2027

A auditoria visual fechou com 8/8 objetos aprovados quanto à composição. A CI 53227944809 gerou a prova corrigida de paginação; a CI 53228262574 recompilou a fonte após corrigir a referência residual à Figura 4.2. O PDF final contém 16 páginas e todas as fontes estão incorporadas. A página 9 foi inspecionada novamente e a referência aparece corretamente. O documento continua sem tags semânticas (Tagged: no), logo PDF/UA está pendente. A verificação direta da página pública, tradução integral e revisão matemática/editorial independente também permanecem pendentes.


### Auditoria visual da prova corrigida — 02/01/2027

A CI 53227944809 gerou PDF de 16 páginas. As páginas 7–13 foram abertas e os oito objetos visuais foram inspecionados. Mapa, tabela, caixa conceitual, três lemas e proposição foram aprovados visualmente na prova; o Lema 4.1 não se divide mais entre páginas. Registro histórico: naquele primeiro PDF a Figura 4.2 ainda aguardava confirmação. A CI 53228262574 recompilou a fonte corrigida e a inspeção da página 9 confirmou a referência correta; o estado vigente é 8/8 objetos aprovados quanto à composição. Todas as fontes estão incorporadas. O PDF continua sem tags (Tagged: no), portanto PDF/UA não está implementado. A página pública ainda não foi verificada diretamente.


### Primeira inspeção visual — 02/01/2027

A CI 53227502955 concluiu compilação, smoke test, inspeção de metadados/fontes e artefato. O PDF de 16 páginas foi aberto visualmente. Mapa, cruzamento, tabela, caixa conceitual, lemas II/III e proposição tiveram boa leitura; o Lema 4.1 ficou quebrado entre páginas. A fonte recebeu reserva de espaço via needspace/etoolbox e referências cruzadas explícitas para figuras/tabela. Como essas alterações são posteriores ao artefato inspecionado, a versão corrigida aguarda nova compilação. Não homologar ainda. PDF/UA segue pendente.
# Fonte LaTeX do Volume I — estado e protocolo

A consolidação LaTeX do Volume I foi iniciada em 01/01/2027. O projeto é uma **fonte de autor neutra em relação à editora**, não uma reprodução de layout Springer ou AMS.

## Estrutura no repositório

- [Documento mestre](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/main.tex)
- [Preâmbulo](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/preamble.tex)
- [Macros do projeto](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/edutnbook.sty)
- [Capítulo 4 — amostra integral](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/chapters/ch04-reidemeister-moves.tex)
- [Teste de ambientes matemáticos PT/EN](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/tests/math-environments-smoke.tex)
- [Bibliografia BibTeX auditada](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/references.bib)
- [Registro de texto alternativo PT/EN](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/figures/alt-text.md)
- [Instruções, fontes e decisões tipográficas](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/README.md)
- [Workflow de compilação e PDF de prova](https://github.com/Gabihenri/teoria-dos-nos/blob/main/.github/workflows/latex-volume-I-proof.yml)

## Padrão tipográfico provisório

A base usa a classe padrão LaTeX book, 11 pt, frente e verso, abertura de capítulos em página ímpar, fonte serifada newtxtext/newtxmath, pacotes matemáticos AMS, margens de prova em proporção de livro, entrelinha 1.12, cabeçalhos correntes, ambientes matemáticos numerados por capítulo e equações numeradas por capítulo.

Ambientes disponíveis em inglês: theorem, lemma, definition, proposition, corollary, example, observation, remark e proof. Ambientes equivalentes em português: teorema, lema, definição, proposição, corolário, exemplo, observação e demonstração. A CI compila um arquivo de teste separado para verificar todos os ambientes.

As expressões permanecem como matemática LaTeX editável: variáveis em itálico matemático, frações empilhadas, operadores e relações com espaçamento próprio, símbolos como \(\equiv\), \(\in\), \(\mathbb{Z}\) e \(\lceil\cdot\rceil\), além de equações alinhadas em align. Figuras e tabelas aceitam legendas bilíngues PT/EN. O texto alternativo fica no registro figures/alt-text.md e é emitido no log de compilação; ainda não há PDF/UA completamente marcado.

## Fontes consultadas e alcance

- Springer Nature, [Book manuscript guidelines](https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines): oferece templates e macros para livros; as diretrizes de manuscrito admitem a classe padrão book para monografias como alternativa às ferramentas de preparação. Isso não significa que a classe escolhida seja exigência para este projeto.
- Springer Nature, [LaTeX author support](https://www.springernature.com/la/authors/campaigns/latex-author-support): apresenta templates para monografias e volumes organizados.
- CTAN/AMS, [amsbook](https://ctan.org/pkg/amsbook) e [documentação oficial das classes AMS](https://tug.ctan.org/macros/latex/required/amscls/doc/amsclass.pdf): referência para convenções de livros matemáticos, sem obrigatoriedade atribuída.
- CTAN, [newtx](https://ctan.org/pkg/newtx): documenta as fontes textuais e matemáticas coordenadas.

A classe book é uma base neutra e portátil. Não foi criado .cls próprio para evitar congelar decisões de produção antes de escolher série/editor. Margens, formato de corte, entrelinha, cabeçalhos, estilo bibliográfico e índice permanecem provisórios.

## Amostra e bibliografia

O capítulo 4 foi convertido integralmente a partir da tradução inglesa de trabalho. Inclui figura esquemática TikZ, tabela comparativa, lemas, proposição, provas, equações alinhadas, referências cruzadas e entradas de índice. A tradução continua em revisão matemática, bibliográfica, visual e linguística; portanto, a amostra compilável não é uma amostra liberada para submissão.

O arquivo BibTeX inicial contém apenas três referências cujos metadados já foram auditados no projeto: Reidemeister (1932), Kawauchi (1996) e Queffelec (2025). Nenhuma referência foi inventada para preencher lacunas.

## Compilação e estado verificado

A execução CI 53224265661, no commit 4ecf2efb7e6c6c2cc87daf3fc9a60a701c5b0972, compilou o PDF de prova com 16 páginas. O log confirmou fontes incorporadas, arquivos .bbl e .ind gerados e upload do artefato 18434599214. O PDF não está marcado como Tagged PDF; logo, não é ainda PDF/UA.

A primeira falha de diretório ocorreu porque a ação recebeu o documento mestre como caminho relativo à raiz, mas sem `working_directory` nem `work_in_root_file_dir`; `\\input{preamble}` foi então procurado na raiz. A ação v3 suporta ambos os mecanismos. A configuração corrente usa `root_file: latex/volume-I/main.tex` e `work_in_root_file_dir: true`. A CI 53226147676 validou esta estratégia e o PDF de prova; execuções posteriores testam os ajustes de estilo do preâmbulo e o caminho do smoke test.

## O que existe e o que falta

- Existe estrutura mestre, preâmbulo, pacote .sty, bibliografia auditada, índice configurado, legendas PT/EN e registro de alt text.
- Existe um capítulo convertido integralmente: capítulo 4, em inglês de trabalho.
- Capítulos 1–3 e 5–34 ainda precisam ser convertidos e revisados; capítulos 35–43 ainda não têm fonte.
- Figuras RI, RII e RIII ainda dependem de auditoria matemática/visual independente antes de entrar na versão de livro.
- O PDF/UA, marcação semântica, verificação de contraste/ordem de leitura e fluxo editorial de alt text permanecem pendentes.
- Título final, idioma/edições, escopo, aprovação da tradução, classe e layout finais dependem do autor e da editora.
- Nenhuma submissão foi enviada.

**Regra:** CI aprovada demonstra compilabilidade técnica do estado testado, não revisão matemática nem liberação editorial do capítulo.


## Atualização editorial e inspeção do PDF — 02/01/2027

A CI **53226147676** (commit `1a7326554c09a846368e98b7b54ac0e63dd6b947`) terminou com sucesso. O artefato `volume-I-latex-proof` (ID `18436600873`) foi baixado e inspecionado. O PDF tem 16 páginas, formato 6.5 × 9.5 in (468 × 684 pt), sumário, cabeçalhos, capítulo 4, equações numeradas, tabela bilíngue, bibliografia e índice remissivo. Todas as fontes aparecem incorporadas (`emb=yes`); as verificações de `.bbl` e `.ind` passaram. A inspeção visual não encontrou cortes ou sobreposições evidentes nas páginas examinadas.

O PDF informa `Tagged: no`: ainda não há marcação semântica PDF/UA. O alt text é registrado no manifesto e no log de build, não incorporado como estrutura acessível do PDF. A tradução do capítulo 4 segue em revisão e a amostra não está liberada para submissão.

A validação posterior encontrou dois defeitos de infraestrutura, já corrigidos no código: (i) o parser de `pdffonts` foi alterado para usar `$(NF-4)`, porque nomes de tipo de fonte ocupam largura variável; (ii) ambientes portugueses foram mantidos apenas no preâmbulo, com estilos plain/definition/remark adequados, removendo redeclaração duplicada do pacote `.sty`. O smoke test agora usa `root_file: latex/volume-I/tests/math-environments-smoke.tex` com `work_in_root_file_dir: true`.

A CI 53226193311 falhou na compilação por duplicação de ambiente, corrigida; a CI 53226212173 falhou pelo mesmo defeito, corrigido. As execuções 53226441201 e 53226457543 testam o estado atualizado; o resultado final e o artefato precisam ser confirmados antes de congelar a infraestrutura editorial. A prova da CI 53226147676 é um primeiro PDF validado, não a prova final do estado atual.

Registro completo: [Etapa editorial 022](../../diario_de_pesquisa/etapa-editorial-livro-volume-I-022-primeiro-pdf-prova-e-auditoria-workflows-2027-01-02.md).


### Resultado posterior — 02/01/2027

A CI 53226441201 (run 32, commit cb190a3ec55a996215ca5f74627942806299a5de) passou com o preâmbulo corrigido e o smoke test PT/EN; o artefato 18436442438 foi inspecionado. O PDF principal tem 16 páginas, 6.5 × 9.5 in, fontes incorporadas e sumário, bibliografia e índice gerados. O PDF permanece sem tags semânticas (Tagged: no).

A CI 53226457543 compilou o documento mestre, mas falhou no smoke test porque work_in_root_file_dir moveu a execução para tests/, deixando preamble.tex fora do caminho. O smoke test foi revertido para working_directory=latex/volume-I, configuração que passou na CI 53226441201. O PDF do smoke test é produzido no diretório de trabalho, por isso o workflow agora valida e envia latex/volume-I/math-environments-smoke.pdf e o log correspondente. A CI 53226753380 foi enfileirada para testar esse ajuste. Detalhes: [Etapa editorial 022](../../diario_de_pesquisa/etapa-editorial-livro-volume-I-022-primeiro-pdf-prova-e-auditoria-workflows-2027-01-02.md).


### Confirmação final do pipeline — CI 53226753380 (02/01/2027)

A execução 36 terminou com sucesso após a correção do caminho do smoke test. O artefato 18436806711 contém main.pdf (16 páginas) e math-environments-smoke.pdf (2 páginas), além dos logs e do manifesto de alt text. O gate passou para PDF principal não vazio, fontes incorporadas, .bbl, .ind e smoke test não vazio. A inspeção visual da prova principal confirma a tabela, as equações alinhadas, o sumário, a bibliografia e o índice. O smoke test foi extraído em separado e inspecionado: ambientes teoremáticos ingleses e portugueses, estilos plain/definition/remark e frações empilhadas/align renderizam corretamente. Os dois PDFs continuam com Tagged: no; PDF/UA e marcação semântica ainda pendentes.

O artefato é prova técnica do capítulo 4, não uma edição completa nem revisão científica. Capítulos 1–3 e 5–34 aguardam conversão; 35–43 ainda não existem. O capítulo 4 segue tradução inglesa de trabalho. A submissão não ocorreu. Ver também [Etapa editorial 022](../../diario_de_pesquisa/etapa-editorial-livro-volume-I-022-primeiro-pdf-prova-e-auditoria-workflows-2027-01-02.md).


### Revalidação do pipeline — CI 53226831835 (02/01/2027)

A execução 53226831835 terminou com sucesso no commit 043d0f9c51b207220ffeedbdd2b5f2f9d3b262ea. O artefato [volume-I-latex-proof](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53226831835/artifacts/18436452878) contém o PDF principal de 16 páginas, o smoke test PT/EN de 2 páginas, logs e manifesto de alt text. A CI confirmou fontes incorporadas, bibliografia .bbl, índice .ind e ambos os PDFs não vazios. O smoke test compilou os ambientes theorem, lemma, definition, proposition, corollary, example, observation, remark, proof e os equivalentes em português.

O PDF principal tem 468 × 684 pt (6.5 × 9.5 in). Ambos os PDFs ainda são não marcados (Tagged: no); alt text permanece em manifesto/log e não como estrutura semântica PDF/UA. A validação técnica não equivale a revisão matemática, linguística ou liberação editorial. Capítulo 4 segue tradução inglesa de trabalho; o Volume I integral não está completo e não foi submetido.


### Visual redesign and audit gate — 02/01/2027

A refined scientific-book visual system was introduced in the Volume I preamble and applied first to Chapter 4: smooth TikZ Bézier curves, explicit white crossing halo, restrained navy/teal palette, orientation arrow, readable labels, a chapter map, subtle concept/theorem/proposition callouts, and improved table spacing/shading. The source remains vector TikZ; no raster figure is used as the master.

A dedicated visual audit records every currently included Chapter 4 visual (two TikZ figures, one table, one concept box, three lemma boxes and one proposition box), source code, export, bilingual captions/alt text, criteria and item-level classification. Current status is CORRIGIR until the new PDF is opened and every object inspected. See diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md and latex/volume-I/figures/alt-text.md. PDF/UA remains pending.


### Política editorial sobre assistência de IA

As diretrizes atuais da Springer Nature informam que modelos de IA não podem ser autores e que o uso de LLM na geração de conteúdo deve ser documentado nos agradecimentos de monografias; também recomendam discutir o uso com o contato editorial. Como houve assistência de IA na preparação de materiais, a declaração e sua redação devem ser decididas pelo autor e confirmadas com a editora antes de submissão. Essa política deve ser reconsultada no momento da proposta: [Springer Nature — Book manuscript guidelines](https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines).


### Estado final da auditoria visual — 02/01/2027

**Atualização vigente:** 8/8 objetos visuais do Capítulo 4 aprovados quanto à composição após inspeção das provas CI 53227944809 e CI 53228262574. A Figura 4.2 foi recompilada após correção da referência textual e inspecionada na página 9. O Lema 4.1 permanece inteiro na página. A prova final tem 16 páginas e fontes incorporadas. Os parágrafos anteriores que descrevem a Figura 4.2 como pendente são registros históricos da fase anterior à CI 53228262574; não representam o estado atual. Permanecem pendentes a revisão matemática independente, a tradução integral e a revisão linguística, PDF/UA e acessibilidade semântica (Tagged: no). AH.854 não homologada; identificação original C15 e classe em Wh(C15) continuam em aberto.


## Estado atualizado após auditoria do HEAD — 02/01/2027

O documento mestre `main.tex` inclui atualmente os capítulos 1–4. Os capítulos 1–3 são conversões inglesas de primeira passagem; o capítulo 4 é a amostra de trabalho. O capítulo 5 possui fragmento de tabela e provas de compilação isoladas/em contexto, mas ainda não está incluído no documento mestre. A CI `53237861428` produziu PDF principal de 28 páginas; fontes incorporadas, sumário, bibliografia e índice presentes. A inspeção geral do PDF não encontrou cortes ou sobreposições evidentes. O arquivo informa `Tagged: no`, mantendo PDF/UA e marcação semântica pendentes.

A prova contextual do Capítulo 5 (4 páginas) foi inspecionada separadamente. A tabela permanece **CORRIGIR** por compressão da coluna de invariantes polinomiais e quebras excessivas, conforme auditoria visual dedicada em `diario_de_pesquisa/auditoria-visual-volume-I-capitulo-05-tabela-2027-01-02.md`. Não integrar ao documento mestre antes de corrigir e reinspecionar. Os diagramas RI original e espelhado têm auditoria visual independente; essa aprovação não se estende à tabela nem ao capítulo completo.

Capítulos 6–34 ainda precisam de conversão/revisão LaTeX; capítulos 35–43 não existem. A amostra não está liberada para submissão; revisão matemática independente, tradução/revisão linguística e PDF/UA permanecem pendentes.


## Integração de trabalho do Capítulo 5 — 02/01/2027

Foi criado `chapters/ch05-unknot-hopf-link.tex` como conversão inglesa de trabalho do documento técnico `docs/pesquisa/05-no-trivial-e-enlace-de-hopf.md`, e o `main.tex` agora o inclui após o Capítulo 4. A tabela aprovada visualmente foi integrada por `\\input{chapters/ch05-table-unknot-hopf-unlink}`. A revisão das convenções no texto-fonte foi refletida: Jones usa `\\delta=-A^2-A^{-2}`, `q=A^{-4}` e `V=(-A^3)^{-w}\\langle D\\rangle`; o Hopf positivo tem `\\langle H\\rangle=-A^4-A^{-4}` e `V_H=-q^{1/2}-q^{5/2}`; o unlink de duas componentes tem `V_{U_2}=-(q^{1/2}+q^{-1/2})`. Alexander é multivariável: `\\Delta_H(x,y)\\doteq1`, enquanto `\\Delta_{U_2}=0` na convenção declarada para enlaces separáveis. A tabela estrutural e a polinomial são objetos visuais separados.

**Estado:** integrado ao mestre como capítulo de trabalho, ainda não liberado. A CI precisa compilar o mestre atualizado; depois será feita auditoria visual dedicada de todas as páginas/objetos do Capítulo 5 no PDF integrado. A aprovação tipográfica anterior da tabela contextual não se transfere automaticamente ao capítulo completo. Revisão matemática independente, revisão bibliográfica, PDF/UA e submissão permanecem pendentes.
