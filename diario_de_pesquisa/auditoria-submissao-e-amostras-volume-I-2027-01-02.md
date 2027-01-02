# Auditoria de submissão e amostras inglesas — Volume I (02/01/2027)

## Escopo

Reconciliação da proposta, checklist, fontes das amostras inglesas dos capítulos 4 e 5, registro de alt text e prova LaTeX. Não se presume requisito de Springer Nature ou AMS que não conste das instruções oficiais identificadas no checklist. Requisitos de série, contrato e produção devem ser confirmados com o editor escolhido.

Estados: **EXISTE** = artefato localizado; **PARCIAL** = rascunho/artefato incompleto; **FALTA** = não localizado; **DECISÃO** = depende do autor; **EDITORA** = depende de instrução/contrato.

## 1. Matriz consolidada de submissão

| Item | Estado | Evidência / encaminhamento |
|---|---|---|
| Proposta em inglês | **EXISTE / PARCIAL** | `proposal-en.md` contém título de trabalho, descrição, público, pré-requisitos, posicionamento, selling points, comparáveis, sumário 1–43 e declaração de disponibilidade pública. Não foi aprovada nem submetida. |
| Título e subtítulo definitivos | **DECISÃO** | Há opções provisórias; o autor precisa aprovar a forma final. |
| Estrutura de 43 capítulos | **EXISTE / PARCIAL** | 43 fontes LaTeX numeradas no mestre; o cap. 5 também usa arquivo auxiliar de tabelas. Existência e compilação não significam maturidade editorial homogênea. |
| Sumário e sinopses | **EXISTE / PARCIAL** | Sumário 1–43 atualizado; decidir papel do cap. 2, condensação do cap. 30 e extensão final. |
| Índice remissivo | **EXISTE / EDITORA** | 250 macros `\\index` nos caps. 1–43; índice gerado no PDF de 217 páginas. Confirmar com editor se permanece e qual estilo final será usado. |
| PDF integral | **EXISTE** | Build 304, artefato 18452063287, 217 páginas, 468 × 684 pt; prova de autor, não PDF final da editora. |
| Referências/citações | **EXISTE / PARCIAL** | Build 289 e 301 sem indefinições; build 301 processou 19 entradas BibTeX com zero warnings. Duas chaves (Rolfsen1976, Adams2004) não foram emitidas; pendências bibliográficas continuam. |
| Overfulls | **PARCIAL** | Build 304: apenas um overfull residual, 0,10214 pt no cap. 30. Capítulos 33 e 34 sem overfull. O excesso de 3,70724 pt do cap. 34 foi eliminado pela quebra forçada após `docs/pesquisa/`. |
| Fontes incorporadas | **EXISTE / VALIDADO** | Etapa de validação de fontes do build 301 passou. |
| PDF/UA | **FALTA** | `Tagged: no`. Registro de alt text e emissão em log não equivalem a estrutura semântica marcada. |
| Figuras e arquivos de produção | **PARCIAL / EDITORA** | Fontes SVG/TikZ existem; formatos finais e especificações dependem do publisher/coleção. Não generalizar orientação Springer para AMS. |
| Legendas e alt text bilíngues | **PARCIAL** | Cap. 4 possui legendas PT/EN e alt text PT/EN. As duas tabelas do cap. 5 receberam `bicaption` e `alttext` nos commits 9aa92d2 e 99532f8; aguardam nova prova/inspeção. |
| Direitos e proveniência | **PARCIAL / FALTA** | Licença do repositório declarada; falta inventário item a item de direitos de terceiros e confirmação de autoria/licença de cada figura. |
| Revisão matemática independente | **FALTA** | CI e verificadores não substituem parecer independente. |
| Revisão bibliográfica | **PARCIAL** | 21 chaves no .bib, 19 processadas; pendências específicas registradas. |
| Copy-editing acadêmico EN | **FALTA** | Traduções 4 e 5 permanecem rascunhos de trabalho. |
| Edição portuguesa complementar | **DECISÃO / PARCIAL** | Definir escopo, calendário e direitos após estabilizar o texto principal. |
| Bio, CV, ORCID, afiliação e contato | **FALTA / DECISÃO** | Não inventar qualificações nem dados; autor deve fornecer e aprovar. |
| Extensão final e cronograma | **FALTA / DECISÃO** | 217 páginas é a prova atual, não estimativa contratual final. Medir após revisão e decisão de escopo. |
| ISBN, DOI, contrato, licença e OA | **EDITORA / DECISÃO** | Não reservar/anunciar identificadores; confirmar publisher, formatos, registrante, contrato, licença e custos. |
| Exclusividade de submissão | **DECISÃO** | Não enviar simultaneamente a publishers concorrentes sem liberação/anuência explícita. |
| Capa, preço e prova tipográfica | **EDITORA** | Seguir contrato e instruções específicas; não presumir requisito universal. |

