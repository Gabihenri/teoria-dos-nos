# Checklist editorial e de submissão — Volume I

Legenda: **Existe** = material localizado; **Parcial** = há base, mas não está no formato/estado final; **Falta** = não localizado; **Decisão** = depende do autor; **Editora** = depende de instrução/contrato editorial.

## A. Proposta à editora

| Item | Estado | Evidência / ação |
|---|---|---|
| Título e subtítulo | Parcial / Decisão | Há título de trabalho em proposal-en.md; Leandro precisa aprovar o título definitivo. |
| Tipo de livro e público | Parcial | Proposta classifica como monografia acadêmica com exposição didática; validar público e nível. |
| Resumo e descrição curta | Parcial | Rascunho em inglês criado; ajustar ao formulário vigente da editora. |
| 3–5 unique selling points | Parcial | Rascunho criado; conferir limite de caracteres do formulário Springer. |
| Sumário detalhado e sinopse por capítulo | Parcial | Matriz 1–43 criada; capítulos 33–34 têm fontes técnicas, ainda não editoriais; capítulos 35–43 são planejamento sem arquivos. |
| Concorrência/obras comparáveis | Parcial | Lista inicial de cinco obras; ampliar e verificar edição, preço/disponibilidade, séries e títulos recentes. |
| Biografia do autor e CV | Falta / Decisão | Nome do autor conhecido; formação, cargos acadêmicos, publicações, CV e bio final não foram fornecidos neste dossiê. |
| ORCID | Falta / Decisão | Confirmar se existe e informar o identificador. |
| Afiliação e contato editorial | Falta / Decisão | Confirmar afiliação formal, e-mail profissional e dados que podem ser enviados à editora. |
| Extensão, páginas e palavras | Falta | Medir após seleção e reescrita dos capítulos; não estimar sem manuscrito consolidado. |
| Cronograma e data de entrega | Falta / Decisão | Definir depois de avaliar volume de revisão e tradução. |
| Série editorial preferida | Editora / Decisão | Consultar editor sobre selo/coleção apropriados. |
| Capítulos-amostra | Parcial | Amostras EN dos capítulos 4 e 5 existem em Markdown e LaTeX. Terminologia inicial auditada; legendas bilíngues/alt text das tabelas do cap. 5 foram acrescentados, mas aguardam nova prova e inspeção. Revisão matemática, bibliográfica, copy-editing e liberação continuam pendentes. |
| Submissão exclusiva | Decisão | A proposta Springer deve ser considerada primeiro; não submeter simultaneamente à AMS sem liberação/anuência da primeira editora. |

