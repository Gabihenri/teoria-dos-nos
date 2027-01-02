# Volume I — fonte LaTeX de autor

## Estado

Projeto editorial neutro em relação à editora; não é reprodução de template oficial Springer ou AMS. A fonte usa a classe padrão book, complementada por macros locais em edutnbook.sty. Não foi criada uma classe .cls própria: a classe padrão é mais portátil e mantém separadas as escolhas de conteúdo das decisões futuras de produção.

- Documento mestre: main.tex.
- Preâmbulo: preamble.tex.
- Macros do projeto: edutnbook.sty.
- Capítulo-amostra convertido integralmente: chapters/ch04-reidemeister-moves.tex.
- Teste de compilação dos ambientes matemáticos PT/EN: tests/math-environments-smoke.tex.
- Bibliografia BibTeX auditada: references.bib.
- Registro bilíngue de texto alternativo: figures/alt-text.md.
- PDF de prova: artefato de CI; não é edição final nem fonte binária versionada.

## Escolhas tipográficas provisórias

- Classe padrão book, 11 pt, frente e verso, capítulos em página ímpar.
- Fonte serifada coordenada newtxtext,newtxmath, com métricas e símbolos matemáticos próprios.
- Pacotes matemáticos amsmath, mathtools, bm, mathrsfs e amsthm.
- Ambientes em inglês: theorem, lemma, definition, proposition, corollary, example, observation, remark e proof.
- Ambientes em português: teorema, lema, definição, proposição, corolário, exemplo, observação e demonstração.
- Ambientes e equações numerados por capítulo.
- Página de prova 6.5 × 9.5 in, margens internas/externas e entrelinha 1.12. São parâmetros de trabalho, não padrões impostos por editora.
- Cabeçalhos correntes com capítulo/seção e número da página.
- Sumário automático, referências cruzadas, legendas PT/EN e índice via MakeIndex.
- Texto alternativo registrado em figures/alt-text.md; o macro \alttext também o emite no log. Isso não equivale a PDF/UA marcado.

A amostra usa matemática LaTeX nativa: variáveis em itálico matemático, frações empilhadas, espaçamento de operadores e relações, símbolos \equiv, \in, \mathbb{Z}, \lceil\cdot\rceil e alinhamento em align. O teste separado compila todos os ambientes em inglês e português.

## Fontes e fundamento das escolhas

1. **Springer Nature — Book manuscript guidelines:** https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines . As diretrizes oficiais oferecem templates/macros para livros e também registram alternativas de preparação. A versão de abril de 2025 explicita que o uso da ferramenta de preparação não é obrigatório e admite a classe padrão book para monografias. As instruções específicas da série/editora devem ser verificadas quando houver proposta concreta.
2. **Springer Nature — LaTeX author support:** https://www.springernature.com/la/authors/campaigns/latex-author-support . Página oficial sobre templates para monografias e volumes organizados.
3. **AMS/CTAN — amsbook:** https://ctan.org/pkg/amsbook . Descreve amsbook como classe voltada ao estilo das publicações da American Mathematical Society.
4. **AMS — documentação das classes amsart, amsproc e amsbook:** https://tug.ctan.org/macros/latex/required/amscls/doc/amsclass.pdf . Referência de convenções matemáticas e ambientes.
5. **CTAN — newtx:** https://ctan.org/pkg/newtx . Documenta a separação entre newtxtext e newtxmath, fontes serifadas e matemáticas coordenadas.

As referências Springer e AMS são padrões consultados, não afirmações de que uma classe específica seja exigida para este livro. A escolha final depende da série e do editor. Os valores de margens, corpo, entrelinha e cabeçalhos acima são parâmetros provisórios do manuscrito de autor.

## Compilação

No diretório latex/volume-I:

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error tests/math-environments-smoke.tex
~~~

A CI usa TeX Live, pdfLaTeX, BibTeX e MakeIndex. Valida os PDFs, a geração de .bbl e .ind, e a incorporação das fontes. O PDF de prova e os logs são publicados como artefato temporário da execução.

## Bibliografia

O arquivo `references.bib` contém 21 chaves. A auditoria em lote de 02/01/2027 conferiu metadados em páginas de editoras, arquivos de periódicos e catálogos institucionais; corrigiu somente campos confirmados e registrou individualmente as pendências. O build 232 processou 19 entradas, com zero warnings BibTeX e sem citações/referências indefinidas. `Rolfsen1976` e `Adams2004` não foram emitidas no `.bbl`; a decisão de citá-las ou removê-las permanece pendente. Consulte `diario_de_pesquisa/auditoria-bibliografica-21-chaves-lote-2027-01-02.md` e `diario_de_pesquisa/auditoria-tecnica-visual-build232-volume-I-2027-01-02.md`.

Não foram adicionados placeholders, referências presumidas ou metadados não verificados.


