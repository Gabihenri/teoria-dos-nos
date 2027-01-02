# Etapa editorial 020 — estrutura LaTeX do Volume I e auditoria da AH.885

**Data:** 01/01/2027 (fuso local de São Paulo)  
**Frente:** Livro — Volume I de Teoria dos Nós  
**Prioridade:** consolidação LaTeX/BibTeX; a pesquisa AH permanece ativa em paralelo.

## 1. Verificação da AH.885

A CI original `53220663506`, no commit `73a24a8ecd55a85576d3b3d03b841534705a8c3a`, terminou com sucesso. O log relata seis pares de arcos, 77 triângulos e construção por aplicações afins por partes. Isso não foi tomado como homologação matemática.

Na auditoria do código foi identificada uma fragilidade na rotina de reamostragem: amostrar ambas as poligonais com `n=max(m_1,m_2)` divisões uniformes no índice de segmento pode produzir um segmento que atravessa um vértice original e corta um canto. Isso não preserva necessariamente a poligonal. A rotina foi substituída por refinamento comum exato, usando a união dos parâmetros racionais dos vértices de ambas as cadeias. A nova CI é `53221237481`, disparada no commit `b2755197efc5f726f9a5a6865c44f3667a62c3c1`; estado/conclusão devem ser registrados após o término. AH.885 continua NÃO HOMOLOGADA até auditoria dos seis refinamentos, da triangulação de cada lente, da correspondência cíclica dos vértices e da extensão tridimensional relativa aos extremos.

## 2. Diagnóstico LaTeX

A árvore GitHub da branch main foi consultada recursivamente: antes desta etapa não havia arquivos `.tex`, `.bib`, `.sty` ou `.cls`. O livro estava organizado em Markdown e página MkDocs.

## 3. Decisões tipográficas iniciais

Foi criado um projeto de autor, neutro em relação a editoras, com a classe padrão `book` e um pequeno pacote próprio `edutnbook.sty`. Não foi criada classe `.cls` proprietária: a classe padrão é uma base mais portátil e evita fingir compatibilidade com uma série editorial ainda não escolhida.

A escolha é compatível com as diretrizes de livros da Springer Nature, que oferecem template próprio para monografias e também admitem a classe padrão `book` como alternativa. O template oficial não é obrigatório e não deve ser confundido com um layout final de produção. A classe AMS `amsbook` é documentada como classe para livros matemáticos da AMS; serve de referência de convenções, mas não foi adotada como requisito. Fontes oficiais e técnicas:
- Springer Nature, LaTeX author support: https://www.springernature.com/la/authors/campaigns/latex-author-support
- Springer Nature, Book manuscript guidelines: https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines
- CTAN, amsbook: https://www.ctan.org/pkg/amsbook
- AMS, manual das classes amsart/amsproc/amsbook: https://tug.ctan.org/macros/latex/required/amscls/doc/amsclass.pdf

O projeto usa fonte serifada clássica coordenada `newtxtext/newtxmath`, matemática AMS, margens em proporção de livro (6.5 × 9.5 in), entrelinha 1.12, cabeçalhos correntes e numeração por capítulo para teoremas e equações. São escolhas provisórias do autor, não exigências atribuídas à Springer ou AMS. A seleção final de classe, formato de corte, margens, bibliografia e índice depende da série/editora.

## 4. Estrutura criada

- `latex/volume-I/main.tex`: documento mestre, front matter, sumário, corpo, bibliografia e índice.
- `latex/volume-I/preamble.tex`: pacotes matemáticos, fontes, margens, cabeçalhos, ambientes e numeração.
- `latex/volume-I/edutnbook.sty`: helpers do projeto, legendas bilíngues e emissão de alt text no log.
- `latex/volume-I/chapters/ch04-reidemeister-moves.tex`: conversão integral da tradução inglesa de trabalho do capítulo 4, com uma figura TikZ explicativa e uma tabela editável.
- `latex/volume-I/references.bib`: somente Reidemeister (1932), Kawauchi (1996) e Queffelec (2025), cujos metadados estão registrados/auditados na bibliografia do repositório.
- `latex/volume-I/figures/alt-text.md`: registro PT/EN de figura e tabela, além do estado das figuras de pesquisa ainda não inseridas.
- `latex/volume-I/README.md`: decisões, instruções de compilação e pendências.
- `.github/workflows/latex-volume-I-proof.yml`: compilação de prova, verificação de PDF/fontes e artefato CI.

A expressão matemática do capítulo usa variáveis em itálico matemático, frações empilhadas, `\equiv`, `\in`, `\mathbb{Z}`, relações com espaçamento matemático e ambiente `align`. Os contadores de equações e ambientes matemáticos são por capítulo. O índice é gerado por MakeIndex.

## 5. Estado e ressalvas

No momento deste registro, a CI de LaTeX `53221586747` e a CI corretiva AH.885 `53221237481` foram disparadas e aguardam conclusão. O PDF não deve ser anunciado como compilado até verificar o artefato, as fontes incorporadas e o log. A amostra é uma conversão de trabalho, não liberação editorial: o capítulo 4 ainda depende de revisão matemática, revisão das figuras, revisão bibliográfica e copy-editing.