A Springer Nature informa que a proposta deve incluir descrição, público, nomes de autores e prazo esperado; seu formulário inclui título, tipo, extensão, sumário detalhado, descrição, palavras-chave, unique selling points, concorrentes, biografia/CV e material de apoio. O formulário pede que se informe se a proposta foi submetida a outra editora e solicita consideração exclusiva. Fontes: [Getting Started](https://www.springernature.com/gp/authors/publish-a-book/getting-started), [Book Proposal Form](https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/SN_BPF_EN.pdf).

A página oficial da [AMS | MAA Press](https://maa.org/maa-press/) informa que propostas podem ser submetidas por formulário e que o envio de manuscrito completo tem formulário próprio com requisitos. A parceria AMS–MAA tem coleções e públicos distintos; a adequação à coleção deve ser confirmada com o editor de aquisição. Isso não substitui as instruções específicas do AMS Book Program.

## B. Manuscrito e estrutura

| Item | Estado | Ação |
|---|---|---|
| Capítulos 1–34 | Existem em fontes de pesquisa/Markdown e LaTeX de trabalho | Os capítulos 1–34 têm fontes LaTeX integradas ao mestre; os níveis de maturidade variam. Capítulos 33–34 são sínteses técnicas em desenvolvimento, não capítulos prontos para submissão. |
| Capítulos 33–34 | Parcial | Fontes LaTeX existentes e compiladas; ainda requerem revisão editorial e matemática independente. O capítulo 34 preserva explicitamente limites dos certificados e do censo projetado. |
| Capítulos 35–43 | Existem como fontes LaTeX de trabalho | Os nove capítulos estão no mestre e compilam; existência técnica não equivale a revisão, aprovação ou liberação editorial. Conferir individualmente fontes, referências, matemática e dependências. |
| Ordem e numeração | Parcial / Decisão | Há 43 capítulos numerados e compilados. A decisão sobre o papel do capítulo 2 e a condensação do capítulo 30 permanece editorial; confirmar a arquitetura final com o autor/editor. |
| Resumo de cada capítulo | Falta | Preparar abstract de até 200 palavras para a versão Springer, que os recomenda fortemente. |
| Título, sumário e front matter | Falta | Preparar title page, contents, lista de figuras/tabelas e dados de autor. |
| Prefácio, agradecimentos e apresentação | Falta / Decisão | Itens opcionais; decidir após revisão editorial. |
| Lista de símbolos e abreviações | Falta | Recomendada se a densidade de notação justificar. |
| Referências completas por capítulo ou volume | Parcial | Existe bibliografia em Markdown; referências precisam de normalização, DOI/ISBN e checagem de citação. |
| Índice remissivo | Existe como fonte; decisão editorial pendente | 250 macros `\\index` nos capítulos 1–43; índice gerado no PDF de 217 páginas. Confirmar com a editora se o índice será mantido e qual entrega/estilo final será exigido. |
| Glossário | Falta / Decisão | Opcional; avaliar após estabilizar a terminologia. |
| Exercícios e soluções | Decisão | Não há política editorial definida; depende do público/coleção. |

A Springer informa uma ordem específica de front matter, numeração consecutiva dos capítulos, abstracts de capítulo fortemente recomendados, e que o índice deve ser confirmado com o editor. Quando solicitado, recomenda indexar os termos na fonte LaTeX com o comando index. Fonte: [Manuscript Guidelines](https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines).

## C. LaTeX e arquivos-fonte

| Item | Estado | Ação |
|---|---|---|
| Projeto LaTeX principal | Existe | `latex/volume-I/main.tex`, `preamble.tex` e `edutnbook.sty`; classe padrão `book`, neutra em relação à editora. Não é template oficial Springer nem AMS. |
| Um arquivo .tex por capítulo | Existe como fonte de trabalho | 43 fontes de capítulos numerados no diretório `chapters/`; há também um arquivo auxiliar de tabelas do capítulo 5. Conversão e revisão editorial não estão uniformemente concluídas. |
| Arquivos de estilo e fontes | Parcial | `edutnbook.sty` e preâmbulo existem; a prova compila e valida fontes incorporadas. Classe/template definitivo, acessibilidade PDF/UA e eventuais ajustes exigidos pela série ainda dependem de decisão/instrução editorial. |
| Bibliografia .bib | Existe, revisão parcial | `references.bib` contém 21 chaves; build 301 processou 19 entradas com zero warnings BibTeX. `Rolfsen1976` e `Adams2004` não foram emitidas; decidir citar ou remover após revisão. Pendências de metadados/edições permanecem no relatório bibliográfico. |
| Equações numeradas | Parcial/Falta | As fontes Markdown usam display math, mas não há numeração uniforme por capítulo. |
| Labels e referências cruzadas | Falta | Adotar labels e referências cruzadas no padrão do template. |
| PDF integral de prova | Existe como artefato de CI | Build 304 gerou PDF de 217 páginas; fontes validadas como incorporadas. É prova de trabalho, não PDF final da editora. |
| Pacote de fontes completo | Parcial | Fontes LaTeX, BibTeX, estilos, figuras e instruções existem no repositório; inventário de direitos, arquivos de produção de figuras, acessibilidade e pacote final dependem de revisão/decisões. |

A Springer aceita manuscritos Word ou LaTeX e disponibiliza templates para monografias. As diretrizes de submissão pedem fontes originais e um PDF final com fontes incorporadas, além de pasta separada de permissões de terceiros. A formatação final é responsabilidade da editora; não se deve imitar manualmente o layout final. Fontes: [LaTeX author support](https://www.springernature.com/la/authors/campaigns/latex-author-support), [Submitting the manuscript](https://www.springernature.com/us/authors/publish-a-book/submitting-your-manuscript).

## D. Figuras, tabelas e direitos

| Item | Estado | Ação |
|---|---|---|
| Diagramas RI, RII e RIII | Existe em SVG combinado | diagramas/reidemeister-moves.svg; conferir a matemática e preparar arquivos de produção. |
| Nó trivial / RI | Existe em SVG | diagramas/unknot-reidemeister-I.svg; conferir a representação do cruzamento. |
| Enlace de Hopf | Existe em SVG | diagramas/hopf-link.svg; revisar orientação, sobre/baixo e texto alternativo (atualmente mistura espanhol/português). |
| Comparação Hopf / unlink | Existe em SVG | diagramas/hopf-group-comparison.svg; verificar representação do complemento e rótulos. |
| Figura base meridiana C15 | Existe em SVG técnico | figuras/base-meridiana-esfera-puncturada.svg; uso no livro depende de decisão e revisão científica. |
| Arquivos EPS com fontes incorporadas | Falta | Springer indica EPS para diagramas e fontes incorporadas; gerar a partir do vetor-fonte após revisão. |
| Raster de alta resolução | Falta | Não foram localizados PNG/TIFF/PDF editoriais. Criar apenas quando necessário. |
| Legendas e chamadas no texto | Parcial | Padronizar numeração por capítulo e citações sequenciais. |
| Texto alternativo (alt text) | Parcial | Registro bilíngue `latex/volume-I/figures/alt-text.md` existe; cap. 4 tem descrições EN/PT para seus objetos. Alt text EN/PT foi acrescentado às duas tabelas do cap. 5 e aguarda recompilação/inspeção. PDF atual continua sem estrutura marcada (`Tagged: no`); registro não equivale a PDF/UA. |
| Tabelas editáveis | Parcial / Existe | As duas tabelas comparativas do cap. 5 estão em LaTeX editável. Build 304 foi inspecionado: legendas bilíngues e alt text aparecem; tabelas completas e legíveis, sem cortes/sobreposições observados. |
| Manifesto de figuras/tabelas | Parcial | Inventário inicial em visual-inventory.md; criar manifesto completo após auditoria. |
| Permissões de terceiros | Falta | Registrar origem/licença de cada elemento externo; obter autorização quando necessária. |
| Capa e contracapa | Falta / Editora | Em geral, a arte final depende da editora; preparar título, sinopse, bio e palavras-chave. |

A Springer especifica EPS com fontes incorporadas para diagramas, TIFF de pelo menos 1200 dpi para line art digitalizada, 300 dpi para fotos/desenhos com sombreamento fino e 600 dpi para combinação de halftone e line art. Recomenda texto alternativo para figuras e tabelas em formato de imagem. As legendas devem ficar no arquivo de texto, com elementos identificados, e tabelas não devem ser entregues como figuras. Fonte: [Springer Nature Book Manuscript Guidelines](https://www.springernature.com/gp/authors/publish-a-book/manuscript-guidelines).

Esses requisitos são os da orientação consultada da Springer Nature; não são automaticamente requisitos da AMS. Para AMS, deve-se obter a versão vigente do Author Handbook, AMS Style Guide e Graphics Guidelines antes da preparação final.

## E. ISBN, DOI, publicação e acesso aberto

| Item | Estado | Ação |
|---|---|---|
| ISBN inglês impresso | Falta / Editora | Normalmente atribuído pelo publisher responsável pela publicação. |
| ISBN inglês digital | Falta / Editora | Confirmar produto/formato (EPUB, PDF etc.) e atribuição. |
| ISBN português impresso | Falta / Editora | Edição em idioma diferente requer ISBN próprio. |
| ISBN português digital | Falta / Editora | Edição e formato devem ser identificados separadamente. |
| ISBNs por encadernação/formato | Falta / Editora | Hardback, paperback e formatos digitais podem exigir identificadores distintos. |
| DOI do livro/capítulos | Falta / Editora | Confirmar se o publisher registra DOI, agência e níveis (livro/capítulo). |
| Metadados DOI | Falta | Título, autores, afiliações, datas, ISBNs e landing page estável. |
| Licença e direitos de publicação | Falta / Editora / Decisão | Negociar compatibilidade com CC BY 4.0 e a disponibilidade pública prévia do material. |
| Acesso aberto | Decisão / Editora | Avaliar opção OA, BPC, financiamento, licença e direitos. |
| Ficha catalográfica | Editora / Decisão | Avaliar para a edição brasileira, conforme o fluxo da editora e as regras locais; não é requisito universal da Springer/AMS. |

A International ISBN Agency informa que cada idioma e cada formato de publicação precisam de ISBN distinto; a responsabilidade de atribuição é do publisher responsável, que normalmente solicita números à agência nacional onde está estabelecido. Ver [ISBN assignment](https://www.isbn-international.org/content/isbn-assignment) e [How to get an ISBN](https://www.isbn-international.org/index.php/content/how-get-isbn/24).

A Crossref informa que o prefixo DOI é concedido a membros e que o DOI só se torna ativo após o registro do conteúdo e de seus metadados. Portanto, não criar nem anunciar DOI antes de confirmação do publisher/registrante. Ver [Crossref Content Registration](https://www.crossref.org/services/content-registration/).

A Springer Nature informa que livros OA têm book processing charge (BPC), com possível apoio institucional ou de financiadores. Ver [Publishing an OA book](https://www.springernature.com/gp/open-science/journals-books/books/publish).

## F. Revisão científica e linguística

| Item | Estado | Ação |
|---|---|---|
| Revisão matemática independente | Falta | Convidar especialistas externos, com áreas compatíveis aos blocos do livro. |
| Relatórios e respostas aos revisores | Falta | Registrar cada observação, decisão e alteração. |
| Revisão de fontes primárias | Parcial | Auditar atribuições, páginas, edições e DOI. |
| Revisão de inglês acadêmico | Falta | Revisar após estabilizar matemática e estrutura. |
| Tradução/adaptação portuguesa | Falta | Fazer a edição complementar após estabilizar a versão inglesa. |
| Revisão terminológica EN/PT | Falta | Construir glossário bilíngue de termos matemáticos. |
| Prova tipográfica | Falta / Editora | Revisar a prova enviada pela editora no prazo contratual. |

## G. Riscos de direitos e disponibilidade pública

O repositório declara CC BY 4.0 para textos, diagramas e tabelas, salvo indicação em contrário. O conteúdo de pesquisa já está publicamente acessível. Isso precisa ser revelado na conversa editorial, junto com a proposta de revisão e expansão. Não presumir que a editora aceite cessão exclusiva de conteúdo previamente licenciado, nem retirar/alterar licenças já concedidas sem análise jurídica e autorização do autor.

A Springer informa que, para material de terceiros, o autor deve obter permissões adequadas para os formatos e mídias previstos, salvo exceção legal aplicável. A política de direitos deve ser analisada item a item.

## Resultado do checklist

**Não submeter ainda.** O pacote de proposta existe como rascunho, mas faltam a decisão de escopo, os capítulos finais, a revisão externa, o manuscrito inglês em formato de produção, o inventário de direitos e os dados completos do autor. A submissão será autorizada somente após decisão expressa do autor.

### Campos explícitos do formulário Springer Nature

| Campo oficial | Estado | Ação |
|---|---|---|
| First name / Last name | Parcial | Nome completo conhecido; confirmar a forma exata de publicação. |
| Email | Falta / Decisão | Inserir e-mail profissional autorizado. |
| ORCID iD | Falta / Decisão | Recomendado pela Springer; confirmar ou criar. |
| Institution / Department | Falta / Decisão | Confirmar afiliação e departamento que devem aparecer. |
| City / Country | Falta / Decisão | Preencher dados de cidade e país conforme o autor autorizar. |
| Biography e short CV | Falta | Formulário pede bio curta (idealmente 2–3 parágrafos) e CV. |
| Originality of work | Parcial / Decisão | Declarar expressamente a publicação pública prévia dos rascunhos e a licença CC BY 4.0; explicar a revisão/expansão proposta. |
| Authored or edited work | Parcial | O dossiê assume livro autoral de um único autor; confirmar. |
| Estimated pages | Falta | Medir após consolidar capítulos. |
| Black-and-white figure count | Falta | Contar após auditoria visual. |
| Colour figure count | Falta | Contar após decidir uso de cor e custo. |
| Electronic supplementary material | Decisão | Definir se códigos, verificadores e dados serão material suplementar ou apenas repositório. |
| Expected manuscript submission date | Falta / Decisão | Definir após cronograma de revisão e tradução. |
| Keywords | Parcial | 13 palavras-chave em proposal-en.md; revisar SEO. |
| Unique selling points | Parcial | Cinco linhas em proposal-en.md; validar limite de 120 caracteres por linha. |
| Book description | Parcial | Texto em inglês criado; máximo do formulário: 3.000 caracteres. |
| Hyperlinks in form | Atenção | O formulário pede que não sejam incluídos hyperlinks, exceto o endereço de e-mail. A proposta interna contém links de verificação; removê-los ao copiar para o formulário. |

**Ponto contratual específico da Springer OA:** a política oficial informa que, em livros OA sob CC BY, o autor retém o copyright e normalmente concede à Springer Nature direitos não exclusivos; sob CC BY-NC-ND, a concessão usualmente envolve direitos comerciais e derivados exclusivos. Isso deve ser comparado com a licença CC BY 4.0 já declarada no repositório e discutido antes de assinar. A política também descreve o BPC/CPC e informa que não oferece waiver por necessidade financeira; a opção não OA continua disponível para títulos Springer/Palgrave quando não há financiamento. Fonte: [Springer Nature — Book policies](https://www.springernature.com/gp/open-science/policies/book-policies).


## Atualização de estado — 01/01/2027

A existência dos arquivos dos capítulos 33–34 não equivale à liberação editorial. Para o capítulo 34, AH.841 (`53193050732`), AH.842 (`53193236660`) e AH.843 (`53193372882`) têm CI aprovada. Os resultados são certificados computacionais locais da candidata PL; não estabelecem isotopia ambiente nem completam a prova geométrica do movimento Reidemeister III. Manter os capítulos 33–34 como **parciais / não liberados**, até revisão matemática externa, consolidação de fontes, redação editorial e fechamento explícito das lacunas.


## Atualização de estado — 01/01/2027 (AH.844–847)

A auditoria do TN-V-008 avançou após a última revisão editorial: AH.844 (CI `53193746538`), AH.845 (`53193945115`) e AH.846 (`53194068459`) estão homologadas. AH.846 confirmou que os 108 clusters globais de zeros de determinantes envolvem, cada um, apenas um tipo de par de fios (AB, AC ou BC); esse resultado não substitui a classificação de incidência geométrica. AH.847 cruza o ledger global com a auditoria de segmentos finitos e permanece pendente de CI (`53194250454`, última consulta: em execução).

O capítulo 34 é, portanto, um documento técnico em atualização, não um capítulo pronto para submissão. Os capítulos 33 e 34 continuam **existentes, parciais e não liberados**. As traduções inglesas dos capítulos 4 e 5 também permanecem rascunhos: a revisão do capítulo 4 ainda precisa fechar os modelos locais explícitos/citados e dados de altura das figuras; a do capítulo 5 depende, entre outros itens, da correção do SVG Hopf, da auditoria da convenção multivariável de Alexander e da normalização de Jones. Nenhum dos dois está liberado como amostra editorial.


## C.1. Estado atualizado da fonte LaTeX — 01/01/2027

| Item | Estado | Evidência / ação |
|---|---|---|
| Documento mestre LaTeX | Existe | latex/volume-I/main.tex; usa classe padrão book, não classe de editora. |
| Preâmbulo matemático | Existe | latex/volume-I/preamble.tex; newtx, AMS, numeração por capítulo e cabeçalhos. |
| Pacote .sty do projeto | Existe | latex/volume-I/edutnbook.sty; macros de legenda bilíngue e alt text. |
| Classe .cls própria | Não criada deliberadamente | A classe padrão book é a base neutra; não antecipar classe proprietária sem orientação editorial. |
| Capítulo-amostra | Existe como fonte | Capítulo 4 integral convertido de tradução de trabalho; revisão matemática, visual e linguística pendente. |
| BibTeX | Existe, escopo restrito | Três referências com metadados auditados: Reidemeister 1932, Kawauchi 1996, Queffelec 2025. |
| Índice remissivo | Estrutura criada | makeidx e entradas index; conferir geração e paginação após CI. |
| Alt text PT/EN | Registro criado | latex/volume-I/figures/alt-text.md; PDF/UA ainda não implementado. |
| PDF de prova | Aguardando confirmação de CI | Workflow .github/workflows/latex-volume-I-proof.yml; verificar artefato, log e fontes incorporadas. |
| Conversão dos demais capítulos | Falta | Converter após revisão, um capítulo por vez; capítulos 35–43 ainda sem fonte. |

## Atualização de reconciliação com o estado real — 02/01/2027

Esta seção substitui qualquer linha anterior que ainda diga que os capítulos 33–43 ou o projeto LaTeX não existem. O repositório contém 43 fontes LaTeX de capítulos numerados, mais o arquivo auxiliar das tabelas do capítulo 5. A prova do build 304 tem 217 páginas. O fonte contém 250 macros de índice nos capítulos 1–43.

| Item de controle | Estado atual | Evidência / decisão |
|---|---|---|
| Referências e citações | **Existe / validado tecnicamente** | Build 289 e build 301 não registram referências/citações indefinidas; build 301 processou 19 entradas BibTeX com `warning$ -- 0`. A validação de compilação não resolve as pendências bibliográficas de edições e metadados. |
| Overfulls | **Parcial / residual mínimo** | Build 304: cap. 30 = 0,10214 pt; caps. 33 e 34 = nenhum overfull. O overfull de 3,70724 pt do cap. 34 foi eliminado pela quebra forçada. |
| PDF/UA | **Falta** | `pdfinfo` reporta `Tagged: no`. Alt text em registro e emissão em log não produzem estrutura semântica marcada. |
| Página pública | **Artefato gerado e verificado; HTTP direto pendente** | Pages 5253 concluiu com sucesso para o commit `a197b396`. O artefato `18452507852` foi extraído e conferido: página do livro, proposta, checklist e auditoria de amostras presentes; 43 capítulos, 250 macros, build 304, estado NÃO SUBMETER e PDF/UA pendente aparecem corretamente. A abertura HTTP direta da URL pública continua inacessível pela ferramenta. |
| Título, escopo e capítulos | **Decisão** | Aprovar título/subtítulo, papel do capítulo 2, extensão final e tratamento editorial do capítulo 30; confirmar quais capítulos compõem a submissão inicial. |
| Dados do autor e cronograma | **Falta / decisão** | Bio, CV, ORCID, afiliação, e-mail autorizado, estimativa final de palavras/páginas e data de entrega ainda precisam ser fornecidos/aprovados. |
| Política de figuras | **Parcial / editora** | Fontes vetoriais existem; arquivos finais de produção e permissões ainda precisam de inventário. Não presumir exigência AMS ou formato final sem as instruções do editor escolhido. |

## Auditoria das amostras inglesas — capítulos 4 e 5

- **Capítulo 4:** terminologia consistente em *link*, *link type*, *ambient isotopy*, *regular diagram*, *crossing*, *overpassing branch*, *underpassing branch*, *planar isotopy* e *type-I/II/III move*. A amostra mantém a distinção entre preservação local e direção global do teorema. As legendas de Figura 4.1, Figura 4.2 e Tabela 4.1 estão em PT/EN; alt text EN/PT consta do registro. A prova do build 301 foi reinspecionada visualmente nas páginas físicas 32–38: objetos legíveis, sem corte ou colisão observado. A aprovação é visual, não matemática nem PDF/UA.
- **Capítulo 5:** terminologia consistente em *unknot*, *positive Hopf link*, *linking number*, *writhe*, *link exterior*, *link complement*, *fundamental group*, *multivariable Alexander invariant* e *Jones polynomial*. O texto distingue exterior de complemento e explicita convenções. Permanecem pendentes a auditoria independente da convenção multivariável de Alexander, a conferência dos valores Jones e a bibliografia Rolfsen/Adams. A prova do build 301 foi reinspecionada nas páginas físicas 39–44: tabelas legíveis, sem cortes ou colisões. Contudo, suas legendas estavam apenas em inglês; no commit 9aa92d2 foram acrescentadas legendas bilíngues e alt text às duas tabelas. É obrigatória nova compilação e inspeção antes de aprovar a revisão.
- **Figuras do capítulo 5:** a amostra LaTeX atual não inclui o SVG Hopf como figura de produção. A menção ao SVG no rascunho Markdown não deve ser confundida com uma figura inserida e aprovada no PDF. TN-V-010/TN-V-011 continuam sob gate visual e matemático separado.

**Decisão de submissão:** manter **NÃO SUBMETER**. A existência de 43 capítulos e de uma prova compilável não substitui a revisão matemática independente, a revisão bibliográfica, o copy-editing, a decisão de escopo, os direitos sobre material já público e a liberação das amostras.

### Atualização após build 304 — 02/01/2027

Build 304 (run `53266069306`, artefato `18452063287`) concluiu com sucesso. O PDF de 217 páginas tem 19 entradas BibTeX processadas, zero warnings BibTeX, nenhuma referência/citação indefinida e fontes incorporadas. Restou um único overfull de 0,10214 pt no capítulo 30; capítulos 33 e 34 não têm overfull. Hyperref warnings: 15; font warnings: 5. PDF/UA continua pendente (`Tagged: no`). A inspeção visual dedicada do capítulo 5 foi repetida após as legendas bilíngues/alt text; índice 215–217 e caminho do capítulo 34 também foram reinspecionados. Ver `diario_de_pesquisa/auditoria-submissao-e-amostras-volume-I-2027-01-02.md`.


### Atualização build 311 — 02/01/2027

Build 311 (run `53267413962`, artefato `18453815955`) concluiu com sucesso. PDF de 217 páginas. Avisos `hyperref`: zero (15 no build 304); um overfull de 0,10214 pt no capítulo 30; cinco avisos de fonte; nenhuma referência/citação indefinida na verificação final. A inspeção visual dedicada cobriu capítulos 6, 24, 25, 30, 31 e 36 e o índice (páginas físicas 215–217). PDF/UA continua pendente (`Tagged: no`).
