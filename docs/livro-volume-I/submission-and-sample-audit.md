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
| PDF integral | **EXISTE** | Build 301, artefato 18452381922, 217 páginas, 468 × 684 pt; prova de autor, não PDF final da editora. |
| Referências/citações | **EXISTE / PARCIAL** | Build 289 e 301 sem indefinições; build 301 processou 19 entradas BibTeX com zero warnings. Duas chaves (Rolfsen1976, Adams2004) não foram emitidas; pendências bibliográficas continuam. |
| Overfulls | **PARCIAL** | Build 301: 0,10214 pt no cap. 30; nenhum no cap. 33; 3,70724 pt no cap. 34. A correção posterior no cap. 34 aguarda build 304. |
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
| Overfulls | 4 | 2 | Melhorou |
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

**Capítulo 5 — build 301, páginas físicas 39–44:** abertura, equações, duas tabelas e continuidade textual inspecionadas. Tabelas legíveis e sem cortes/colisões observados. Porém, o build 301 antecede as legendas bilíngues e alt text novos; a versão alterada aguarda nova prova e inspeção. A aprovação anterior não se transfere automaticamente.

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


## Addendum — build 304 e reinspeção visual (02/01/2027)

Build 304 (run `53266069306`, artefato `18452063287`) concluiu com sucesso. O PDF tem 217 páginas, 19 entradas BibTeX processadas, zero warnings BibTeX e nenhuma referência/citação indefinida. Restou apenas um overfull de 0,10214 pt no capítulo 30; capítulos 33 e 34 não têm overfull. O excesso de 3,70724 pt do capítulo 34 foi eliminado. Hyperref warnings caíram de 36 no build 289 para 15; cinco avisos de fonte permanecem. `Tagged: no` — PDF/UA continua pendente.

A inspeção visual dedicada do capítulo 5 foi repetida nas páginas físicas 39–44: as duas tabelas têm legendas PT/EN, permanecem legíveis e completas, sem cortes ou colisões observados; alt text bilíngue consta do manifesto e do log. O índice, páginas físicas 215–217, foi reinspecionado e continua legível. O parágrafo de origem do capítulo 34, página física 161, agora quebra o caminho técnico em duas linhas sem transbordamento.

O resultado não libera o livro para submissão: revisão matemática independente, bibliografia, copy-editing, direitos, dados do autor e decisão de escopo continuam pendentes. `Wh(C15)` permanece em aberto.


## Verificação da publicação Pages 5253 — 02/01/2027

Pages 5253 (run `53266772400`) concluiu com sucesso no commit `a197b3965e289edd070ec84015af934cba0c2168`; artefato `18452507852`. O artefato foi extraído e inspecionado. As páginas `livro-volume-I/index.html`, `proposal-en/index.html`, `submission-checklist/index.html` e `submission-and-sample-audit/index.html` existem. O HTML contém 43 fontes de capítulo, 250 macros, build 304, decisão **NÃO SUBMETER**, e indicação explícita de PDF/UA pendente. As notas antigas sobre a integração do capítulo 5 aparecem identificadas como snapshots históricos superados pelo build 304. A URL pública foi tentada por acesso HTTP direto, mas continua inacessível pela ferramenta; portanto, a verificação é do artefato Pages gerado, não uma confirmação de resposta HTTP do site publicado.