## Índice remissivo

O preâmbulo carrega `makeidx`, chama `\\makeindex` e o mestre chama `\\printindex`. A auditoria inicial encontrou 12 macros de índice nos capítulos 1–4. Foram inseridas 36 macros nos capítulos 5–10, 36 nos capítulos 11–16, 37 nos capítulos 17–22, 35 nos capítulos 23–28, 38 nos capítulos 29–34, 35 nos capítulos 35–40 e 21 nos capítulos 41–43. O total é 250 macros nos capítulos 1–43. A varredura estática final não detectou macros de índice dentro dos delimitadores e ambientes matemáticos comuns verificados. A ocorrência de genus no capítulo 11 foi corrigida, assim como duas sequências literais de barra invertida duplicada no capítulo 35 após o build 283. O build 283 não inclui a curadoria dos capítulos 41–43 nem essa última correção do capítulo 35; nova compilação é necessária. Ver tabela capítulo→entradas→local no inventário diario_de_pesquisa/inventario-indice-remissivo-volume-I-2027-01-02.md.


## Build 232 — prova integral e auditoria visual (2027-01-02)

Run `53261870248`, commit `e60a86ca608c66f13c9917200d77a466f20c3c31`, terminou com sucesso. PDF de 213 páginas, fontes incorporadas, 19 entradas BibTeX e zero warnings; nenhuma referência/citação indefinida. A segunda correção dos caminhos dos capítulos 30–34 eliminou os overfulls severos. Restam apenas 0,10214 pt (cap. 30), 3,70724 pt (cap. 33) e 1,30823 pt (cap. 41). Os capítulos 38–43 foram reinspecionados; as tabelas dos capítulos 40 e 43 cabem na mancha e não apresentam cortes ou sobreposições observados. Relatório: `diario_de_pesquisa/auditoria-tecnica-visual-build232-volume-I-2027-01-02.md`.

O PDF continua `Tagged: no`; PDF/UA não foi atingido. A inspeção visual vale somente para o artefato/commit do build 232. A página Pages foi construída e o artefato HTML do commit `3a2cda73` foi inspecionado, mas a URL pública não pôde ser aberta diretamente nesta sessão. Não confundir sucesso do workflow/artefato com verificação direta do conteúdo servido.

## Limites e decisões pendentes

- A amostra do capítulo 4 deriva de tradução inglesa de trabalho. A compilação não aprova a matemática, a tradução, a bibliografia nem as figuras para submissão.
- Os capítulos 1–43 estão integrados ao documento mestre como fontes de trabalho, com diferentes níveis de conversão e revisão. O build 232 produziu prova integral de 213 páginas; a inspeção visual dedicada dos capítulos 38–43 foi concluída nessa prova. Auditoria matemática, bibliográfica, linguística e editorial integral ainda não estão concluídas.
- A CI compila e renderiza as fontes SVG de Reidemeister I e compila a prova visual; isso não substitui a auditoria matemática/visual independente de cada figura. O estado de RII/RIII e a incorporação de cada artefato devem ser verificados no capítulo correspondente.
- O registro de alt text existe, mas o PDF atual não é PDF/UA completamente marcado.
- Título definitivo, idioma final, eventual edição portuguesa, classe final, formato de corte, margens, entrelinha, bibliografia e requisitos de acessibilidade dependem de decisões do autor e/ou da editora.
- Nenhuma submissão editorial foi feita.

## Histórico de CI

- A primeira compilação funcional foi confirmada em 02/01/2027 pela execução 53224265661, commit 4ecf2efb7e6c6c2cc87daf3fc9a60a701c5b0972: PDF de 16 páginas, fontes incorporadas, .bbl e .ind gerados e artefato enviado.
- Duas execuções posteriores falharam porque a ação LaTeX foi configurada sem o diretório de trabalho correto e procurou main.tex na raiz do repositório. A configuração foi restaurada para working_directory: latex/volume-I e root_file: main.tex, padrão que já havia compilado com sucesso.
- A CI atual também compila um teste separado para todos os ambientes matemáticos em inglês e português. A confirmação deve ser feita na execução mais recente antes de declarar o build atual aprovado.


## PDF inspection result and parser correction — 2027-01-01

The LaTeX compilation generated a 16-page PDF (186,349 bytes, 468 × 684 pt). pdfinfo reported `Tagged: no`, so PDF/UA tagging remains an explicit accessibility task. All listed fonts were embedded (`emb=yes` in pdffonts), but the first validator parsed the wrong fixed field because font type names such as `Type 1` occupy more than one whitespace-delimited field. The workflow now reads the embedding column relative to the end of each pdffonts row (`$(NF-4)`). The prior validation failure was therefore a parser defect, not evidence of missing font embedding. Bibliography/index file assertions were not reached in that failed run; they remain to be confirmed by the next CI.


