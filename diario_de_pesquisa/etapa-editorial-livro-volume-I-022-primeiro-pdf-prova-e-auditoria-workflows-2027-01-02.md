# Etapa editorial 022 — primeiro PDF de prova e auditoria dos workflows

**Data:** 02/01/2027 (UTC; registros de execução em UTC)  
**Frente:** Livro — Volume I de Teoria dos Nós  
**Escopo:** estabilização da compilação LaTeX, inspeção do primeiro PDF de prova e reforço do verificador AH.885. Nenhuma etapa científica foi homologada aqui.

## 1. Compilação e artefato de prova

A CI `53226147676` (run 28, commit `1a7326554c09a846368e98b7b54ac0e63dd6b947`) terminou com sucesso. O job compilou o documento mestre, executou o smoke test de ambientes matemáticos, verificou PDF/fontes, confirmou os arquivos BibTeX e MakeIndex e publicou o artefato `volume-I-latex-proof` (ID `18436600873`).

O PDF extraído do artefato foi inspecionado:
- 16 páginas, tamanho 6.5 × 9.5 in (468 × 684 pt).
- PDF 1.7, 186.349 bytes.
- Fontes serifadas e matemáticas incorporadas; todos os registros de `pdffonts` têm `emb=yes`.
- Sumário, cabeçalhos, numeração do capítulo 4, equações (4.1)–(4.3), tabela bilíngue, bibliografia e índice remissivo presentes.
- Inspeção visual do contato de páginas e das páginas com figura e tabela: sem corte ou sobreposição evidente; a figura do cruzamento e a tabela cabem na mancha.
- O PDF informa `Tagged: no`. O registro de alt text é emitido no log, mas ainda não equivale a marcação semântica PDF/UA.

Artefato: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53226147676/artifacts/18436600873

Este é um PDF de prova de autor, não o livro integral nem uma versão aprovada para submissão. O capítulo 4 continua tradução inglesa de trabalho.

## 2. Correções descobertas durante a validação

1. A primeira CI `53225929742` compilou o capítulo e gerou PDF de 16 páginas, mas a validação falhou porque o AWK lia a coluna errada de `pdffonts`. Como nomes de tipo como `Type 1` ocupam dois campos, a coluna de embedding é identificada de forma robusta por `$(NF-4)`. O log da execução mostrou que todas as fontes estavam de fato incorporadas.
2. A CI `53226212173` falhou ao encontrar declarações duplicadas de ambientes portugueses: os ambientes já existiam no preâmbulo e haviam sido redeclarados no pacote `edutnbook.sty`. Corrigido: declarações e estilos semânticos permanecem no preâmbulo; o pacote .sty contém apenas macros editoriais.
3. O smoke test foi ajustado para usar `root_file: latex/volume-I/tests/math-environments-smoke.tex` com `work_in_root_file_dir: true`, alinhado à estratégia do documento mestre, para que os artefatos sejam localizados pelo caminho esperado.
4. A estratégia final de diretório usa `root_file: latex/volume-I/main.tex` e `work_in_root_file_dir: true`. O primeiro log antigo mostrou que a execução inicial não tinha nem `working_directory` nem `work_in_root_file_dir`; a ação v3 suporta ambos, portanto a hipótese anterior de input não suportado foi corrigida.

No preâmbulo, os ambientes portugueses agora têm estilos semânticos correspondentes: teorema/lema/proposição/corolário em estilo plain; definição/exemplo em definition; observação em remark. A sequência portuguesa tem contador próprio por capítulo, adequado à edição complementar em português.

## 3. Estado das execuções LaTeX posteriores

- CI `53226147676`: sucesso e artefato inspecionado (fonte do primeiro PDF de prova).
- CI `53226193311`: falhou na compilação do documento mestre devido à duplicação de ambientes, agora removida.
- CI `53226212173`: falhou pelo mesmo problema de duplicação, agora corrigido.
- CI `53226441201` e `53226457543`: execuções posteriores ainda em andamento no momento deste registro; a segunda contém o caminho atualizado do smoke test e a remoção das declarações duplicadas.

Não se deve afirmar que as alterações mais recentes do preâmbulo já passaram em CI até que uma dessas execuções posteriores termine com sucesso e seu artefato seja verificado.

## 4. AH.885 — teste de simplicidade das seis realizações

Foi acrescentada ao verificador `verificadores/tn_v_008_explicit_arc_isotopy.py` a rotina `assert_simple_arc`, que verifica:
- ausência de arestas nulas;
- encontros apenas no vértice compartilhado entre arestas adjacentes;
- ausência de retrocesso/overlap entre arestas colineares adjacentes;
- ausência de auto-interseções ou toques entre arestas não adjacentes.

