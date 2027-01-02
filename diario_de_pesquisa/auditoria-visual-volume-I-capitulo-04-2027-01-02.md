# Auditoria visual dedicada — Volume I, Capítulo 4

**Data:** 02/01/2027  
**Escopo:** todos os objetos visuais efetivamente incluídos no documento mestre LaTeX da prova atual do Volume I. O `main.tex` inclui somente o Capítulo 4 nesta etapa; este inventário é completo para essa prova, não para os capítulos ainda não convertidos.  
**Regra de entrada:** nenhum objeto visual pode ser publicado no livro sem inventário, conferência matemática, inspeção visual do PDF e classificação explícita.

## 1. Padrão visual editorial

A direção visual aprovada para a amostra é a de um livro científico: azul-marinho discreto para estruturas principais, teal moderado para estruturas secundárias, halos brancos para indicar sobrepassagem, curvas Bézier suaves, pontas arredondadas, setas de orientação quando necessárias e sombras muito leves apenas para separação visual. Cores não podem ser o único código semântico. Rótulos e linhas devem permanecer distinguíveis em escala de impressão e em escala de cinza.

TikZ é a fonte editável; a saída PDF é vetorial. Tabelas usam booktabs, espaçamento vertical adequado, colunas controladas e sombreamento alternado discreto. Caixas de teoremas/proposições e conceitos têm fundo pálido e borda fina. Legendas são bilíngues PT/EN e todos os objetos gráficos/tabelas têm registro de texto alternativo nos dois idiomas. Renderizações 3D só entram quando esclarecem uma afirmação espacial e derivam de uma imersão matematicamente especificada.

## 2. Critérios obrigatórios

Cada item é avaliado em oito eixos:

1. **Correção matemática:** incidências, cruzamentos, dados de sobre/baixo, orientação, escala e relações representadas são corretos e não sugerem afirmações mais fortes que o texto.
2. **Legibilidade de cruzamentos:** a sobreposição é inequívoca; o ramo inferior tem lacuna/halo limpo e o ramo superior permanece contínuo.
3. **Resolução e formato:** fonte vetorial preservada no PDF; sem rasterização indevida, clipping ou perda de traços.
4. **Cor e contraste:** paleta sóbria, contraste suficiente, redundância não cromática e legibilidade em escala de cinza.
5. **Legenda e texto alternativo:** legenda bilíngue PT/EN; alt text bilíngue fiel e conciso.
6. **Numeração e referência:** contador de capítulo correto, label estável e referência cruzada quando o texto depende do objeto.
7. **Consistência:** tipografia, espessura, cores, margens, rótulos e hierarquia visual coerentes com o padrão do Volume I.
8. **Inspeção de publicação:** abrir e conferir cada item no PDF de prova e, após publicação, conferir a página pública diretamente. Workflow Pages verde não substitui a conferência do conteúdo servido.

Classificações:
- **APROVADO:** todos os critérios pertinentes foram conferidos e não há defeito impeditivo.
- **CORRIGIR:** há defeito, ou a conferência visual ainda não foi concluída.
- **SUBSTITUIR:** o objeto é matematicamente ambíguo/incorreto ou não pode ser reparado sem redesenho.

## 3. Inventário completo do conteúdo visual atualmente incluído

| ID | Cap. | Tipo | Código / arquivo-fonte | Exportação | Referência | Resultado |
|---|---:|---|---|---|---|---|
| ch04-fig-01-chapter-map | 4 | Esquema conceitual TikZ | latex/volume-I/chapters/ch04-reidemeister-moves.tex, fig:chapter-map | Vetor no PDF | Figura 4.1 | APROVADO VISUALMENTE na prova 53227944809 |
| ch04-fig-02-crossing | 4 | Diagrama TikZ | latex/volume-I/chapters/ch04-reidemeister-moves.tex, fig:generic-crossing | Vetor no PDF | Figura 4.2 | APROVADO VISUALMENTE na prova 53228262574; referência corrigida e conferida |
| ch04-tab-01-moves | 4 | Tabela comparativa | latex/volume-I/chapters/ch04-reidemeister-moves.tex, tab:move-comparison | Texto/vetor no PDF | Tabela 4.1 | APROVADO VISUALMENTE na prova 53227944809 |
| ch04-box-01-regular-diagram | 4 | Caixa conceitual | latex/volume-I/chapters/ch04-reidemeister-moves.tex + preamble.tex | Texto/vetor no PDF | Conceito local | APROVADO VISUALMENTE na prova 53227944809 |
| ch04-box-02-type-I | 4 | Caixa de lema | preamble.tex + lem:type-I | Texto/vetor no PDF | Lema 4.1 | APROVADO VISUALMENTE na prova 53227944809; quebra de página corrigida |
| ch04-box-03-type-II | 4 | Caixa de lema | preamble.tex + lem:type-II | Texto/vetor no PDF | Lema 4.3 | APROVADO VISUALMENTE na prova 53227944809 |
| ch04-box-04-type-III | 4 | Caixa de lema | preamble.tex + lem:type-III | Texto/vetor no PDF | Lema 4.5 | APROVADO VISUALMENTE na prova 53227944809 |
| ch04-box-05-sequence | 4 | Caixa de proposição | preamble.tex + prop:sequence-preserves-link | Texto/vetor no PDF | Proposição 4.7 | APROVADO VISUALMENTE na prova 53227944809 |