**Decisão: NÃO SUBMETER.** A proposta existe como rascunho substancial, mas amostras, revisão independente, direitos, dados do autor, escopo e acessibilidade ainda não estão fechados.

## 2. Comparação de builds 289 e 301

| Verificação | Build 289 | Build 301 | Resultado |
|---|---:|---:|---|
| PDF | 217 páginas | 217 páginas | Estável |
| BibTeX | 19; 0 warnings | 19; 0 warnings | Sem regressão |
| Referências/citações indefinidas | Nenhuma | Nenhuma | Mantido |
| Overfulls | 4 | 1 | Melhorou |
| Hyperref warnings | 36 | 15 | Redução de 21 |
| Font warnings | 5 | 5 | Sem melhora |
| PDF/UA | Tagged: no | Tagged: no | Pendente |

Overfulls no build 301:
- Cap. 30: 0,10214 pt, linhas 179–182 — residual mínimo.
- Cap. 33: nenhum — o overfull de 187,4894 pt do build 298 foi eliminado.
- Cap. 34: 3,70724 pt, linhas 6–12 — referência técnica; commit b5050756 acrescentou quebra forçada após `docs/pesquisa/`, aguardando build 304.

Os overfulls de 0,31857 pt no cap. 21 e 1,30823 pt no cap. 41 do build 289 também não aparecem no 301. Os 15 avisos hyperref restantes devem ser corrigidos seletivamente. Os cinco avisos de fonte permanecem, incluindo substituições rsfs; não trocar fonte sem avaliar símbolos e composição.

## 3. Amostra inglesa — capítulo 4

Arquivos: `manuscrito/en/ch04-reidemeister-moves-draft.md`, `latex/volume-I/chapters/ch04-reidemeister-moves.tex`, `ch04-translation-audit.md`.

| Conceito | Forma inglesa estabilizada | Observação |
|---|---|---|
| enlace / tipo de enlace | link / link type | Consistente |
| isotopia ambiente | ambient isotopy | Não reduzir a isotopy quando a categoria importa |
| diagrama regular | regular diagram | Mantém a hipótese de projeção genérica |
| cruzamento | crossing | Ponto duplo da projeção |
| ramo sobrepassante | overpassing branch | Preferível a upper branch |
| ramo subpassante | underpassing branch | Paralelo a overpassing branch |
| isotopia planar | planar isotopy | Não chamar de quarto movimento |
| movimento de tipo I/II/III | type-I/II/III move | Hifenização consistente |
| enlace tame | tame link | Não substituir automaticamente por smooth link |

Correções seguras/preservadas:
- manter a distinção entre equivalência de diagramas e isotopia ambiente;
- separar preservação local da direção global do teorema;
- manter crossing number (de um diagrama) distinto de minimum crossing number;
- preservar ressalvas de que as demonstrações locais esquemáticas não substituem modelos explícitos ou referência precisa.

Figura 4.1, Figura 4.2 e Tabela 4.1 usam `bicaption` PT/EN; o manifesto tem alt text PT/EN. Auditoria visual dedicada no build 301, páginas físicas 32–38: mapa, cruzamento, tabela, caixas e proposição legíveis, sem cortes/colisões observados. Aprovação visual apenas; não certifica matemática, copy-editing ou PDF/UA.

## 4. Amostra inglesa — capítulo 5

Arquivos: `manuscrito/en/ch05-unknot-hopf-link-draft.md`, `latex/volume-I/chapters/ch05-unknot-hopf-link.tex`, `ch05-table-unknot-hopf-unlink.tex`, `ch05-translation-audit.md`.