A primeira execução desse novo teste, CI `53225981133`, falhou em um falso positivo: o auxiliar `seg_hit` classificava qualquer par de segmentos colineares como `collinear`, mesmo quando eram separados. O log identificou o par (5,7) no arco A do painel before. O teste foi corrigido para projetar os segmentos sobre uma coordenada não constante e distinguir separação estrita de toque/overlap. A correção está no commit `988d1b5e6fd6602ce88700d0e5d1e46176dbbf3d`.

A CI `53226088409` está em andamento no momento do registro. Até seu resultado, a nova auditoria de simplicidade não está confirmada. AH.885 permanece **não homologada**. O sucesso anterior da CI `53221237481` (69 triângulos e seis lentes) permanece uma verificação computacional anterior, não substitui esta auditoria nem a extensão ambiente 3D.

## 5. Publicação e limites

A execução Pages `53226212137` terminou com sucesso, e uma execução posterior `53226457536` está em andamento. A URL pública foi novamente solicitada à ferramenta de navegação e não ficou acessível; portanto, o workflow de publicação não é tratado como verificação visual da página pública.

## 6. Pendências objetivas

1. Confirmar CI LaTeX posterior às correções e inspecionar seu artefato, incluindo o PDF do smoke test.
2. Resolver a marcação semântica e a acessibilidade PDF/UA; alt text no log não basta.
3. Revisar matematicamente e linguisticamente o Capítulo 4; a prova tipográfica não equivale a revisão científica.
4. Converter capítulos 1–3 e 5–34; capítulos 35–43 ainda não existem.
5. Concluir auditoria AH.885 e verificar sua ligação com AH.858, sem extrapolar o resultado local.
6. Confirmar diretamente a página pública após a publicação.