**Exclusões explícitas:** os SVGs antigos reidemeister-I.svg, reidemeister-II.svg e reidemeister-III.svg não são incluídos pelo documento mestre. Permanecem fora do livro. O inventário acima cobre todos os oito objetos visuais incluídos pelo main.tex nesta prova do Capítulo 4.

## 4. Inspeção item a item

| ID | Matemática / semântica | Legibilidade e contraste | Vetor / resolução | Legenda e alt text | Numeração / referência | Resultado |
|---|---|---|---|---|---|---|
| ch04-fig-01-chapter-map | Fluxo diagram data → local moves → spatial balls → global theorem coerente com o texto | Caixas, setas e rótulos legíveis | TikZ vetorial | Legenda PT/EN; alt text PT/EN no registro | Figura 4.1; referência cruzada renderizada corretamente | APROVADO VISUALMENTE |
| ch04-fig-02-crossing | Convenção sobre/baixo coerente; halo interrompe ramo inferior | Azul/teal e rótulos over/under distinguíveis | TikZ vetorial | Legenda PT/EN; alt text PT/EN no registro | Figura 4.2; fonte corrigida para remover referência antiga à Figura 4.1; revalidar na próxima prova | APROVADO VISUALMENTE |
| ch04-tab-01-moves | Eventos genéricos e variações +1/−1, +2/−2 e 0 coerentes | Colunas, linhas e sombreamento alternado legíveis | Texto/vetor | Legenda PT/EN; alt text PT/EN no registro | Tabela 4.1; chamada textual presente | APROVADO VISUALMENTE |
| ch04-box-01-regular-diagram | Definição consistente com a descrição de diagrama regular | Caixa e corpo legíveis | Texto/vetor | Cabeçalho bilíngue; alt text no registro | Sem numeração, conforme caixa conceitual | APROVADO VISUALMENTE |
| ch04-box-02-type-I | Enunciado e prova coerentes com a realização local descrita | Moldura, título e prova legíveis; lema permanece inteiro na página | Texto/vetor | Título e texto em inglês na edição de trabalho; alt text PT/EN no registro | Lema 4.1 | APROVADO VISUALMENTE |
| ch04-box-03-type-II | Enunciado e prova coerentes com o suporte local | Moldura, título e prova legíveis | Texto/vetor | Alt text PT/EN no registro | Lema 4.3 | APROVADO VISUALMENTE |
| ch04-box-04-type-III | Enunciado e prova coerentes com os três ramos | Moldura, título e prova legíveis | Texto/vetor | Alt text PT/EN no registro | Lema 4.5 | APROVADO VISUALMENTE |
| ch04-box-05-sequence | Proposição distingue a implicação local do argumento global | Moldura, enunciado e prova legíveis | Texto/vetor | Alt text PT/EN no registro | Proposição 4.7 | APROVADO VISUALMENTE |

**Nota de escopo:** a aprovação acima é de composição visual e coerência local na prova indicada; não substitui revisão matemática integral do capítulo, tradução para a edição portuguesa, nem implementação de PDF/UA. A referência textual antiga da figura de cruzamento foi corrigida na fonte e confirmada na CI 53228262574; a Figura 4.2 está aprovada quanto à composição visual.

## 5. Correções implementadas nesta revisão