| Conceito | Forma inglesa estabilizada | Observação |
|---|---|---|
| nó trivial | unknot | Forma dominante |
| enlace de Hopf positivo | positive Hopf link | Preservar qualificação quando sinal importa |
| número de enlaçamento | linking number | Não confundir com crossing number |
| torção do diagrama | writhe | Termo técnico |
| exterior do enlace | link exterior | Distinguir do complemento |
| complemento do enlace | link complement | O texto explica a relação com o exterior |
| grupo fundamental | fundamental group | Manter apresentação explícita |
| Alexander multivariável | multivariable Alexander polynomial/invariant | Declarar convenção |
| polinômio de Jones | Jones polynomial | Declarar variável e normalização |
| matriz de Seifert | Seifert matrix | Manter convenção declarada |
| colchete de Kauffman | Kauffman bracket | Distinguir do Jones normalizado |

Ressalvas que devem permanecer:
- (Delta_H(x,y)doteq 1) depende da convenção multivariável declarada; não substituir por outra normalização sem derivação.
- Valores Jones dependem de (q=A^{-4}), normalização e orientação do fecho positivo.
- Minimalidade de crossing number depende da invariância do linking number e da fórmula diagramática, não da figura.
- SVG Hopf permanece esquemático e não certifica sinais.
- O cálculo computacional é para fechos de tranças codificados, não parser geral de diagramas.
- Rolfsen e Adams ainda requerem edição/imprint completos; não inventar páginas/DOI.

Correção editorial segura:
- commit 9aa92d2 converteu as legendas das duas tabelas em `\\bicaption{PT}{EN}` e acrescentou `\\alttext`;
- commit 99532f8 registrou as duas tabelas no manifesto bilíngue.
Essas alterações não mudam valores matemáticos. Build 301 antecede a alteração; builds 303/304 devem validar composição e inspeção.

A amostra LaTeX contém as tabelas, mas não insere o SVG Hopf como figura de produção. A menção no rascunho Markdown não equivale à presença no PDF. TN-V-010 e TN-V-011 continuam sob gate visual/matemático separado.

## 5. Auditoria visual dedicada

**Capítulo 4 — build 301, páginas físicas 32–38:** mapa, cruzamento, tabela e caixas inspecionados; legendas PT/EN e objetos legíveis. Sem cortes ou colisões observados. Estado: aprovado visualmente nesta prova para os objetos presentes.

**Capítulo 5 — build 304, páginas físicas 39–44:** abertura, equações, legendas PT/EN, duas tabelas e continuidade textual reinspecionadas. As tabelas estão completas, legíveis e sem cortes/colisões observados. Alt text PT/EN está registrado e aparece no log. A aprovação é visual, não matemática nem PDF/UA.

## 6. Página pública e próximos gates

Pages 5225 concluiu para o commit 84754e0e e Pages 5227 concluiu para 6c1636c5. Esses artefatos antecedem as últimas atualizações da proposta, checklist, tabelas e alt text. Pages 5233/5234 precisam confirmar a versão mais recente. A inspeção do artefato gerado não substitui abertura direta da URL pública; a verificação HTTP direta ainda não foi possível nesta sessão.

Próximos passos:
1. conferir build 304: overfull cap. 34, legendas/alt text do cap. 5 e logs;
2. reinspecionar visualmente as páginas alteradas do cap. 5 e o parágrafo do cap. 34;
3. atualizar checklist, inventário e página pública com evidência real;
4. fechar bibliografia, revisão matemática, copy-editing e direitos;
5. decidir título, escopo, papel do cap. 2, condensação do cap. 30, bio/CV/ORCID e cronograma;
6. definir solução verificável de PDF/UA;
7. consultar instruções específicas do publisher escolhido, sem transferir requisitos Springer para AMS ou vice-versa.

**Wh(C15) e a identificação topológica da colagem geométrica original permanecem em aberto.** Esta auditoria não libera o Volume I para submissão.


## Addendum de validação — build 304 (02/01/2027)