A classe `book`, as fontes, a mancha e a entrelinha seguem escolhas provisórias de autor. A submissão Springer/AMS não ocorreu. A identificação da colagem original C15 e a classe em `Wh(C_{15})) continuam em aberto.


## Aditamento — resultado da CI com estilos PT/EN corrigidos (02/01/2027)

A CI 53226441201 (run 32, commit cb190a3ec55a996215ca5f74627942806299a5de) terminou com sucesso: documento mestre, smoke test de ambientes matemáticos, validação de fontes, .bbl, .ind e upload do artefato. O artefato 18436442438 foi baixado; o PDF principal tem 16 páginas, formato 6.5 × 9.5 in, todas as fontes incorporadas e Tagged: no. A compilação e o smoke test confirmam o preâmbulo com estilos semânticos PT/EN corrigidos. O ZIP não incluiu o PDF do smoke test porque o caminho de saída do segundo build não era o caminho de upload esperado.

A CI 53226457543 passou no documento mestre, mas falhou no smoke test: ao usar work_in_root_file_dir: true, a ação mudou para a pasta tests/, onde input{preamble} não encontra o arquivo pai. O log confirmou esse caminho. A configuração do smoke test foi revertida para o mecanismo documentado working_directory: latex/volume-I, com root_file: tests/math-environments-smoke.tex, que já havia compilado com sucesso na CI 53226441201. O log dessa execução mostra que o PDF do smoke test é escrito no diretório de trabalho (latex/volume-I/math-environments-smoke.pdf), não em tests/. Corrigi o caminho de validação/upload para esse local e acrescentei test -s do PDF do smoke test no commit df3174f3b41b983e22a4b57ac84ce369e57c9b70. A CI 53226753380 foi enfileirada para testar essa correção.

A auditoria de AH.885 permanece aberta. A CI 53226088409 (run 14) continua em execução no momento deste aditamento; não inferir sucesso ou falha a partir da demora. A correção do falso positivo de colinearidade está no commit 988d1b5e6fd6602ce88700d0e5d1e46176dbbf3.


## Aditamento final — CI LaTeX e smoke test com artefatos completos (02/01/2027)

A CI 53226753380 (run 36, commit df3174f3b41b983e22a4b57ac84ce369e57c9b70) terminou com sucesso. Documento mestre e smoke test PT/EN compilaram; o gate validou PDF não vazio, fontes incorporadas, .bbl, .ind e PDF do smoke test. O artefato 18436806711 foi baixado e conferido: main.pdf com 16 páginas, formato 6.5 × 9.5 in, fontes incorporadas; math-environments-smoke.pdf com 2 páginas. O PDF principal foi inspecionado visualmente, incluindo a tabela e equações (4.1)–(4.3); o smoke test confirma ambientes teoremáticos PT/EN, estilos tipográficos e frações/align. Ambos seguem sem marcação semântica PDF/UA (Tagged: no), que permanece pendente.

A CI 53226088409 também terminou com sucesso e confirmou os seis arcos simples, seis lentes e 69 triângulos. A auditoria de orientação resolveu a ressalva: quatro aplicações PL são reversoras e duas preservadoras, mas cada aplicação tem sinal uniforme em todos os triângulos e é homeomorfismo. Com as dependências espaciais AH.858/AH.882, AH.7.885 foi homologada. O relatório próprio foi criado em etapa-583cz3ah7-885-tn-v-008-isotopia-pl-arcos-explicita-2027-01-02.md.


## Estado final de publicação e homologação — 02/01/2027

AH.7.885 está homologada pela CI 53226088409; relatório e índice foram atualizados. O workflow GitHub Pages 53227076375 concluiu com sucesso após a inclusão do registro AH.7.885. A URL pública foi novamente aberta para inspeção, mas permaneceu inacessível pelo navegador desta sessão; portanto, registra-se deploy bem-sucedido, sem afirmar verificação visual independente do conteúdo servido. A prioridade editorial LaTeX tem CI final 53226753380 aprovada e artefato 18436806711 inspecionado. A única pendência técnica de acessibilidade é PDF/UA/estrutura semântica; a revisão científica/linguística e a conversão dos capítulos restantes seguem em aberto.


## Fechamento da prova tipográfica e visual — CI 53228235180 (02/01/2027)

A execução 53228235180 passou no commit 85b4c53fb088e1bb64218d00295a4b651f37c805. Artefato 18435764441: PDF principal de 16 páginas (468 × 684 pt; 6.5 × 9.5 in), smoke test EN/PT de 2 páginas, logs e registro de alt text. O gate verificou fontes incorporadas, .bbl, .ind e ambos os PDFs. pdfinfo registra Tagged: no; PDF/UA continua pendente.

A inspeção visual do PDF identificou e resolveu a quebra do Lema 4.1: o preâmbulo agora reserva 10 linhas-base antes de lemas e proposições. O novo PDF foi aberto e as oito peças visuais (duas figuras TikZ, uma tabela, uma caixa conceitual, três caixas de lema e uma caixa de proposição) foram inspecionadas em páginas individuais. A figura do cruzamento mantém ramo superior contínuo, halo branco no ramo inferior, orientação e legenda PT/EN; o mapa e a tabela são legíveis; as caixas estão visualmente consistentes; o Lema 4.1 não fica mais fragmentado. O manifesto de alt text foi atualizado. A auditoria visual aprova os objetos apenas como elementos visuais da prova PDF, não como validação matemática ou liberação editorial do capítulo. Ver diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md.

O teste separado de ambientes compilou theorem, lemma, definition, proposition, corollary, example, observation, remark e proof, além de teorema, lema, definição, proposição, corolário, exemplo, observação e demonstração em português. As expressões testadas exibem itálico matemático, frações empilhadas, congruência, pertinência, inteiros, teto e alinhamento em align. A inspeção confirma a tipografia matemática clássica solicitada. A fonte usa newtxtext/newtxmath, amsmath/amsthm e classe padrão book.

A publicação GitHub Pages 53227657065 terminou com success. O artefato github-pages 18437285537 foi baixado; o HTML em livro-volume-I/latex-source/index.html contém o título da página, o CI 53226831835, a ressalva PDF/UA e a política Springer. A tentativa de abrir a URL pública diretamente pelo navegador desta sessão retornou que a URL não é acessível pela ferramenta. Portanto, o build/deploy e o HTML do artefato foram verificados, mas não se declara confirmação HTTP independente do conteúdo servido. URL pública: https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/latex-source/.

## Estado final desta etapa editorial

- Estrutura LaTeX mestre e capítulo 4 convertidos: existe e compila.
- PDF de prova: gerado, fontes incorporadas, sumário, referências e índice presentes.
- Ambientes matemáticos EN/PT e smoke test: compilados e inspecionados.
- Objetos visuais do capítulo 4: inspeção PDF concluída e classificados APROVADOS como visuais.
- PDF/UA/tagging semântico: pendente.
- Capítulo 4: tradução inglesa de trabalho, revisão matemática, bibliográfica e linguística independente ainda pendentes.
- Capítulos 1–3 e 5–34: conversão/revisão pendentes; capítulos 35–43 ainda sem fonte.
- Referências BibTeX: somente três referências com metadados já auditados; expansão depende de auditoria bibliográfica.
- Decisões do autor/editora: título definitivo, idioma/edições, classe e layout finais, formato de corte, margens, entrelinha, estilo bibliográfico, fluxo PDF/UA e declaração de assistência de IA segundo política da editora.
- Nenhuma submissão editorial foi feita.

A frente AH continua independente. AH.885 está homologada após auditoria geométrica e CI 53226088409; isso não resolve AH.854 nem os problemas independentes C15/Wh(C15).