- Cruzamento genérico redesenhado com curvas Bézier, cores sóbrias, halo branco no ramo inferior, seta de orientação, rótulos e sombra discreta.
- Adicionado mapa sequencial do capítulo, com quatro nós e setas.
- Adicionada caixa conceitual para a definição de diagrama regular.
- Lemas e proposição recebem caixas tipográficas discretas.
- Tabela comparativa recebe altura de linha ampliada e sombreamento alternado leve.
- Registro de alt text foi refeito em PT/EN e ligado aos IDs de inventário.

## 6. Limitações e pendências

- A composição dos oito itens foi aprovada visualmente nas provas 53227944809 e 53228262574. A aprovação não substitui a revisão matemática integral nem a revisão da tradução.
- O PDF permanece sem tags semânticas (Tagged: no); alt text no registro e no log não implementa PDF/UA.
- A verificação direta da página pública após o deploy permanece como gate separado; o sucesso do workflow não substitui a conferência do conteúdo servido.
- Nenhuma renderização 3D foi adicionada nesta etapa: o capítulo 4 trata de movimentos locais de diagramas, e uma renderização 3D ornamental poderia induzir leitura espacial indevida. Uma figura espacial só será incluída se o argumento exigir uma realização específica.
- O padrão deve ser aplicado aos próximos capítulos apenas depois de validar a amostra 4.

## 7. Decisão desta auditoria

**Estado geral: APROVADO VISUALMENTE — 8/8 objetos conferidos nas provas 53227944809 e 53228262574.** O padrão visual pode ser considerado validado para a amostra tipográfica e de composição do Capítulo 4, mas a liberação editorial do capítulo permanece condicionada à revisão matemática/editorial independente, à tradução integral e à verificação direta da página pública. Nenhuma aprovação decorre apenas de CI verde.



## 8. Resultado da primeira inspeção do artefato CI 53227502955

A execução terminou com sucesso e produziu `volume-I-latex-proof` (16 páginas). O PDF foi aberto em visão geral e em páginas individuais dos oito itens. `pdfinfo` confirmou 16 páginas, tamanho 6.5 × 9.5 in e `Tagged: no`; `pdffonts` confirmou incorporação de todas as fontes listadas. A inspeção visual confirmou o mapa (Figura 4.1), o cruzamento (Figura 4.2), a tabela 4.1, a caixa conceitual, os lemas II e III e a proposição com boa legibilidade. O lema I ficou dividido entre duas páginas, deixando a continuação do enunciado isolada no topo da página seguinte. Isso foi classificado como defeito de composição.

Correção aplicada no preâmbulo: `needspace` e `etoolbox`, com `\\BeforeBeginEnvironment` para reservar espaço antes de lemas e proposições. Também foram adicionadas referências cruzadas explícitas para as duas figuras e para a tabela. Essas correções ocorreram após o artefato 53227502955; portanto, o PDF inspecionado ainda não contém essas últimas mudanças. Naquele momento, o estado geral permanecia **CORRIGIR**; essa pendência foi encerrada pelas provas posteriores 53227944809 e 53228262574, registradas nas seções 9 e 10.


## 9. Registro histórico — segunda inspeção, prova CI 53227944809

A CI 53227944809 (commit ba86dfa) concluiu todas as etapas e gerou o artefato volume-I-latex-proof. O PDF de 16 páginas foi extraído e renderizado; foram abertas e inspecionadas as páginas 7 a 13, cobrindo os oito itens inventariados. O mapa, o cruzamento, a tabela, a caixa conceitual, os três lemas e a proposição foram vistos individualmente. O Lema 4.1 agora permanece integral em uma página, com moldura e prova em composição legível. A Figura 4.1 e a Figura 4.2, bem como a Tabela 4.1, têm referências cruzadas renderizadas corretamente. A tabela cabe na página e mantém legibilidade. pdffonts confirma incorporação de todas as fontes. pdfinfo confirma 16 páginas, 6.5 × 9.5 in e Tagged: no.

Durante a leitura do texto extraído, foi detectada uma referência residual à “original working Figure 4.1” no parágrafo sobre o Movimento II, embora a ilustração de cruzamento atual seja a Figura 4.2. A fonte foi corrigida no commit 586d867 para apontar a Figura 4.2 e explicar que o SVG antigo não é usado. A recompilação desse commit foi concluída na CI 53228262574; a verificação final da Figura 4.2 está registrada na seção 10. A página pública foi publicada pelo workflow Pages 53228101611 (sucesso), mas a URL pública não pôde ser aberta diretamente pelo navegador nesta sessão; a verificação pública permanece pendente.


