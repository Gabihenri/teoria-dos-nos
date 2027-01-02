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
| ch04-fig-02-crossing | 4 | Diagrama TikZ | latex/volume-I/chapters/ch04-reidemeister-moves.tex, fig:generic-crossing | Vetor no PDF | fig:generic-crossing | **CORRIGIR** — nova versão implementada; inspeção final pendente |
| ch04-fig-01-chapter-map | 4 | Esquema conceitual TikZ | latex/volume-I/chapters/ch04-reidemeister-moves.tex, fig:chapter-map | Vetor no PDF | fig:chapter-map | **CORRIGIR** — verificar legibilidade, fluxo e espaçamento |
| ch04-tab-01-moves | 4 | Tabela comparativa | latex/volume-I/chapters/ch04-reidemeister-moves.tex, tab:move-comparison | Texto/vetor no PDF | tab:move-comparison | **CORRIGIR** — conferir largura, contraste e legenda |
| ch04-box-01-regular-diagram | 4 | Caixa conceitual | latex/volume-I/chapters/ch04-reidemeister-moves.tex + preamble.tex | Texto/vetor no PDF | Sem número; conceito local | **CORRIGIR** — conferir quebra e contraste |
| ch04-box-02-type-I | 4 | Caixa de lema | preamble.tex + lem:type-I | Texto/vetor no PDF | lem:type-I | **CORRIGIR** — conferir moldura, título e separação da prova |
| ch04-box-03-type-II | 4 | Caixa de lema | preamble.tex + lem:type-II | Texto/vetor no PDF | lem:type-II | **CORRIGIR** — conferir moldura, título e separação da prova |
| ch04-box-04-type-III | 4 | Caixa de lema | preamble.tex + lem:type-III | Texto/vetor no PDF | lem:type-III | **CORRIGIR** — conferir moldura, título e separação da prova |
| ch04-box-05-sequence | 4 | Caixa de proposição | preamble.tex + prop:sequence-preserves-link | Texto/vetor no PDF | prop:sequence-preserves-link | **CORRIGIR** — conferir moldura, título e separação da prova |

**Exclusões explícitas:** os SVGs antigos reidemeister-I.svg, reidemeister-II.svg e reidemeister-III.svg mencionados no registro de alt text não estão incluídos pelo documento mestre nesta prova. Permanecem fora do livro e não são considerados aprovados. Não foram encontrados outros objetos visuais no conteúdo efetivamente incluído pelo main.tex além dos oito itens inventariados acima.

## 4. Inspeção item a item

A inspeção abaixo deve ser concluída após abrir o PDF efetivamente gerado. Nenhum item é aprovado apenas por compilar.

| ID | Matemática | Cruzamentos | Vetor | Contraste | PT/EN + alt | Numeração/ref. | Consistência | Classificação |
|---|---|---|---|---|---|---|---|---|
| ch04-fig-02-crossing | Coerente com a convenção declarada | Halo legível e ramo superior contínuo | Vetor confirmado no PDF | Contraste bom | PT/EN e alt text presentes | Figura 4.2; referência cruzada adicionada depois do artefato | Consistente | CORRIGIR — revalidar referência na próxima prova |
| Sequência conceitual coerente | N/A | Vetor confirmado no PDF | Bom; rótulos legíveis | PT/EN e alt text presentes | Figura 4.1; referência cruzada adicionada depois do artefato | Consistente | CORRIGIR — revalidar referência na próxima prova |
| Dados e variações coerentes com o texto | N/A | Texto/vetor confirmado | Boa leitura; colunas equilibradas | PT/EN e alt text presentes | Tabela 4.1; referência cruzada adicionada depois do artefato | Consistente | CORRIGIR — revalidar referência na próxima prova |
| Definição compatível com o parágrafo | N/A | Vetor/texto confirmado | Bom contraste e quebra | Título PT/EN e alt text presentes | Sem numeração, conforme caixa conceitual | Consistente | CORRIGIR — aguarda recompilação final |
| Enunciado coerente | N/A | Vetor/texto confirmado | Bom contraste | Enunciado bilingue? Não; título e corpo inglês. Alt text PT/EN no inventário | Lema 4.1 | Moldura consistente, mas fragmento ficou separado entre páginas | CORRIGIR — inserir quebra preventiva antes do lema |
| Enunciado coerente | N/A | Vetor/texto confirmado | Bom contraste | Alt text PT/EN no inventário; corpo inglês | Lema 4.3 | Consistente | CORRIGIR — aguarda recompilação final |
| Enunciado coerente | N/A | Vetor/texto confirmado | Bom contraste | Alt text PT/EN no inventário; corpo inglês | Lema 4.5 | Consistente | CORRIGIR — aguarda recompilação final |
| Enunciado coerente | N/A | Vetor/texto confirmado | Bom contraste | Alt text PT/EN no inventário; corpo inglês | Proposição 4.7 | Consistente | CORRIGIR — aguarda recompilação final |

