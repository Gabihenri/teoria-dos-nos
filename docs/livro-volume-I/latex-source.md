# Fonte LaTeX do Volume I — estado inicial

A estrutura LaTeX do Volume I foi iniciada em 01/01/2027. O projeto é uma **fonte de autor neutra em relação à editora**, não uma reprodução de layout oficial Springer ou AMS.

## Estrutura no repositório

- [Documento mestre](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/main.tex)
- [Preâmbulo](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/preamble.tex)
- [Pacote de macros do projeto](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/edutnbook.sty)
- [Capítulo 4 — amostra integral](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/chapters/ch04-reidemeister-moves.tex)
- [Bibliografia BibTeX auditada](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/references.bib)
- [Registro de texto alternativo PT/EN](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/figures/alt-text.md)
- [Instruções e decisões de compilação](https://github.com/Gabihenri/teoria-dos-nos/blob/main/latex/volume-I/README.md)
- [Workflow de compilação e PDF de prova](https://github.com/Gabihenri/teoria-dos-nos/blob/main/.github/workflows/latex-volume-I-proof.yml)

## Padrão tipográfico adotado provisoriamente

A base usa a classe padrão LaTeX book, 11 pt, impressão frente e verso, abertura de capítulos em página ímpar, fonte serifada newtxtext/newtxmath, pacotes matemáticos AMS, margens de prova em proporção de livro, entrelinha 1.12, cabeçalhos correntes, ambientes matemáticos numerados por capítulo e equações numeradas por capítulo.

As expressões permanecem como matemática LaTeX editável: variáveis em itálico matemático, frações empilhadas, operadores e relações com espaçamento próprio, símbolos como \(\equiv\), \(\in\), \(\mathbb{Z}\) e \(\lceil\cdot\rceil\), além de equações alinhadas em align. Figuras e tabelas têm suporte a legendas em português e inglês. O texto alternativo é mantido em registro próprio e emitido também no log da compilação.

A classe padrão book foi escolhida como base neutra e portátil. A Springer Nature disponibiliza um template específico para monografias e suas diretrizes também admitem a classe padrão book como alternativa. A AMS mantém amsbook como classe voltada a livros matemáticos. Esses recursos são referências de padrão; nenhum deles foi declarado exigência editorial para este projeto. A escolha final depende da série e da orientação do editor.

## Amostra e limites

O capítulo 4 foi convertido integralmente a partir da tradução inglesa de trabalho. Inclui figura esquemática TikZ, tabela comparativa, lemas, proposição, provas, equações alinhadas, referências cruzadas e entradas de índice. A tradução continua em revisão matemática, bibliográfica, visual e linguística; portanto, a amostra compilável não é uma amostra liberada para submissão.

A bibliografia BibTeX inicial contém apenas três referências cujos metadados já foram auditados no projeto: Reidemeister (1932), Kawauchi (1996) e Queffelec (2025). Nenhuma referência foi inventada para preencher lacunas.

## O que falta

- Compilação de CI e inspeção do PDF de prova ainda precisam ser confirmadas pelo workflow.
- Conversão dos capítulos 1–3 e 5–34; capítulos 35–43 ainda não têm fonte.
- Revisão matemática externa e copy-editing do capítulo 4.
- Auditoria e inclusão das figuras originais RI, RII e RIII.
- PDF/UA totalmente marcado e validação de acessibilidade.
- Decisão sobre classe, formato de corte, margens, estilo bibliográfico e índice finais, dependente da editora.
- Decisões finais de escopo e edição linguística dependentes do autor.

**Registro:** [Etapa editorial 020 — estrutura LaTeX do Volume I](https://github.com/Gabihenri/teoria-dos-nos/blob/main/diario_de_pesquisa/etapa-editorial-livro-volume-I-020-estrutura-latex-volume-I-2027-01-01.md).