## 10. Verificação final da referência e aprovação visual — CI 53228262574

A CI 53228262574, baseada no commit 586d867, concluiu com sucesso compilação, smoke test matemático, instalação dos utilitários PDF, validação de fontes e upload do artefato 18435704602. O PDF final mantém 16 páginas, formato 6.5 × 9.5 in e Tagged: no. pdffonts confirma incorporação de todas as fontes. A extração de texto não contém mais “original working Figure 4.1”; o parágrafo agora referencia “Figure 4.2”. A página 9 foi renderizada e aberta: Figura 4.2, legenda PT/EN, halo, ramo superior e rótulos estão legíveis; o Lema 4.1 continua inteiro na mesma página. Resultado: 8/8 objetos visuais inspecionados e aprovados quanto à composição visual nesta prova. Isso não equivale a revisão matemática integral, aprovação da tradução, PDF/UA ou verificação direta da página pública. A URL pública ainda não abriu pelo navegador nesta sessão, apesar de o workflow Pages do commit 586d867 ter concluído com sucesso.


## 9. Reinspeção após correção da quebra — CI 53228235180

A CI 53228235180 terminou com sucesso no commit 85b4c53fb088e1bb64218d00295a4b651f37c805. Artefato: [volume-I-latex-proof](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53228235180/artifacts/18435764441). O PDF principal tem 16 páginas, 468 × 684 pt (6.5 × 9.5 in), todas as fontes incorporadas e Tagged: no; o smoke test PT/EN tem 2 páginas. Os arquivos .bbl e .ind foram gerados.

O PDF foi extraído do artefato e inspecionado em páginas individuais:
- página 1 do capítulo (PDF p. 7): caixa conceitual, quebra e contraste corretos;
- PDF p. 8: mapa do capítulo, setas, rótulos e legenda PT/EN legíveis;
- PDF p. 9: figura de cruzamento, halo branco e dados over/under legíveis; Lema 4.1 agora aparece integralmente na mesma página;
- PDF p. 10: Lema 4.3, demonstração e observação;
- PDF p. 11: Lema 4.5, demonstração e observação;
- PDF p. 12: Proposição 4.7, prova e equações numeradas;
- PDF p. 13: Tabela 4.1, colunas, sombreamento, valores e legenda PT/EN;
- PDF p. 14: estado epistemológico e dependências.

A quebra do Lema 4.1 observada no artefato anterior foi corrigida aumentando a reserva vertical antes de lemas e proposições para 10 linhas-base. No PDF novo, o enunciado não fica dividido entre páginas. A inspeção confirma os oito objetos do inventário com boa legibilidade e consistência tipográfica. O registro figures/alt-text.md foi atualizado para APROVADO na prova PDF CI 53228235180. **Os oito objetos são aprovados como elementos visuais desta prova**, não como aprovação matemática/editorial integral do capítulo.

### Estado da publicação pública

A execução GitHub Pages 53227657065 terminou com success. Seu artefato github-pages (ID 18437285537) foi baixado e o HTML gerado em livro-volume-I/latex-source/index.html foi inspecionado: contém o título da página LaTeX, o identificador de CI 53226831835, a ressalva PDF/UA e a nota de política Springer. Isso verifica o conteúdo construído e publicado pela ação. A abertura HTTP direta da URL pública pelo navegador disponível nesta sessão retornou “URL is not accessible via this tool”; portanto, não alego verificação independente do conteúdo servido ao navegador. A URL pública a conferir manualmente é https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/latex-source/.

### Classificação atualizada

- Objetos visuais 1–8: **APROVADOS na prova PDF 53228235180**.
- Tipografia matemática e ambientes: **compilados e inspecionados**; a CI smoke test confirma os ambientes EN/PT.
- PDF/UA e marcação semântica: **PENDENTES** (Tagged: no).
- Conteúdo matemático do capítulo 4, revisão independente, tradução inglesa, auditoria bibliográfica e liberação editorial: **PENDENTES**.
- Verificação HTTP independente da página pública: **PENDENTE**, embora o workflow Pages tenha concluído com sucesso e o artefato HTML tenha sido inspecionado.