## 5. Correções implementadas nesta revisão

- Cruzamento genérico redesenhado com curvas Bézier, cores sóbrias, halo branco no ramo inferior, seta de orientação, rótulos e sombra discreta.
- Adicionado mapa sequencial do capítulo, com quatro nós e setas.
- Adicionada caixa conceitual para a definição de diagrama regular.
- Lemas e proposição recebem caixas tipográficas discretas.
- Tabela comparativa recebe altura de linha ampliada e sombreamento alternado leve.
- Registro de alt text foi refeito em PT/EN e ligado aos IDs de inventário.

## 6. Limitações e pendências

- As novas figuras e caixas ainda precisam de compilação e inspeção visual item a item antes de serem aprovadas.
- O PDF permanece sem tags semânticas (Tagged: no); alt text no registro e no log não implementa PDF/UA.
- A página pública deve ser aberta e conferida diretamente após o deploy. Não considerar o sucesso do workflow como prova de atualização visual.
- Nenhuma renderização 3D foi adicionada nesta etapa: o capítulo 4 trata de movimentos locais de diagramas, e uma renderização 3D ornamental poderia induzir leitura espacial indevida. Uma figura espacial só será incluída se o argumento exigir uma realização específica.
- O padrão deve ser aplicado aos próximos capítulos apenas depois de validar a amostra 4.

## 7. Decisão desta auditoria

**Estado geral: CORRIGIR / EM INSPEÇÃO.** O redesenho está implementado em fonte, mas nenhum dos oito objetos é liberado para publicação até que a compilação, inspeção do PDF e conferência da página pública estejam concluídas. Se um item falhar na correção matemática ou não puder ser legível no formato impresso, deverá ser substituído, não aprovado por conveniência.



## 8. Resultado da primeira inspeção do artefato CI 53227502955

A execução terminou com sucesso e produziu `volume-I-latex-proof` (16 páginas). O PDF foi aberto em visão geral e em páginas individuais dos oito itens. `pdfinfo` confirmou 16 páginas, tamanho 6.5 × 9.5 in e `Tagged: no`; `pdffonts` confirmou incorporação de todas as fontes listadas. A inspeção visual confirmou o mapa (Figura 4.1), o cruzamento (Figura 4.2), a tabela 4.1, a caixa conceitual, os lemas II e III e a proposição com boa legibilidade. O lema I ficou dividido entre duas páginas, deixando a continuação do enunciado isolada no topo da página seguinte. Isso foi classificado como defeito de composição.

Correção aplicada no preâmbulo: `needspace` e `etoolbox`, com `\\BeforeBeginEnvironment` para reservar espaço antes de lemas e proposições. Também foram adicionadas referências cruzadas explícitas para as duas figuras e para a tabela. Essas correções ocorreram após o artefato 53227502955; portanto, o PDF inspecionado ainda não contém essas últimas mudanças. O estado geral permanece **CORRIGIR** até nova compilação da fonte atual e inspeção da paginação corrigida. A CI bem-sucedida anterior não homologa esta revisão posterior.
