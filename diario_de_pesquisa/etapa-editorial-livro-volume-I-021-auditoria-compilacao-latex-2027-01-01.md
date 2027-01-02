# Etapa editorial 021 — auditoria da primeira compilação LaTeX

**Data:** 01/01/2027 (fuso local de São Paulo)  
**Frente:** Livro — Volume I de Teoria dos Nós  
**Escopo:** auditoria da fonte LaTeX já existente e correção do workflow; sem homologação de PDF.

## 1. Inventário confirmado na branch main

Foram encontrados e lidos:
- `latex/volume-I/main.tex`: documento mestre com front matter, sumário, capítulo de prova, bibliografia e índice.
- `preamble.tex`: classe-base carregada pelo mestre; fontes `newtxtext/newtxmath`, pacotes AMS, geometria 6.5 × 9.5 in, entrelinha 1.12, cabeçalhos, teoremas e equações por capítulo.
- `edutnbook.sty`: macros do projeto, legenda bilíngue e emissão do texto alternativo no log.
- `chapters/ch04-reidemeister-moves.tex`: conversão integral da tradução inglesa de trabalho do capítulo 4.
- `references.bib`: três entradas auditadas no projeto (Reidemeister 1932, Kawauchi 1996, Queffelec 2025).
- `figures/alt-text.md`: registro PT/EN de figura e tabela e estado das figuras ainda não inseridas.
- `.github/workflows/latex-volume-I-proof.yml`: compilação, verificação de fontes e artefato planejado.

A busca inicial não encontrou arquivos LaTeX porque o índice de busca não retornou os caminhos; a leitura direta dos caminhos documentados em `docs/livro-volume-I/latex-source.md` confirmou os arquivos existentes. Não foram recriados.

## 2. Auditoria matemática e tipográfica da amostra

O capítulo 4 contém matemática editável nativa, frações empilhadas, relações e símbolos `\equiv`, `\in`, `\mathbb{Z}`, `\lceil\cdot\rceil`, equações em `align`, labels/referências cruzadas e índice. O preâmbulo declara theorem, lemma, proposition, corollary, definition, example, remark e proof (via amsthm), com contadores subordinados ao capítulo; equações também são numeradas por capítulo. A amostra efetivamente usa lemma, proposition, proof e remark. Legendas PT/EN e alt text estão presentes para a figura esquemática e tabela comparativa.

A classe `book` e as escolhas de fonte, margens e entrelinha são decisões provisórias de autor, não requisitos atribuídos à Springer Nature ou AMS. A amostra inglesa é tradução de trabalho, não versão final.

## 3. Falha de CI e correção

A CI `53221586747` falhou no primeiro passo de compilação, antes de analisar o conteúdo do capítulo: o log registra `File 'preamble.tex' not found`. A ação iniciou na raiz do repositório e ignorou o parâmetro `working_directory` presente no YAML. Não foi gerado PDF nem artefato.

O workflow foi corrigido para retirar o parâmetro não aplicado e invocar latexmk com `-cd`, que muda para o diretório do documento raiz antes de resolver os arquivos auxiliares. Commits:
- Workflow: `443877a39486ff379c846cb7469c497378b53255`.
- Registro da causa e correção no README LaTeX: `3fd0c6f3a740cdce609ea6790a324b19fcb66a88`.

A consulta de execuções por commit corrigido não retornou nova execução. Assim, a alteração está registrada, mas **não há validação de compilação após a correção**. Não se declara PDF compilado, fontes incorporadas, BibTeX/MakeIndex gerados ou amostra homologada.

## 4. Estado AH.885 — preservação da ressalva

A CI original `53220663506` foi bem-sucedida, mas não homologou a etapa. A primeira auditoria identificou que a reamostragem uniforme pelo índice de segmento poderia cortar vértices originais. A rotina foi substituída por refinamento comum exato; a CI corretiva `53221237481` também passou e reportou 69 triângulos. A auditoria ainda deve conferir a correspondência cíclica dos vértices, as triangulações das seis lentes, a coerência das aplicações PL e a extensão tridimensional relativa aos extremos. **AH.885 permanece não homologada.** Esta etapa editorial não altera esse estado.

## 5. Pendências e próximos critérios de aceite

1. Obter uma execução nova da CI com o YAML corrigido.
2. Confirmar artefato PDF; inspecionar páginas, sumário, fontes incorporadas, referências, índice, numeração, figuras e warnings.
3. Corrigir eventuais erros e repetir CI; só então registrar prova compilada.
4. Revisar matematicamente e linguisticamente o capítulo 4; verificar a figura TikZ e a tabela.
5. Converter capítulos 1–3 e 5–34 com revisão; capítulos 35–43 ainda não possuem fonte.
6. Completar acessibilidade PDF/UA; o registro de alt text não equivale a PDF semanticamente marcado.
7. Deixar classe final, corte, margens, estilo bibliográfico e especificações de produção para decisão com a editora; decisões de escopo e versão linguística dependem do autor.

A identificação da colagem original C15 e a classe em `\mathrm{Wh}(C_{15})) continuam em aberto; nenhum resultado desta etapa altera essa ressalva.

## 6. Publicação

O estado foi sincronizado em `docs/livro-volume-I/latex-source.md`, `docs/livro-volume-I/index.md` e `indice-mestre.md`. A URL pública `https://gabihenri.github.io/teoria-dos-nos/` foi solicitada para inspeção direta, mas não pôde ser aberta nesta sessão. Portanto, a atualização pública ainda não está verificada visualmente; commits e push não são tratados como confirmação de Pages.
