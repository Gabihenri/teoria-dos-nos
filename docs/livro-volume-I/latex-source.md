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

Duas execuções posteriores falharam porque a ação foi executada a partir da raiz do repositório sem working_directory adequado, procurando main.tex no lugar errado. O workflow foi restaurado para working_directory=latex/volume-I e root_file=main.tex. A versão atual também compila o teste PT/EN de ambientes matemáticos. A nova execução precisa terminar com sucesso antes de considerar a configuração corrente validada.

## O que existe e o que falta

- Existe estrutura mestre, preâmbulo, pacote .sty, bibliografia auditada, índice configurado, legendas PT/EN e registro de alt text.
- Existe um capítulo convertido integralmente: capítulo 4, em inglês de trabalho.
- Capítulos 1–3 e 5–34 ainda precisam ser convertidos e revisados; capítulos 35–43 ainda não têm fonte.
- Figuras RI, RII e RIII ainda dependem de auditoria matemática/visual independente antes de entrar na versão de livro.
- O PDF/UA, marcação semântica, verificação de contraste/ordem de leitura e fluxo editorial de alt text permanecem pendentes.
- Título final, idioma/edições, escopo, aprovação da tradução, classe e layout finais dependem do autor e da editora.
- Nenhuma submissão foi enviada.

**Regra:** CI aprovada demonstra compilabilidade técnica do estado testado, não revisão matemática nem liberação editorial do capítulo.