- Run `53266069306`, sucesso; commit `b50507567e3ba3f40d3fea8feb2d1919fb3d9dc5`; artefato `18452063287`.
- PDF 217 páginas; `Tagged: no`; 19 entradas BibTeX; `warning$ -- 0`; nenhuma referência/citação indefinida.
- Overfulls: somente 0,10214 pt no capítulo 30. Capítulos 33 e 34 sem overfull. O overfull 3,70724 pt do capítulo 34 foi eliminado pela quebra forçada. A referência agora se distribui por duas linhas, conforme inspeção visual da página física 161.
- Hyperref warnings: 15 (eram 36 no build 289); font warnings: 5 (inalterados).
- Inspeção visual dedicada: páginas físicas 39–44 do capítulo 5 reinspecionadas após legendas bilíngues e alt text; tabelas completas e legíveis, sem cortes ou colisões observados. Páginas do índice 215–217 reinspecionadas: duas colunas legíveis, hierarquia preservada, sem sobreposição/corte. Página física 161 do capítulo 34 reinspecionada: caminho técnico que antes transbordava agora quebra em duas linhas sem ultrapassar a mancha.
- PDF/UA continua pendente. A prova visual não equivale a revisão matemática ou bibliográfica independente.


## Verificação da publicação Pages 5253 — 02/01/2027

Pages 5253 (run `53266772400`) concluiu com sucesso no commit `a197b3965e289edd070ec84015af934cba0c2168`; artefato `18452507852`. O artefato foi extraído e inspecionado. As páginas `livro-volume-I/index.html`, `proposal-en/index.html`, `submission-checklist/index.html` e `submission-and-sample-audit/index.html` existem. O HTML contém 43 fontes de capítulo, 250 macros, build 304, decisão **NÃO SUBMETER**, e indicação explícita de PDF/UA pendente. As notas antigas sobre a integração do capítulo 5 aparecem identificadas como snapshots históricos superados pelo build 304. A URL pública foi tentada por acesso HTTP direto, mas continua inacessível pela ferramenta; portanto, a verificação é do artefato Pages gerado, não uma confirmação de resposta HTTP do site publicado.


## Nova rodada tipográfica — auditoria dos avisos hyperref (02/01/2027)

O log do build 304 contém 15 avisos `Package hyperref Warning: Token not allowed in a PDF string`. A leitura por capítulo/linha identificou seis pontos de origem:

| Arquivo | Linha no fonte | Padrão do aviso | Ação aplicada |
|---|---:|---|---|
| `ch06-invariant-limits.tex` | 12 | dois avisos de math shift no título da seção com (P(-3,5,7)) | título da seção protegido com `\\texorpdfstring`; a macro de índice foi preservada |
| `ch24-real-cyclotomic-subfield-c7.tex` | 1 | um aviso de subscript no título do capítulo | **não alterado nesta rodada**: já contém `\\texorpdfstring`; requer investigação isolada para não mascarar a causa |
| `ch25-cyclotomic-unit-independence-c7.tex` | 72 | três avisos: math shift/subscript/math shift | título da seção protegido com string simples “Wh(C7)” |
| `ch30-integral-c15-gluing-synthesis.tex` | 1 | três avisos: math shift/subscript/math shift | título do capítulo protegido com string simples “C15” |
| `ch31-arithmetic-multiplier-orbits-odd-orders.tex` | 4 | três avisos: math shift/subscript/math shift | título da seção protegido com string simples “C15” |
| `ch36-integral-unit-lattices.tex` | 180 | três avisos: math shift/subscript/math shift | título da seção protegido com string simples “C7”; índice preservado |

Commits aplicados: `2829863d` (cap. 6), `015f8a34` (cap. 25), `31b68033` (cap. 30), `f38f3b1a` (cap. 31) e `7f9a270e` (cap. 36). Nenhuma fórmula, hipótese, prova ou valor matemático foi alterado; apenas as strings usadas nos favoritos PDF. O capítulo 24 foi deliberadamente deixado intacto até diagnóstico da origem do aviso.

Builds LaTeX 306–309 foram disparados automaticamente pelos commits; alguns ficaram concorrentes/em fila. Não declarar redução dos avisos até inspecionar um build concluído que contenha o conjunto completo de alterações. A contagem de 15 é a linha de base do build 304. Os avisos de fonte (cinco no resumo de auditoria) permanecem uma frente separada e não devem ser “corrigidos” trocando a fonte sem teste de símbolos e composição.


### Diagnóstico complementar do capítulo 24

A inspeção do título do capítulo 24 mostrou que o segundo argumento de `\\texorpdfstring` continha o caractere de sublinhado em `Q(zeta_7)`. Esse caractere era interpretado como token de subscrito na cadeia do marcador. Foi substituído por `Q(zeta 7)` no commit `58168fce`, sem alterar o título impresso nem a matemática. Build 310 foi disparado para testar o conjunto completo. Ainda não há resultado de compilação que permita declarar os 15 avisos resolvidos.


