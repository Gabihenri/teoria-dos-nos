# Etapa editorial Livro Volume I — pacote inicial

**Data:** 2027-01-01  
**Frente prioritária:** preparação editorial do Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** dossiê homologado estruturalmente por CI 53157504247 (job 164610335983, Verify editorial dossier). Publicação GitHub Pages concluída com sucesso em run 53157503881; build e verificações internas das páginas editoriais passaram.

## Decisão editorial registrada

- Primeira tentativa: Springer Nature.
- Segunda tentativa: American Mathematical Society (AMS), após encerramento da primeira consideração editorial.
- Inglês como edição internacional principal; português como edição complementar.
- Digital e impresso.
- Solicitar avaliação científica externa.
- ISBN e DOI conforme formatos, idioma e registro editorial aplicáveis.
- Acesso aberto quando compatível com os direitos editoriais e financiamento.

## Auditoria do corpus

Foram localizados 32 documentos numerados em docs/pesquisa, de 01 a 32. Não foram localizados capítulos 33–43 como arquivos. A matriz editorial propõe conteúdo para esses capítulos, identificando-os expressamente como planejados, não escritos.

O capítulo 30 tem aproximadamente 291 kB e está marcado como síntese em desenvolvimento. Não pode ser tratado como capítulo pronto. O capítulo 2 é um estudo geométrico AH de escopo estreito e sua inclusão no corpo do livro depende de decisão do autor.

Não foram localizados arquivos .tex ou .bib. Há quatro SVG ligados aos fundamentos (Reidemeister I–III, unknot/RI, Hopf link e comparação de grupos Hopf/unlink), além de uma figura SVG técnica de base meridiana. Não foram localizados TIFF/EPS/PNG/PDF de produção. Os diagramas requerem auditoria matemática, revisão de legendas e texto alternativo.

## Dossiê criado

- docs/livro-volume-I/index.md
- docs/livro-volume-I/proposal-en.md
- docs/livro-volume-I/chapter-map-pt.md
- docs/livro-volume-I/submission-checklist.md
- docs/livro-volume-I/visual-inventory.md
- docs/livro-volume-I/manuscript-standard.md
- docs/livro-volume-I/author-decisions.md

A proposta inglesa usa título provisório e comparáveis bibliográficos iniciais. Não declara originalidade. O checklist marca itens existentes, faltantes e dependentes do autor/editora. O padrão LaTeX é interno e provisório até confirmação do template editorial.

## Direitos e disponibilidade pública

O repositório declara CC BY 4.0 para textos, diagramas e tabelas, salvo indicação contrária. O conteúdo está publicamente disponível. Essa condição precisa ser revelada à editora e analisada antes de qualquer promessa de exclusividade ou cessão de direitos. Nenhum material foi relicenciado nesta etapa.

## Ressalva científica C15

A identificação da colagem geométrica original C15 com os modelos algébricos auxiliares e a questão da torção de Whitehead associada a C15 permanecem em aberto. O livro não apresentará a torção C15 como resolvida. A frente AH permanece independente, com próxima etapa AH.830.

## Fontes editoriais oficiais consultadas

Springer Nature: Book Proposal Form, Getting Started, Manuscript Guidelines, Submitting the Manuscript e OA book publishing.
AMS: AMS Book Program e AMS | MAA Press proposal information.
International ISBN Agency: ISBN assignment e How to get an ISBN.
Crossref: Content Registration.

## Limites desta etapa

A CI verifica presença, consistência e navegação do dossiê. Não substitui avaliação matemática, revisão bibliográfica, revisão linguística, autorização de direitos, avaliação externa, contrato editorial ou aprovação de editora. A publicação no site só será considerada atualizada depois da CI de Pages e de uma verificação pública efetiva.


## Verificação da publicação

A execução Pages 53157503881 foi concluída com sucesso no commit 53ad423d9345fab6ec5645005873169a2a7dc5a4. O build MkDocs foi concluído, a etapa de verificação das páginas essenciais passou e a ação de deploy foi concluída. A execução verificou os sete caminhos do dossiê em site/livro-volume-I e o texto de ressalva Wh(C15).

A abertura direta da URL pública por esta interface de navegação retornou erro interno. Portanto, a publicação foi confirmada pelo workflow de Pages e pelos testes do artefato gerado, mas a inspeção visual externa da página ainda não foi confirmada independentemente.

## Commits relevantes

- Dossiê: proposal-en.md, chapter-map-pt.md, submission-checklist.md, visual-inventory.md, manuscript-standard.md, author-decisions.md.
- Navegação: mkdocs.yml, README.md e indice-mestre.md.
- Verificador e workflow: verificadores/book_volume_i_editorial_dossier.py e .github/workflows/book-volume-i-editorial-dossier.yml.
- Catálogo visual: catalogo-visual/README.md.