## Current proof checkpoint — 2027-01-02

CI 53226147676 produced the first inspected proof PDF (16 pages; 6.5 × 9.5 in). The bibliography and MakeIndex outputs were present, and every font reported emb=yes. The table, bilingual caption, equations, references, index, running heads, and chapter numbering were visually checked. The PDF is still untagged (Tagged: no); the alt-text manifest/log is not a substitute for PDF/UA structure.

The English and Portuguese theorem environments are declared in preamble.tex, not in this helper package. The Portuguese edition uses its own chapter-level theorem sequence and preserves the plain/definition/remark semantic styles. edutnbook.sty is limited to editorial macros (bicaption, alttext, and notation shortcuts) to avoid duplicate environment declarations.

The smoke test source is tests/math-environments-smoke.tex. The workflow invokes it using root_file: latex/volume-I/tests/math-environments-smoke.tex and work_in_root_file_dir: true, so its output path is deterministic. Later runs verify the corrected configuration and must be inspected before freezing the build.


The successful run 53226441201 confirms that the smoke-test source compiles when invoked with working_directory=latex/volume-I and root_file=tests/math-environments-smoke.tex. The action writes the output PDF in the working directory as math-environments-smoke.pdf (not inside tests/). The workflow artifact path and nonempty-file gate now use latex/volume-I/math-environments-smoke.pdf. CI 53226753380 is the run queued to verify this final artifact-path correction.


Final CI 53226753380 passed. Artifact 18436806711 includes the 16-page main proof PDF and the 2-page English/Portuguese mathematical-environment smoke-test PDF, plus logs and the alt-text registry. The workflow now checks the smoke-test PDF at the working-directory output path, checks embedded fonts using the pdffonts embedding column, and requires generated bibliography and index files. PDF tagging/UA remains unfinished.


## Reproducible final pipeline checkpoint — CI 53226831835

The newer run 53226831835 (commit 043d0f9c51b207220ffeedbdd2b5f2f9d3b262ea) completed successfully after the smoke-test output path was aligned with the action working directory. Artifact 18436452878 contains the main proof PDF (16 pages), the English/Portuguese environment smoke-test PDF (2 pages), build logs, and the alt-text registry. The main PDF has page size 468 × 684 pt, all fonts embedded, and generated .bbl and .ind files. The smoke-test PDF compiled all declared English and Portuguese theorem environments, including proof/demonstration, and aligned mathematical expressions.

This validates the technical build for the source revision tested. It does not approve the chapter's mathematical content, translation, bibliography, or figures. Both PDFs remain untagged (Tagged: no); PDF/UA and semantic alt-text tagging are still open.


## Visual standard and mandatory gate — 2027-01-02

Chapter 4 is the first visual-style pilot. The TikZ crossing now uses smooth Bézier paths, a clear white underpass halo, restrained navy/teal colors, orientation arrow and labels. A four-stage chapter map was added. The concept definition and the three lemmas plus the main proposition receive subtle framed callouts. The comparison table uses increased row spacing and restrained alternating shading.

The full item inventory and audit criteria are in diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md; bilingual alt-text records are in figures/alt-text.md. The workflow uploads both records with the proof. Historical checkpoint: the initial CORRIGIR state applied before dedicated PDF inspection and is superseded by the item-level records in `docs/livro-volume-I/visual-inventory.md` and the chapter-specific audit reports. The inventory records 43/43 chapters with visual audit blocks, including the Chapter 4 figures and the Chapter 5 tables. Compilation alone is never treated as visual approval. The public page must be checked after deployment; a green Pages workflow alone is not proof of served content. PDF/UA and semantic tagging remain pending.


## Uso de ferramentas de IA — decisão editorial pendente

As diretrizes atuais da Springer Nature informam que modelos de IA não podem figurar como autores e que o uso de LLM para geração de conteúdo deve ser documentado nos agradecimentos de monografias; recomendam discutir o uso com o contato editorial. Como houve assistência de IA na organização e redação de materiais, o autor deve decidir a declaração apropriada e confirmar a redação/escopo com a editora antes de submissão. A política é específica da Springer Nature e deve ser reconsultada no momento da proposta: https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines


## Chapter 1 conversion checkpoint — 2027-01-02

`chapters/ch01-program-and-method.tex` is a first-pass English LaTeX conversion of `docs/pesquisa/01-programa-e-metodo.md`. The conversion preserves the source's mathematical distinctions: ambient isotopy, proper arcs/tangles, smooth versus PL categories, claim-status hierarchy, and the separation between chronological AH records and book-level synthesis.

The chapter is intentionally marked as a working translation. It has not received independent mathematical or language review, and its bibliography has not been expanded. The master now includes 43 chapter sources. Their inclusion is not equivalent to final translation, mathematical review, or editorial approval. The Chapter 5 visual gate and the global figure/table/box audit remain in force.