### Incidente de compilação — build 309 e correção (02/01/2027)

O build 309 (run `53267268688`, commit `7f9a270e`) falhou na compilação do capítulo 6. O log apontou `Runaway argument` em `ch06-invariant-limits.tex`, linha 12: a proteção `\\texorpdfstring` da seção ficou sem a chave final que fecha o argumento de `\\section` após o `\\index`. O erro foi introduzido na alteração tipográfica do capítulo 6, não na matemática. Corrigido no commit `2531c960`, acrescentando a chave de fechamento; a linha de fonte agora fecha explicitamente seção e entrada de índice. O build 310 foi iniciado antes dessa correção e não deve ser usado para validar o commit 2531c960. O próximo build (311) deve ser a primeira validação dessa correção. Não se contam como resolvidos os avisos hyperref até haver compilação bem-sucedida.


## Addendum — build 311 e inspeção visual (02/01/2027)

- Build 311: run `53267413962`, sucesso; commit `2531c960d771fffca3f34e28e47018f0d7995691`; artefato `18453815955`.
- PDF 217 páginas, 468 × 684 pt; `Tagged: no`.
- Avisos `hyperref`: **0**, contra 15 no build 304.
- Overfulls: um, 0,10214 pt no capítulo 30, linhas 179–182.
- Avisos de fontes: cinco, sem alteração.
- Verificação final de referências/citações: etapa CI passou; o log final não contém referências ou citações indefinidas. Avisos transitórios de primeira passagem não foram tratados como falha final.
- Inspeção visual dedicada: páginas físicas 45 (cap. 6), 115 (cap. 24), 119 (cap. 25), 143 (cap. 30), 149 (cap. 31), 173 (cap. 36) e 215–217 (índice). Títulos e fórmulas mantêm leitura correta; índice em duas colunas, sem cortes ou colisões observados.
- PDF/UA permanece pendente; não há marcação semântica.

### Continuidade AH.854 — ledger geométrico global

A leitura dos artefatos AH.854, AH.886 e do verificador identificou que o ledger global anterior imprimia contatos por rótulo de incidência, mas não materializava uma classe de ponto geométrico com proveniência completa. Foi ampliado o diagnóstico `verificadores/tn_v_008_interstrand_global_event_ledger.py` no commit `8173cb0d`: cada contato agora retém as coordenadas polinomiais do extremo, o par de fios, os índices dos segmentos e o rótulo (A_on_CD, B_on_CD, C_on_AB ou D_on_AB). Dentro de cada raiz algébrica global, as incidências são deduplicadas por igualdade algébrica exata das duas coordenadas; o log imprime `CONTACT_POINT_CLASS` com todas as incidências que representam o mesmo ponto.

Esta alteração é somente diagnóstica. Não modifica o verificador original AH.854, não altera suas asserções e não homologa a etapa. O workflow `AH.854 Global Algebraic Event Ledger (diagnostic)` foi disparado pelo commit; a saída precisa ser auditada para reconciliar, ocorrência a ocorrência, os 12 contatos e as 16 mudanças. Até lá, a correspondência permanece incompleta.

Classificação preservada:
- **Demonstrado em escopo separado:** AH.886 certifica um cruzamento geométrico projetado por par de fios em cada célula aberta e quatro pontos de evento deduplicados (AC=2, BC=2), com preservação nas células adjacentes.
- **Verificado computacionalmente no ledger original AH.854:** 394 pares de segmentos, 214 raízes algébricas, 692 verificações de células adjacentes, 14 incidências extremo-segmento e 16 mudanças locais de indicador; esse resultado foi diagnóstico, não homologação.
- **Condicional:** interpretar o filme como isotopia requer compatibilidade de alturas over/under, ausência de colisões espaciais e extensão ambiente; os certificados existentes não cobrem automaticamente todos esses requisitos em cada instante.
- **Em aberto:** identidade global dos 12 contatos e sua correspondência exata com as 16 transições; explicação geométrica/topológica completa de cada evento; homologação AH.854; identificação da colagem original C15 e `Wh(C15)`.

Não se substituem 12 por 4 nem 16 por outra contagem: AH.886 e AH.854 contam objetos diferentes e têm escopos distintos.
