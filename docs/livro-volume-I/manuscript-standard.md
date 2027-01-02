# Padrão de formatação do manuscrito — Volume I

## 1. Estratégia de fonte

O repositório não contém atualmente um projeto .tex ou arquivo .bib de livro. Foi iniciada uma tradução de trabalho em Markdown do capítulo 4 em manuscrito/en/ch04-reidemeister-moves-draft.md; ela é material editorial intermediário, não fonte final de produção. A proposta é criar um manuscrito-fonte separado do corpus científico em Markdown, sem sobrescrever os documentos de pesquisa.

Estrutura recomendada, sujeita ao template da editora:

    manuscrito/
      en/
        main.tex
        frontmatter/
        chapters/
          ch01.tex
          ...
          ch43.tex
        backmatter/
        references.bib
        figures/
          source/
          production/
        styles/
        README-build.md
      pt/
        main.tex
        frontmatter/
        chapters/
        backmatter/
        references.bib
        figures/
        README-build.md

A edição inglesa será a fonte internacional principal. A edição portuguesa será mantida separadamente, com correspondência de capítulos e glossário bilíngue. Não misturar versões linguísticas no mesmo arquivo-fonte.

## 2. Template e compatibilidade editorial

- Primeira consulta: template oficial Springer Nature para monografias.
- A Springer disponibiliza pacotes LaTeX e recomenda que o autor se concentre no conteúdo; a editora prepara o layout final.
- As diretrizes Springer permitem usar o template próprio ou, conforme o caso, a classe padrão book; o editor deve confirmar o template correto para a série.
- Não criar um layout proprietário que dificulte conversão para o sistema XML da editora.
- Para a alternativa AMS, substituir o template e as convenções bibliográficas pelos arquivos e guias oficiais fornecidos pelo AMS Book Program. Não presumir que o template Springer seja aceito pela AMS.