Faltam converter os capítulos 1–3 e 5–34; os capítulos 35–43 continuam sem fonte. A edição inglesa continua planejada como principal e a portuguesa como complementar. Não há submissão a editora. A marcação de alt text está registrada, mas o PDF ainda não é PDF/UA totalmente marcado. As decisões de classe final, formato de corte, estilo de referências, índice final e requisitos de acessibilidade dependem da editora; decisões de escopo e linguagem final dependem do autor.

## 6. Próximos passos

1. Verificar as duas CIs, examinar o PDF e registrar o resultado da compilação.
2. Fazer auditoria independente do refinamento comum e da triangulação da AH.885; não homologar antes disso.
3. Converter o capítulo 1 ou 5 e estabelecer um processo de conversão capítulo a capítulo com revisão matemática.
4. Consolidar a bibliografia auditada sem preencher lacunas com metadados presumidos.
5. Atualizar a página pública e verificar diretamente a URL publicada.

## Atualização após a CI corretiva da AH.885

A CI `53221237481` concluiu com sucesso no commit `b2755197efc5f726f9a5a6865c44f3667a62c3c1`. Com o refinamento comum exato, a saída registra 69 triângulos (em vez dos 77 da rotina anterior) e confirma seis lentes com apenas os dois extremos comuns. A mudança remove o risco conhecido de cortar vértices por reamostragem uniforme incompatível.

**A etapa continua não homologada.** O sucesso verifica o novo código, mas a auditoria ainda deve conferir a bijeção cíclica dos vértices de fronteira, a não interseção das diagonais correspondentes e a coerência das seis aplicações PL. A extensão tridimensional relativa aos extremos também deve ser articulada com a construção AH.858, sem extrapolar o resultado local para qualquer diagrama abstrato.


## Atualização editorial — 02/01/2027: tipografia, ambientes e CI

A auditoria da CI corretiva AH.885 53221237481 foi concluída: success, commit b2755197efc5f726f9a5a6865c44f3667a62c3c1. O refinamento comum exato substituiu a reamostragem uniforme por índice de segmento. O resultado registra seis lentes, 69 triângulos no total e interseção fonte/alvo somente nos dois extremos de cada arco. O resultado **continua sem homologação científica**: a correspondência cíclica dos vértices de fronteira, a compatibilidade das diagonais, a coerência das seis aplicações PL e a extensão tridimensional relativa aos extremos ainda precisam de auditoria matemática.

Na fonte LaTeX foram adicionados ambientes equivalentes em português (teorema, lema, definição, proposição, corolário, exemplo, observação e demonstração) e Observation no conjunto inglês. O arquivo latex/volume-I/tests/math-environments-smoke.tex compila separadamente todos os ambientes em ambos os idiomas, incluindo expressões com frações empilhadas, congruência, pertinência, inteiros, teto e align.

A primeira execução do teste de ambientes (53225982823) compilou tanto o capítulo quanto o smoke test, mas falhou na checagem de fontes por um erro no índice de coluna do parser pdffonts. O relatório pdffonts apresenta type como duas colunas (Type 1), portanto a coluna emb é $5; o workflow foi corrigido para verificar esse campo. A CI com o parser corrigido foi disparada em 53226212173; estado/conclusão e artefato devem ser registrados após seu término. A compilação anterior 53224265661 havia gerado PDF de 16 páginas, .bbl, .ind, fontes incorporadas e artefato 18434599214, mas ainda não incluía o teste PT/EN.

Fontes oficiais/técnicas registradas no README:
- Springer Nature, Book manuscript guidelines: https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines
- Springer Nature, LaTeX author support: https://www.springernature.com/la/authors/campaigns/latex-author-support
- CTAN/AMS, amsbook: https://ctan.org/pkg/amsbook
- AMS, amsclass.pdf: https://tug.ctan.org/macros/latex/required/amscls/doc/amsclass.pdf
- CTAN, newtx: https://ctan.org/pkg/newtx

A diretriz Springer consultada afirma que as ferramentas de preparação LaTeX não são obrigatórias e que a classe padrão book é alternativa permitida para monografias. Isso é uma permissão geral publicada, não uma obrigação de adotar book nem garantia de aceitação para qualquer série. A AMS descreve amsbook como classe destinada ao estilo de livros matemáticos da AMS. A fonte atual permanece deliberadamente neutra; decisão final de classe e layout depende da série/editora.

O PDF de prova continua sendo PDF não marcado (Tagged: no na execução anterior), sem declaração PDF/UA. O registro de alt text é textual e é emitido no log; não está incorporado como texto alternativo semântico em estrutura PDF. A amostra do capítulo 4 segue uma tradução inglesa de trabalho e não foi aprovada matematicamente, visualmente ou linguisticamente para submissão. Capítulos 1–3 e 5–34 aguardam conversão/revisão; 35–43 continuam sem fontes. Nenhuma submissão editorial foi feita.