Fontes: [Springer Nature LaTeX author support](https://www.springernature.com/la/authors/campaigns/latex-author-support) e [Book manuscript guidelines](https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines).

## 3. Estrutura editorial

- Partes em algarismos romanos: Part I, Part II, etc.
- Capítulos numerados consecutivamente em algarismos arábicos de 1 a 43.
- Títulos e até dois níveis de cabeçalho interno, conforme a orientação Springer para livros autorais.
- Um resumo de capítulo em inglês, até 200 palavras, fortemente recomendado pela Springer para descoberta online.
- Front matter: title page, table of contents, author information, lista de abreviações/símbolos e listas de figuras/tabelas quando úteis.
- Back matter: referências, índice remissivo, glossário e apêndices, conforme decisão editorial.
- Não criar subpartes sem autorização da editora.

## 4. Matemática e numeração

- Equações editáveis em LaTeX.
- Numeração de equações por capítulo, por exemplo (3.1), (3.2), etc., como padrão editorial do projeto (não como exigência universal da editora).
- Todas as equações importantes devem ter label e ser citadas com referência cruzada.
- Teoremas, proposições, lemas, corolários, definições, exemplos e observações devem usar ambientes consistentes e numerados por capítulo.
- Provas devem terminar com símbolo uniforme; hipóteses e dependências devem ser explícitas.
- Não inserir fórmulas como imagens.
- Notação: declarar convenções para orientações, cruzamentos, meridiano/longitude, polinômios de Alexander/Jones, torção de Reidemeister e torção de Whitehead antes de usá-las.

## 5. Figuras e tabelas

- Figuras numeradas por capítulo: Figure 3.1, Figure 3.2.
- Tabelas numeradas por capítulo: Table 3.1, Table 3.2.
- Todas as figuras e tabelas devem ser citadas no texto em ordem.
- Tabelas devem ser editáveis em LaTeX.
- Legendas ficam no manuscrito textual conforme instrução da editora; arquivos de imagem contêm somente a figura.
- Diagramas preferencialmente vetoriais, com fontes incorporadas no arquivo de produção quando exigido.
- Cada figura terá alt text em inglês e português e registro de direitos/proveniência.
- Não depender apenas de cor para indicar sobre/baixo, orientação ou componente.

## 6. Referências

- Converter a bibliografia em Markdown para um arquivo mestre references.bib após auditoria de metadados.
- Cada referência citada precisa ter chave estável, autor, título, ano, fonte editorial/periódico e DOI/ISBN/URL quando existente.
- Conferir citações e referências cruzadas automaticamente.
- Não selecionar estilo final (autor-data, numérico ou estilo próprio) até o editor confirmar o padrão da série.
- Não inventar DOI ou ISBN; usar identificadores apenas depois de verificação.
- Manter uma bibliografia anotada separada para uso interno, sem incorporá-la integralmente ao texto se não for apropriado.

## 7. Índice remissivo

- Criar entradas de índice com o comando index no fonte LaTeX, com hierarquia consistente e variantes de termos.
- Indexar conceitos, teoremas, exemplos, nomes próprios e notação relevante; evitar indexar ocorrências triviais.
- A Springer recomenda consultar o editor se o índice é desejado; quando solicitado, recomenda inserir os termos na fonte e sugere em média uma ou duas entradas por página do manuscrito.
- Não criar índice manual por números de página antes da composição tipográfica, pois a paginação mudará.
- Produzir índice bilíngue de termos como ferramenta editorial; o índice final de cada edição seguirá as decisões da editora.

## 8. Controle de qualidade

Antes de enviar:
- compilar do zero em ambiente limpo;
- verificar ausência de referências/labels não resolvidos;
- conferir numeração e sequência de capítulos, figuras, tabelas e equações;
- gerar PDF com fontes incorporadas;
- verificar todos os links DOI/URL;
- verificar consistência de símbolos e convenções;
- executar revisão matemática independente;
- comparar cada afirmação de resultado com a fonte ou demonstração;
- executar revisão de inglês e de português;
- gerar relatório de permissões e licenças;
- arquivar fontes e PDF correspondentes à versão submetida.

## 9. Estado

Este documento define o padrão interno inicial. O template e o estilo bibliográfico finais dependem da série e da editora escolhidas. Nenhum arquivo .tex foi criado nesta etapa porque a decisão de escopo e a compatibilidade de direitos ainda precisam ser resolvidas.


## 10. Implementação LaTeX inicial — 01/01/2027

A estrutura de autor foi criada em latex/volume-I/. Ela usa a classe padrão book (11 pt, twoside, openright) e o pacote local edutnbook.sty, sem criar classe proprietária .cls. A decisão evita antecipar o template de uma editora ainda não escolhida. O padrão provisório usa newtxtext/newtxmath, pacotes AMS, margens de prova 6.5 × 9.5 in, entrelinha 1.12, cabeçalhos correntes, teoremas e equações por capítulo, legendas bilíngues e registro de alt text.

O capítulo 4 foi convertido integralmente para chapters/ch04-reidemeister-moves.tex a partir da tradução inglesa de trabalho. O arquivo references.bib contém somente Reidemeister (1932), Kawauchi (1996) e Queffelec (2025), com metadados auditados no repositório. A compilação PDF e a incorporação de fontes são verificadas por .github/workflows/latex-volume-I-proof.yml; o resultado da CI deve ser consultado antes de declarar o PDF validado.

A Springer Nature disponibiliza template próprio para monografias e admite a classe padrão book como alternativa nas diretrizes de livros; a AMS mantém amsbook como classe para livros matemáticos. Isso não estabelece exigência para este livro. O template e os detalhes finais dependem da série/editora. Fontes: https://www.springernature.com/la/authors/campaigns/latex-author-support ; https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines ; https://www.ctan.org/pkg/amsbook .

A amostra não é submissão pronta: tradução, provas locais, figuras, bibliografia e acessibilidade ainda requerem revisão. O PDF de prova inicial não é PDF/UA totalmente marcado. Capítulos 1–3 e 5–34 ainda não foram convertidos; capítulos 35–43 continuam planejados sem arquivos-fonte.
