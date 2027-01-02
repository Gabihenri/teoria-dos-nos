# Inventário de recursos visuais — Volume I

## 1. Arquivos vetoriais existentes

| ID | Arquivo | Dimensões / viewBox | Conteúdo | Estado editorial |
|---|---|---|---|---|
| TN-V-001 | diagramas/reidemeister-moves.svg | 1200×430 | Os três movimentos de Reidemeister I, II e III em painéis esquemáticos. | Vetorial existente; revisão topológica, legibilidade e legenda editorial pendentes. |
| TN-V-002 | diagramas/unknot-reidemeister-I.svg | 1200×480 | Arco orientado sem torção e arco com uma torção RI; sobrepassagem contínua e subpassagem interrompida. | Correção de primeira passagem no commit seguinte; permanece CORRIGIR até inspeção visual do PDF/site e revisão independente da realização. |
| TN-V-003 | diagramas/hopf-link.svg | 1200×540 | Duas componentes circulares orientadas; cruzamento superior com K₁ sobre K₂ e inferior com K₂ sobre K₁. | Correção de primeira passagem; convenção de sinais e linking number devem ser conferidos independentemente; permanece CORRIGIR até inspeção renderizada. |
| TN-V-004 | diagramas/hopf-group-comparison.svg | 1100×440 | Comparação esquemática de π₁ do complemento de Hopf e unlink de duas componentes. | Vetorial existente; revisar representação visual dos complementos e rótulos algébricos. |
| TN-V-005 | figuras/base-meridiana-esfera-puncturada.svg | 900×720 | Esquema próprio de base meridiana na esfera com quatro punctures. | Vetorial técnico; pertence ao acervo de pesquisa avançada. Inclusão no Volume I não decidida. |
| TN-V-006 | diagramas/reidemeister-I.svg | 1200×520 | Arco simples e arco com laço; um único autocruzamento transversal. Sobrepassante contínuo, lacuna estreita somente no subpassante e seta na extremidade verdadeira. | Corrigido após conferência direta do autor: identificada desconexão visual no desenho anterior; novo SVG com IDs semânticos e testes de continuidade/cruzamento; CI editorial 53176381903 aprovada; Pages 53176381893 aprovada; exportação PDF/EPS validada no artefato 18415763112; inspeção HTTP direta da URL pública indisponível nesta sessão. |
| TN-V-007 | diagramas/reidemeister-II.svg | 1400×620 | Dois arcos orientados da esquerda para a direita; estado sem cruzamentos e estado com dois cruzamentos transversais, ramo horizontal sobre nos dois pontos. | Correção visual: rótulo Before sem sobreposição e setas dos extremos direitos separadas; quatro extremos, dois cruzamentos e sinais opostos preservados; CI e Pages aprovadas; correção visual confirmada diretamente pelo autor no site público; PDF/EPS exportados no artefato 53168250141; auditoria derivada dos caminhos SVG; CI 53177875871 aprovada; PDF/EPS regenerados no artefato 18417290112. |
| TN-V-008 | diagramas/reidemeister-III.svg | 1500×700 | Três ramos A, B, C com altura espacial constante A>B>C; cada par cruza uma vez nos dois estados, com lacunas nos ramos subpassantes. | SVG dedicado de trabalho; ordem total de altura explicitada; ponto triplo restrito à projeção intermediária; pontas de seta separadas nos dois painéis sem alterar os cruzamentos; CI 53167613237 e Pages 53167613462 aprovadas; PDF/EPS exportados no artefato 53168250141; inspeção visual pública pós-correção ainda pendente; auditoria geométrica preliminar registrada. | 
| TN-V-009 | diagramas/reidemeister-I-mirror.svg | 1200×520 | Variante espelhada de RI, com um único autocruzamento transversal e sinal oposto ao de TN-V-006. | Novo SVG; reflexão geométrica verificada em CI junto com TN-V-006; CI editorial 53176381903 aprovada; exportação PDF/EPS incluída no artefato 18415763112; Pages 53176381893 aprovada; revisão independente pendente. |

Não foram localizados PNG, TIFF, EPS ou PDF de produção entre os arquivos de imagem do repositório. Os SVGs são fontes vetoriais editáveis, mas ainda não estão no formato final exigido pela orientação Springer consultada.

## 2. Diagramas necessários — além dos existentes

| Recurso | Situação | Próxima ação |
|---|---|---|
| Reidemeister I | Novo SVG dedicado diagramas/reidemeister-I.svg | Conferir a realização espacial, os dois sinais possíveis de curl e a isotopia relativa à fronteira; criar caption/alt EN/PT finais. |
| Reidemeister II | SVG dedicado diagramas/reidemeister-II.svg | Auditar a realização espacial, verificar os sinais opostos sob convenção explícita e preparar exportação de produção. |
| Reidemeister III | SVG dedicado diagramas/reidemeister-III.svg | Conferir coordenadas dos três cruzamentos em ambos os estados, a ordem A>B>C e a interpretação do ponto triplo apenas na projeção intermediária. |
| Nó trivial | Existe | Criar sequência visual mais clara entre diagrama com torção e diagrama mínimo, mantendo a informação de cruzamento. |
| Enlace de Hopf | Existe | Verificar orientação de componentes, sinais dos cruzamentos e linking number; criar versões com componentes identificadas K₁/K₂. |
| Trevo T(2,3) | Não localizado como arquivo vetorial dedicado | Criar diagrama orientado, com cruzamentos numerados e convenção explícita. |
| Fecho da trança σ₁³ | Não localizado como arquivo vetorial dedicado | Criar esquema da trança e do fecho com rastreamento das componentes. |
| Diagrama de Seifert do trevo | Não localizado como arquivo vetorial editorial | Criar diagrama de círculos de Seifert e bandas, sem confundir o modelo abstrato com embedding espacial. |
| Matriz/superfície de Seifert | Conteúdo algébrico existe no texto | Preparar figura explicativa da base e dos deslocamentos, se útil. |
| Diagrama de Wirtinger | Não localizado como arquivo vetorial dedicado | Criar diagrama com arcos, cruzamentos e geradores claramente rotulados. |
| Cálculo de Fox | Não localizado como figura | Preferir equações editáveis e fluxograma opcional, não imagem de fórmulas. |
| Cirurgias de Dehn e inclinações | Não localizado como figura editorial | Criar esquema do toro de fronteira, meridiano, longitude e inclinação primitiva. |
| Espaços lens / CW | Não localizado como figura editorial | Avaliar esquema celular/recobrimento universal com legenda precisa. |
| Complexos de cadeia e torção | Não localizado como figura editorial | Preferir diagramas comutativos e tabelas editáveis; validar todos os mapas. |
| Quadrado de Milnor | Existe no texto como diagrama matemático | Recriar em vetor/LaTeX ou manter como equação/array editável. |
| C15 | Há figura técnica de base meridiana e muitos dados no capítulo 30 | Selecionar apenas figuras cuja interpretação topológica esteja demonstrada; não ilustrar como resolvida a identificação C15. |

## 3. Tabelas e equações

- Há tabelas Markdown incorporadas aos capítulos, mas não existe um manifesto consolidado de tabelas.
- Há muitas equações em display math nos arquivos Markdown; a numeração editorial uniforme por capítulo não está implementada.
- As tabelas devem permanecer editáveis no manuscrito, não exportadas como imagens.
- As fórmulas devem permanecer como matemática LaTeX editável, não como capturas de tela.
- Criar um inventário de todas as tabelas/equações somente após a seleção e consolidação dos capítulos 1–43.

## 4. Padrão editorial de figura

1. Fonte editável preservada: SVG, TikZ/PGF ou formato vetorial equivalente.
2. Para Springer, converter diagramas vetoriais para EPS com fontes incorporadas, conforme a orientação de livro consultada; confirmar com o editor se SVG/PDF vetorial também será aceito no fluxo de produção.
3. Para imagens rasterizadas, aplicar as resoluções da diretriz Springer: line art digitalizada ≥1200 dpi; fotos/desenhos com sombreamento fino ≥300 dpi; combinação de imagem e line art ≥600 dpi.
4. Numeração por capítulo: Figura 4.1, Figura 4.2; chamada no texto em ordem sequencial.
5. Legenda concisa no arquivo de texto, não apenas dentro da imagem; identificar todos os elementos e declarar fonte/permissão quando houver material de terceiros.
6. Texto alternativo em inglês na edição principal e em português na edição complementar. O texto alternativo deve descrever a informação matemática, não apenas repetir o título.
7. Garantir contraste, leitura em escala de impressão, espessura uniforme de linhas e não depender apenas de cor para distinguir componentes.
8. Guardar o arquivo original e o arquivo de produção com nomes estáveis, por exemplo Santos-Ch04-Fig04-01.svg e Santos-Ch04-Fig04-01.eps.

Os valores de resolução e EPS acima são da orientação de livros da Springer Nature consultada. Não devem ser tratados como exigência AMS até obter as instruções vigentes do AMS Book Program.

## 5. Modelo de ficha de figura

Cada figura deve registrar: ID, capítulo, número, título, descrição, alt text EN/PT, caminho-fonte, caminho de produção, dimensões, script/dados de origem, autoria, fonte bibliográfica, licença, permissões, data, commit, versão, revisão matemática e observações.

## 6. Estado

O inventário é inicial e baseado nos arquivos vetoriais localizados. Não afirma que todos os esquemas embutidos nos documentos Markdown foram catalogados. A CI verifica a presença dos arquivos conhecidos e seus metadados SVG básicos; não verifica a correção topológica dos desenhos.

## 8. Auditoria visual específica do diagrama combinado de Reidemeister

O arquivo diagramas/reidemeister-moves.svg existe e contém três painéis, mas a inspeção do SVG-fonte identificou pendências que impedem sua aprovação editorial:

- **Tipo I:** a relação entre o arco com curl e o arco simples não está apresentada como dois estados claramente separados por uma seta/transformação inequívoca; o percurso deve ser revisto para confirmar que há exatamente um cruzamento com informação de altura coerente.
- **Tipo II:** o painel representa um par de cruzamentos, mas o tratamento gráfico das lacunas de sobre/baixo não está documentado de modo inequívoco para ambos os cruzamentos. A realização espacial e os sinais devem ser conferidos.
- **Tipo III:** o painel representa três ramos, mas o arquivo contém apenas um traço explícito de lacuna branca. É necessário auditar todos os três cruzamentos e a ordem de altura; não se deve inferir admissibilidade apenas pelo desenho esquemático.
- **Acessibilidade/idioma:** title e desc estão em português; a edição inglesa exige texto alternativo em inglês, e a edição portuguesa precisa de uma descrição matemática mais informativa.
- **Produção:** o SVG é uma fonte vetorial, mas não tem legendas editoriais, numeração de capítulo ou ficha de proveniência associadas.

**Decisão editorial:** TN-V-001 é mantido como fonte de trabalho, mas fica marcado como **não aprovado para publicação**. Criar três figuras separadas (RI, RII e RIII), cada uma com dois estados, seta de transformação, arcos sobre/baixo explícitos e alt text bilíngue. A aprovação dependerá de revisão matemática do diagrama, não apenas de inspeção visual.

Esta auditoria não afirma que os movimentos matemáticos estejam incorretos; afirma que o arquivo gráfico atual não documenta com precisão suficiente todos os dados necessários para a produção editorial.
\
\
## 7. Ficha editorial provisória — TN-V-006\
\
- **Arquivo:** diagramas/reidemeister-I.svg\
- **Legenda de trabalho (PT):** Movimento de Reidemeister I: um arco simples e um arco com uma volta que introduz exatamente um cruzamento. O primeiro ramo diagonal passa por cima do segundo ramo diagonal; a transformação é local e reversível.\
- **Working caption (EN):** Reidemeister move I: a simple arc and an arc with a curl introducing exactly one crossing. The horizontal branch passes over the vertical branch of the curl; the local move is reversible.\
- **Alt text (PT):** Dois painéis mostram, à esquerda, um arco simples sem cruzamentos e, à direita, o mesmo arco com uma volta e um cruzamento. No cruzamento, o primeiro ramo diagonal é o sobrepassante e o segundo ramo diagonal é interrompido para indicar que passa por baixo. Uma seta dupla indica a operação local reversível. A seta de orientação aparece na extremidade real do arco completo.\
- **Alt text (EN):** Two panels show a simple oriented arc with no crossings and the same arc with a curl and exactly one transverse self-crossing. The overpassing branch is continuous through the crossing; a narrow white gap interrupts only the underpassing branch. The orientation arrow is at the true right endpoint.\
- **Autoria/proveniência:** desenho vetorial original para este projeto; confirmar autoria e licença final antes da submissão.\
- **Resolução/formato:** SVG vetorial; arquivo de produção EPS/PDF ainda não gerado.\
- **Revisão matemática:** pendente; o desenho esquemático precisa ser cotejado com uma realização espacial e com as duas variantes de sinal do curl.\
- **Estado:** correção visual e geométrica em CI; aprovação editorial independente ainda pendente.\


## 8. Ficha editorial provisória — TN-V-007

- **Arquivo:** diagramas/reidemeister-II.svg
- **Legenda de trabalho (PT):** Movimento de Reidemeister II: dois arcos disjuntos são deformados localmente de modo que a projeção passa de zero para dois cruzamentos transversais. O arco horizontal é o sobrepassante nos dois cruzamentos; o outro arco é interrompido nos dois pontos para indicar os subcruzamentos. Com ambas as componentes orientadas da esquerda para a direita, os sinais dos dois cruzamentos são opostos.
- **Working caption (EN):** Reidemeister move II: two disjoint arcs are locally deformed so that the projection changes from zero to two transverse crossings. The horizontal arc is the overpassing branch at both crossings; the other arc is interrupted at both points to mark the underpasses. When both components are oriented from left to right, the two crossing signs are opposite.
- **Alt text (PT):** Dois painéis mostram os mesmos quatro extremos de dois arcos. Antes, os arcos não se cruzam na projeção. Depois, o arco horizontal passa por cima do segundo arco em dois cruzamentos transversais; lacunas no segundo arco marcam os subcruzamentos. As duas componentes estão orientadas da esquerda para a direita, e os sinais dos cruzamentos são opostos. Uma seta dupla indica o movimento local reversível.
- **Alt text (EN):** Two panels show the same four endpoints of two arcs. Before the move, the arcs are disjoint in projection. After the move, the horizontal arc passes over the second arc at two transverse crossings; gaps in the second arc mark the underpasses. Both components are oriented from left to right, so the crossing signs are opposite. A double arrow indicates the reversible local move.
- **Formato:** SVG vetorial; EPS/PDF de produção ainda não gerado.
- **Proveniência/licença:** desenho vetorial criado para o projeto; autoria e licença final precisam ser confirmadas pelo autor.
- **Estado:** não aprovado para publicação até revisão matemática independente.


## 9. Ficha editorial provisória — TN-V-008

- **Arquivo:** diagramas/reidemeister-III.svg
- **Legenda de trabalho (PT):** Movimento de Reidemeister III: o ramo A passa pela projeção do cruzamento entre B e C. Em ambos os estados, A permanece acima de B e C, e B permanece acima de C. Os três pares de ramos cruzam uma vez; somente a ordem dos cruzamentos ao longo dos ramos muda.
- **Working caption (EN):** Reidemeister move III: strand A passes across the projected crossing of B and C. In both states, A remains above B and C, and B remains above C. Each pair of strands crosses once; only the order of crossings along the strands changes.
- **Alt text (PT):** Dois painéis mostram três ramos orientados A, B e C. Em ambos, A passa por cima de B e C, e B passa por cima de C. Cada par tem um cruzamento; lacunas brancas indicam os ramos inferiores. O ramo A muda de lado em relação ao cruzamento projetado B-C. O ponto triplo ocorre apenas na projeção crítica intermediária, não no enlace espacial.
- **Alt text (EN):** Two panels show three oriented strands A, B, and C. In both, A passes over B and C, and B passes over C. Each pair has one crossing; white gaps mark underpassing branches. Strand A moves from one side of the projected B-C crossing to the other. The triple point occurs only in the intermediate critical projection, not in the spatial link.
- **Formato:** SVG vetorial; arquivos EPS/PDF de produção ainda não gerados.
- **Estado:** não aprovado para publicação até revisão matemática independente.

## 10. Ficha editorial provisória — TN-V-009 (variante espelhada de RI)

- **Arquivo:** diagramas/reidemeister-I-mirror.svg
- **Legenda PT/EN e alt text PT/EN:** ver [Legendas bilíngues — movimentos de Reidemeister I](reidemeister-I-captions-pt-en.md).
- **Conteúdo:** reflexão planar da variante TN-V-006; um único autocruzamento transversal, sobrepassante contínuo e lacuna estreita apenas no subpassante.
- **Sinal:** oposto ao de TN-V-006 sob a convenção de orientação declarada.
- **Estado:** fonte SVG criada; revisão geométrica automatizada e exportação de produção pendentes.


## 5. Gate obrigatório de auditoria visual — política vigente 02/01/2027

Nenhum recurso visual entra no manuscrito, PDF de prova ou site público sem um registro individual com: ID estável; capítulo e localização; arquivo-fonte editável; finalidade matemática; critérios de correção geométrica/topológica, correspondência com o texto, legibilidade em tamanho final, contraste sem dependência exclusiva de cor, legenda e alt text PT/EN, proveniência/direitos; conferência visual do PDF e do site; classificação explícita `APROVADO`, `CORRIGIR` ou `SUBSTITUIR`; e reconferência dos dois destinos após qualquer alteração. O inventário deve incluir diagramas, tabelas, caixas, esquemas, imagens, gráficos e elementos visuais gerados por LaTeX/TikZ. Uma CI estrutural ou um workflow Pages bem-sucedido não é inspeção visual.

**Estado de entrada:** nenhum item não auditado está automaticamente aprovado. A auditoria dedicada do Capítulo 4 é específica daquele conjunto e não libera os demais recursos. Os itens existentes neste inventário permanecem sujeitos a classificação individual; quando não houver evidência de conferência visual no PDF e no site, o estado é `CORRIGIR / AGUARDAR INSPEÇÃO`. A revisão matemática independente é uma etapa distinta e obrigatória.


## 6. Auditoria visual preliminar — Capítulo 5

| ID | Recurso | Critérios específicos | Classificação | Evidência / ação |
|---|---|---|---|---|
| TN-V-010 | `diagramas/unknot-reidemeister-I.svg` | Curva fechada e simples no painel mínimo; no painel com torção, exatamente um cruzamento transversal; lacuna efetiva somente no subpassante; continuidade do sobrepassante; correspondência com a isotopia RI; legibilidade, legenda e alt text. | **CORRIGIR** | O SVG desenha o caminho preto sobre a lacuna branca, cobrindo-a. A figura não explicita seta/orientação nem permite auditar inequivocamente o ramo superior. Redesenhar o crossing com ordem de camadas correta e validar geometricamente. |
| TN-V-011 | `diagramas/hopf-link.svg` | Duas componentes fechadas e disjuntas em 3D; exatamente dois cruzamentos mistos; setas de orientação; lacunas reais nos subpassantes; convenção de sinal compatível com o fecho positivo de `σ₁²`; linking number +1; contraste e alt text. | **CORRIGIR** | O SVG atual não tem setas de orientação e os traços pretos são desenhados depois das lacunas, cobrindo-as. Não pode certificar sobre/baixo nem o sinal positivo. Redesenhar os caminhos com camadas corretas e validar a convenção de sinais. |
| TN-T-005 | Tabela comparativa do Capítulo 5 | Colunas, unidades e convenções matemáticas explícitas; leitura em largura de página; cabeçalhos sem ambiguidade; não comparar normalizações de Alexander incompatíveis; legibilidade em PDF e site; tabela editável, não imagem. | **CORRIGIR / AGUARDAR PROVA** | A tabela existe em Markdown e ainda não foi convertida ao ambiente LaTeX nem inspecionada no PDF de produção do capítulo 5. Manter o aviso sobre a convenção multivariável. |

### Critério de liberação

Nenhum dos três itens está aprovado para inclusão no PDF LaTeX. O Capítulo 5 não será convertido para o manuscrito até que TN-V-010 e TN-V-011 sejam corrigidos, inspecionados e reconferidos no PDF/site; a tabela deverá ser convertida como tabela editável e passar pela mesma auditoria. A presente inspeção é uma auditoria de fonte/código SVG e conteúdo editorial, não uma inspeção visual final de exportação. A classificação só pode mudar após renderização e conferência do resultado final.


## 9. Primeira correção geométrica — TN-V-002 e TN-V-003

Em 02/01/2027 foram substituídos os SVGs antigos por versões com a lacuna branca aplicada somente ao ramo subpassante, seguida da sobrepassagem contínua, e com setas de orientação explícitas. O Hopf foi redesenhado como duas circunferências projetadas com sobrepassagens alternadas: K₁ sobre K₂ no cruzamento superior e K₂ sobre K₁ no inferior.

Esta é uma correção de primeira passagem, não uma aprovação editorial. A classificação permanece **CORRIGIR** até: (i) inspeção visual do SVG renderizado e do PDF; (ii) cálculo independente dos sinais dos dois cruzamentos sob a convenção declarada; (iii) confirmação da orientação das setas e do linking number; (iv) conferência no site publicado. Não inferir a validade topológica apenas da presença de lacunas ou de CI estrutural.


## 10. Auditoria geométrica complementar — TN-V-003

A revisão das coordenadas revelou que a versão anterior do SVG Hopf colocava os traços de sobrepassagem e as lacunas em pontos que não coincidiam com as interseções das circunferências desenhadas. A CI Stage 513 não detectava essa inconsistência geométrica.

O arquivo foi corrigido para centros (470,270) e (730,270), raio 155, cujas interseções são (600, 270 ± sqrt(7125)) ≈ (600,185.5903) e (600,354.4097). As lacunas e os arcos sobrepassantes foram reposicionados nesses pontos.

A orientação das duas componentes é anti-horária. Com a convenção de sinal documentada na revisão matemática, a ordem over/under alternada deve ser conferida por cálculo independente antes de afirmar o sinal de cada cruzamento. Até essa conferência e a inspeção renderizada, TN-V-003 permanece **CORRIGIR**. A CI Stage 513 anterior não certifica a geometria da versão corrigida.


Nota de orientação: as setas do SVG correspondem ao sentido horário no plano cartesiano usual; a descrição textual foi alinhada com a orientação efetivamente desenhada. A Stage 513 verifica a trança algébrica σ₁², não lê nem valida as setas e lacunas do SVG.

## 11. TN-V-003 — segunda correção geométrica

A auditoria constatou que os arcos de sobrepassagem da versão anterior eram curvas quadráticas aproximadas, não trechos das circunferências-base. Foram substituídos por arcos circulares SVG com raio 155, e as lacunas do subpassante foram posicionadas localmente nos pontos de interseção. As coordenadas de interseção continuam sendo (600, 270 ± √7125).

A versão corrigida ainda exige renderização e inspeção no PDF/site. A CI Stage 513 verifica a trança positiva σ₁² e seus invariantes, mas não compara a geometria SVG com a trança. Não afirmar equivalência entre os dois objetos sem uma auditoria de projeção/altura independente. Estado: **CORRIGIR / AGUARDAR INSPEÇÃO**.

## 12. TN-V-003 — arcos locais alinhados aos círculos-base

A terceira revisão substitui os arcos de sobrepassagem e as lacunas por arcos SVG de raio 155, calculados a partir dos ângulos dos pontos de interseção em cada círculo. Os pontos centrais são (600,185.5902849) e (600,354.4097151); as extremidades dos quatro arcos locais foram calculadas no mesmo raio 155. O desenho ainda requer renderização, inspeção visual e auditoria independente da convenção de sinais. Estado: **CORRIGIR / AGUARDAR INSPEÇÃO**.

## 13. TN-T-005 — inspeção do primeiro PDF da tabela

O artefato da CI 53236566753 compilou com sucesso, mas a inspeção visual do PDF revelou que as colunas Alexander e Jones estavam comprimidas e que as expressões matemáticas se aproximavam/mesclavam na leitura. Portanto, compilação verde não equivale a aprovação visual. A tabela foi reformatada com uma única coluna larga para os invariantes, separando Alexander e Jones em linhas dentro de cada célula. Estado: **CORRIGIR / REINSPECIONAR**.

## 14. TN-T-005 — segunda inspeção do PDF

O PDF isolado `ch05-table-smoke.pdf` do artefato da execução LaTeX 53236845116 foi renderizado e inspecionado. A coluna de invariantes está agora legível; Alexander e Jones aparecem identificados em linhas separadas, e não há sobreposição ou corte de conteúdo. O layout isolado recebe **APROVADO (visual)**. Esta aprovação não cobre correção matemática das normalizações, adequação tipográfica no contexto do capítulo completo nem PDF/UA. O fragmento permanece fora de `main.tex` até a revisão matemática independente das expressões.

## 15. TN-T-005 — inspeção após fixação da convenção de Alexander

O PDF `ch05-table-smoke.pdf` do artefato LaTeX da execução 53237255087 foi inspecionado visualmente. A tabela cabe na largura da página, as quatro colunas permanecem distinguíveis, as fórmulas são legíveis e não há sobreposição nem corte. A classificação do layout isolado permanece **APROVADO (visual)**. Observa-se distribuição vertical desigual entre linhas, sem prejuízo da leitura.

A aprovação não certifica as normalizações matemáticas por si só, não substitui revisão bibliográfica e não libera a incorporação ao manuscrito completo. O PDF de prova informa `Tagged: no`; PDF/UA permanece pendente.

## 16. TN-V-006 — auditoria geométrica do cruzamento RI

A inspeção do SVG-fonte `diagramas/reidemeister-I.svg` confirma que o caminho imerso passa duas vezes pelo ponto (915,270). Os vetores tangentes proporcionais nos dois ramos são (8,-5) e (1,1); o determinante é 13, diferente de zero, logo o cruzamento projetado é transversal. A lacuna `ri-underpass-gap` interrompe o segundo ramo; `ri-overpass-bridge` restaura continuamente o primeiro ramo. O caminho completo tem uma única auto-interseção indicada, com seta de orientação na extremidade direita.

Esta verificação é geométrica sobre os comandos Bézier declarados, não uma prova de isotopia relativa à fronteira nem uma inspeção do PDF/site renderizado. A variante espelhada TN-V-009 deve ser auditada separadamente. Estado TN-V-006: **GEOMETRIA DO CRUZAMENTO CONFIRMADA; AGUARDAR INSPEÇÃO RENDERIZADA E REVISÃO DE ISOTOPIA**.

## 17. TN-V-009 — auditoria geométrica da variante espelhada de RI

A transformação `translate(0 520) scale(1 -1)` reflete o diagrama verticalmente. O ponto de cruzamento (915,270) do original é levado a (915,250) no painel espelhado. Os vetores tangentes (8,-5) e (1,1) tornam-se (8,5) e (1,-1), cujo determinante é −13, não nulo. Assim, o cruzamento continua transversal e a reflexão inverte a orientação do plano, trocando o sinal do cruzamento sob a convenção usual, com a orientação transportada pela reflexão. A lacuna permanece no ramo subpassante e o ramo sobrepassante é redesenhado continuamente.

A checagem confirma a reflexão geométrica dos caminhos, mas não substitui inspeção do PDF/site nem prova de isotopia relativa à fronteira. Estado: **GEOMETRIA DA REFLEXÃO CONFIRMADA; AGUARDAR INSPEÇÃO RENDERIZADA E REVISÃO INDEPENDENTE**.

## 18. TN-V-006 — inspeção do PDF RI original (execução 53238491304)

**Artefato:** `volume-I-latex-proof`, ID `18440589428`; PDF `reidemeister-I-visual-smoke.pdf`.

Inspeção da página renderizada: o painel original é legível e o laço tem uma única auto-interseção aparente. A seta de orientação está visível. O texto sob o painel declara qual ramo é sobrepassante e qual é subpassante, mas na escala da página a lacuna do subpassante não fica suficientemente inequívoca no cruzamento: os traços se aproximam e a ponte não está visualmente destacada com clareza suficiente. A figura é compreensível como esquema, mas não passa o critério forte de legibilidade sobre/baixo. **Classificação: CORRIGIR**. Não inserir no livro.

## 19. TN-V-009 — inspeção do PDF RI espelhado (execução 53238491304)

**Artefato:** mesmo PDF de prova, segundo painel.

Inspeção da página renderizada: a reflexão é visualmente distinta e a seta de orientação aparece no ramo superior. O laço inferior e o cruzamento são legíveis; contudo, a lacuna do ramo subpassante e a continuidade inequívoca da ponte sobrepassante não ficam suficientemente destacadas na escala de impressão. A legenda afirma que a ponte e a lacuna foram preservadas, mas a própria figura precisa demonstrar isso sem depender da legenda. **Classificação: CORRIGIR**. Não inserir no livro.

**Nota de artefato:** o PDF de prova reporta `Tagged: no`; PDF/UA permanece pendente. Esta inspeção é do PDF gerado, não valida a renderização live no GitHub Pages.

## 20. Reinspeção TN-V-006 e TN-V-009 — exportação de produção

**Fonte:** execução 53239032415, commit de origem `b9c7d007e15d38019ae57609aabad46f168a8c0a`; artefato `volume-i-reidemeister-production-pdf-eps`, ID `18441082929`.

**TN-V-006 (original): CORRIGIR.** A imagem rasterizada do PDF mostra uma lacuna branca excessivamente longa/espessa no ramo que deveria ser subpassante. A interrupção torna a continuidade do arco difícil de seguir e a ponte sobrepassante não resolve a leitura local com clareza suficiente. A legenda não compensa a ambiguidade gráfica.

**TN-V-009 (espelhado): CORRIGIR.** A reflexão é visível, mas reproduz a mesma lacuna desproporcional. A passagem sobre/baixo continua dependente de interpretação da legenda e não está codificada com precisão visual adequada.

**Diagnóstico conjunto:** a alteração para largura 25 não corrigiu o problema; exagerou a interrupção. O próximo desenho deve separar rigorosamente a construção do subpassante (gap curto, centrado no cruzamento e apenas ligeiramente maior que o traço) da sobreposição do sobrepassante (ponte contínua redesenhada por último), sem deslocar a trajetória nem interromper o arco fora da vizinhança imediata do cruzamento. Exigir também orientação inequívoca e enquadramento sem colisão entre legenda e painel.

Ambos permanecem fora do livro. A classificação não é aprovação da topologia nem da isotopia relativa à fronteira.

## 21. TN-V-006 — reinspeção do PDF refinado (execução 53239777037)

**Artefato:** `volume-i-reidemeister-production-pdf-eps`, ID `18440604688`; `reidemeister-I.pdf`.

A lacuna agora está visualmente mais curta e proporcional que na versão de largura 25. O ramo sobrepassante é contínuo e a interrupção do subpassante está localizada no cruzamento. Entretanto, o rótulo explicativo inferior ultrapassa a margem direita da página e é cortado. **Classificação: CORRIGIR** por corte de legenda; não liberar.

## 22. TN-V-009 — reinspeção do PDF refinado (execução 53239777037)

**Artefato:** mesmo artefato; `reidemeister-I-mirror.pdf`.

A lacuna curta e a ponte são mais proporcionais e o curl espelhado está legível. Porém, a legenda inferior também ultrapassa a margem direita e é cortada. A seta do arco simples e a seta do arco espelhado estão visíveis, mas a apresentação bilíngue deixa a legenda longa demais para a largura disponível. **Classificação: CORRIGIR** por corte de legenda; não liberar.

A inspeção não altera o estado de PDF/UA e não prova isotopia ambiente.

## 23. TN-V-006 — reinspeção após correção de legenda (execução 53240090759)

Artefato `volume-i-reidemeister-production-pdf-eps`, ID `18441669708`, arquivo `reidemeister-I.pdf`. A legenda inferior em duas linhas está integralmente dentro da área de página, sem corte. A lacuna é curta e localizada; a ponte contínua é legível. O cruzamento e a orientação estão visualmente distinguíveis. **Classificação: APROVADO (visual do PDF de produção)**. Esta aprovação não certifica por si só a isotopia nem libera o capítulo inteiro.

## 24. TN-V-009 — reinspeção após correção de legenda (execução 53240090759)

Mesmo artefato, arquivo `reidemeister-I-mirror.pdf`. A legenda em duas linhas está dentro da página, sem corte; o curl refletido, a lacuna curta e a orientação são distinguíveis. A seta de orientação acompanha a extremidade do arco refletido. **Classificação: APROVADO (visual do PDF de produção)**. Esta aprovação não certifica por si só a isotopia nem libera o capítulo inteiro.

**Escopo:** aprovação apenas dos dois desenhos RI no PDF exportado. A validação no site público ainda depende de inspeção direta da página após Pages. O gate visual do restante do Capítulo 5 permanece ativo.


## 25. TN-T-005 — inspeção no PDF mestre após legendas bilíngues e alt text (build 304)

O arquivo `latex/volume-I/chapters/ch05-table-unknot-hopf-unlink.tex` agora contém duas tabelas editáveis com `\\bicaption` PT/EN e `\\alttext`. O registro bilíngue em `latex/volume-I/figures/alt-text.md` inclui os IDs `ch05-tab-01-structure` e `ch05-tab-02-polynomials`.

Artefato: build 304, run `53266069306`, artefato `18452063287`; PDF mestre de 217 páginas. As páginas físicas 39–44 foram renderizadas e inspecionadas. Ambas as legendas exibem os textos Português/English; as tabelas permanecem completas, com cabeçalhos e colunas distinguíveis, sem corte ou sobreposição observados. A tabela de invariantes contém expressões compactas, mas legíveis na escala inspecionada.

**Classificação TN-T-005: APROVADO VISUALMENTE no build 304.** A aprovação cobre somente composição visual e presença de legenda/alt text; não certifica as normalizações matemáticas, a interpretação do polinômio multivariável nem a bibliografia. PDF/UA continua pendente (`Tagged: no`).

TN-V-010 e TN-V-011 continuam **CORRIGIR / AGUARDAR INSPEÇÃO E REVISÃO MATEMÁTICA**. A presença das tabelas no PDF não libera os SVGs do nó trivial e do Hopf, que não estão inseridos como figuras de produção na amostra LaTeX atual.


## 7. Bloco de auditoria dedicada — PDF build 311 (retomada 02/01/2027)

O registro editorial disponível confirma inspeção de títulos selecionados, índice (páginas físicas 215–217) e amostra do Capítulo 5. Não foi localizado nesta rodada o PDF/artefato do build 311 para abrir e renderizar as páginas do próximo bloco. Portanto, os itens abaixo são triagem de pendências, **não** alegações de inspeção visual concluída.

| Item | Estado visual documentado | Classificação atual | Verificação exigida no PDF 311+ |
|---|---|---|---|
| TN-V-006 (RI) | SVG/exportações com verificações de CI; inspeção integral no PDF 311 não localizada | CORRIGIR | Continuidade do sobrepassante, lacuna do subpassante, seta, legenda e legibilidade em escala final. |
| TN-V-007 (RII) | Correção visual aprovada em prova contextual; integração no PDF 311 não confirmada | CORRIGIR | Dois cruzamentos, sinais opostos, separação de setas, legenda e chamadas no texto. |
| TN-V-008 (RIII) | Pontas de seta corrigidas em CI; inspeção pública pós-correção pendente | CORRIGIR | Três cruzamentos por estado, ordem A>B>C, ponto triplo apenas na projeção intermediária e correspondência com a explicação. |
| TN-V-009 (RI espelhado) | Reflexão/CI verificadas; revisão independente pendente | CORRIGIR | Sinal oposto, orientação, contraste e diferenciação da figura RI original. |
| Tabelas do Capítulo 5 | Prova contextual anterior aprovada; PDF integral 311 não reaberto | CORRIGIR | Larguras, quebras, notação de Jones/Alexander, legendas PT/EN e alt text. |
| Figuras/caixas dos capítulos 30, 33 e 34 | Não há ficha visual individual completa vinculada a páginas do build 311 | CORRIGIR | Conferir diagramas PL, quadros de ressalvas, referências e ausência de clipping/overlap. |

Nenhum item é classificado como SUBSTITUIR porque não foi observado defeito direto no PDF 311 nesta rodada. Nenhum recebe APROVADO porque não houve acesso ao PDF necessário para essa inspeção. A classificação CORRIGIR significa **auditoria visual pendente**, não defeito visual já comprovado.


## 8. Inspeção visual realizada no PDF build 315 — páginas físicas 32, 33, 37 e 43

PDF obtido do artefato da execução LaTeX 315 (53282310837), 217 páginas. Renderização e inspeção visual direta a 110 dpi:

| Item | Página física | Classificação | Observação |
|---|---:|---|---|
| Figura 4.1 — mapa do capítulo | 32 | APROVADO | Quatro caixas e setas legíveis; legenda PT/EN completa; sem corte ou colisão observados. |
| Figura 4.2 — convenção over/under | 33 | APROVADO | Ramos A/B distinguíveis, lacuna do subpassante visível, seta de orientação e legenda PT/EN legíveis. Aprovação visual, não validação independente da convenção matemática. |
| Tabela 4.1 — movimentos de Reidemeister | 37 | APROVADO | Quatro colunas legíveis; quebra da descrição do movimento III preserva leitura; legenda PT/EN visível; sem clipping observado. |
| Tabela 5.1 — dados estruturais | 43 | APROVADO | Três linhas e três colunas legíveis; alinhamento e legenda adequados. |
| Tabela 5.2 — invariantes polinomiais | 43 | APROVADO | Colunas legíveis; expressões matemáticas não se sobrepõem; quebra do texto de Alexander para o unlink permanece dentro da célula. |

**Limite desta aprovação:** é estritamente composicional nas páginas e no PDF indicados. Não valida valores matemáticos, normalizações, convenções de orientação, direitos autorais ou a liberação integral dos capítulos. Não estende aprovação aos diagramas TN-V-006–009 enquanto conjunto, nem aos elementos visuais dos capítulos 30, 33 e 34.


## 9. Auditoria visual dedicada — build 318 (artefato 18461675238)

PDF de 219 páginas, commit `b5f1e498`. Páginas físicas 33, 35 e 36 inspecionadas a 110 dpi.

| Figura | Página física | Classificação | Achado |
|---|---:|---|---|
| TN-V-006 — Reidemeister I | 33 | CORRIGIR | O curl aparece como laço tangencial; o cruzamento auto-projetado e a lacuna de subpassagem não ficam inequivocamente visíveis. |
| TN-V-009 — Reidemeister I espelhado | 33 | CORRIGIR | A reflexão é perceptível, mas a figura não explicita de forma suficiente o cruzamento e a relação sobre/baixo. |
| TN-V-007 — Reidemeister II | 35 | CORRIGIR | Duas figuras foram compostas com o mesmo código; a segunda repete a primeira e não acrescenta a configuração do movimento. |
| TN-V-008 — Reidemeister III | 36 | CORRIGIR | Os três ramos convergem num único ponto projetado; isso representa um ponto triplo, não três cruzamentos par-a-par em pontos distintos. |

A auditoria é de composição visual e coerência do desenho com o tipo de movimento anunciado. Não valida a prova topológica do capítulo. O código-fonte foi corrigido após o build 318: remoção dos blocos duplicados/provisórios, redesenho TikZ com cruzamentos distintos, legendas PT/EN, alt text e referências cruzadas. O build 320 ou posterior deve ser reaberto para decidir se essas correções são suficientes. Até essa inspeção, as quatro figuras permanecem **CORRIGIR**, não APROVADO.

## 10. Pages — causa da falha 5453 e reforço do gate

A execução 5453 (`53286310623`, commit `b5f1e498`) produziu o artefato de diagnóstico `18460812263`; a página renderizada `indice-certificados/index.html` estava presente. A etapa “Verificar páginas essenciais” falhou no bloco final de certificados, mas o log não expôs qual condição interna falhou. O teste anterior misturava a existência da fonte Markdown com a existência do HTML gerado e não imprimia diagnóstico suficiente.

O gate foi alterado para verificar o produto publicado diretamente: existência, tamanho não nulo e presença de duas frases de conteúdo no HTML `site/indice-certificados/index.html`. A validação da rota pública continua obrigatória; não foi removida nenhuma verificação de páginas do livro, pesquisa, diagramas ou arquivos essenciais. A próxima execução deve confirmar esse diagnóstico.


## 11. Auditoria visual dedicada — build 320 (artefato 18461242581)

PDF de 219 páginas, commit `4beb3854`. Renderização e inspeção direta das páginas físicas 33, 35 e 36 a 110 dpi.

| Código | Página física | Classificação | Justificativa |
|---|---:|---|---|
| TN-V-006 — Reidemeister I | 33 | CORRIGIR | O curl está visível, mas o cruzamento auto-projetado não tem halo branco inequívoco; a legenda promete cruzamento que a imagem não distingue com segurança. |
| TN-V-009 — Reidemeister I espelhado | 33 | CORRIGIR | A orientação refletida está visível, mas a relação sobre/baixo no cruzamento não está suficientemente codificada. |
| TN-V-007 — Reidemeister II | 35 | CORRIGIR | Dois cruzamentos distintos são visíveis, mas os ramos se cruzam sem interrupção/halo que estabeleça qual passa por cima; sinais opostos não são legíveis apenas pelo desenho. |
| TN-V-008 — Reidemeister III | 36 | APROVADO | Três cruzamentos par-a-par aparecem em posições distintas; não há ponto triplo projetado; a ordem A>B>C está indicada. A aprovação é visual/composicional e não certifica a isotopia espacial. |

O build 320 removeu as duplicatas e o placeholder detectados no build 318. A auditoria permanece bloqueante para TN-V-006, TN-V-009 e TN-V-007. Próxima correção: desenhar explicitamente os halos brancos nos ramos inferiores e conferir que cada cruzamento tem exatamente uma sobrepassagem inequívoca, sem depender apenas de cor.


## 12. Auditoria visual dedicada — build 324 (artefato 18461723341)

PDF integrado de 219 páginas. Foram renderizadas e inspecionadas as páginas físicas 33, 35 e 36 a 120 dpi, após as alterações TikZ do commit `218b356e`.

| Código | Página física | Classificação | Justificativa |
|---|---:|---|---|
| TN-V-006 — Reidemeister I | 33 | CORRIGIR | A lacuna no ramo horizontal inferior não fica visualmente inequívoca na escala de impressão; sobretudo, o desenho ainda parece um curl separado que toca a linha horizontal, não um único arco imerso com auto-cruzamento. A conectividade do traço precisa ser redesenhada. |
| TN-V-009 — Reidemeister I espelhado | 33 | CORRIGIR | Mesma deficiência estrutural do TN-V-006: a reflexão está aparente, mas a conectividade de um único arco com auto-cruzamento não está demonstrada visualmente. |
| TN-V-007 — Reidemeister II | 35 | APROVADO visualmente | Dois cruzamentos distintos, ramo horizontal contínuo sobrepassante e ramo curvo inferior interrompido nos dois cruzamentos. Os sinais opostos são compatíveis com as orientações desenhadas e com a descrição textual. A aprovação é visual, não uma certificação independente da isotopia espacial. |
| TN-V-008 — Reidemeister III | 36 | APROVADO visualmente (mantida do build 320) | Três cruzamentos par-a-par distintos, sem ponto triplo no diagrama final; a auditoria anterior permanece válida, pois o desenho não foi alterado neste build. |

A inspeção confirma que a simples presença de uma pequena lacuna não basta para validar os diagramas de tipo I: é necessário representar um único arco imerso e sua auto-interseção com a informação de sobre/baixo. O build 324 não libera TN-V-006 nem TN-V-009. Próxima correção deve redesenhar o percurso completo, não apenas deslocar os extremos do curl.


## 13. Auditoria visual dedicada — build 326 (artefato 18463575853)

PDF de 219 páginas, commit `ba1d5805`. Inspeção direta das páginas físicas 33 e 35, renderizadas a 120 dpi.

| Código | Página física | Classificação | Justificativa |
|---|---:|---|---|
| TN-V-006 — Reidemeister I | 33 | CORRIGIR | A figura mostra a curva azul cruzando/roçando a linha horizontal em mais de uma posição; a lacuna do subpassante não fica inequívoca na rasterização. O desenho não comunica com clareza um único auto-cruzamento transversal de um único arco. |
| TN-V-009 — Reidemeister I espelhado | 33 | CORRIGIR | A imagem espelhada repete a ambiguidade estrutural: não se distingue com segurança um único cruzamento com sobre/baixo bem codificado. |
| TN-V-007 — Reidemeister II | 35 | APROVADO visualmente | Dois cruzamentos projetados distintos são legíveis; a linha azul horizontal é contínua e o ramo verde-azulado é interrompido nos dois cruzamentos. A seta está presente. A aprovação é composicional, não prova independente da isotopia. |
| TN-V-008 — Reidemeister III | 36 | APROVADO visualmente (mantida) | Não foi alterada no build 326; mantém a aprovação visual anterior do build 320. |

O PDF confirma legendas PT/EN e alt text no fonte para as quatro figuras. O TN-V-006 e o TN-V-009 permanecem bloqueantes. A correção seguinte deve desenhar o cruzamento único com a continuidade de um só arco explicitada e a lacuna branca efetivamente visível no ramo subpassante; não basta apenas indicar a lacuna em texto.

## 14. Reconciliação de estado — 02/01/2027

Esta seção prevalece sobre as classificações históricas dos blocos 9–13 quando houver conflito. As classificações antigas foram preservadas para rastreabilidade e não devem ser interpretadas como estado vigente.

| Item | Última evidência visual válida | Estado vigente |
|---|---|---|
| TN-V-007 — Reidemeister II | Build 326, página física 35, inspeção direta | **APROVADO visualmente** |
| TN-V-008 — Reidemeister III | Build 320, página física 36; não alterada no build 326 | **APROVADO visualmente** |
| Tabelas 5.1 e 5.2 — Capítulo 5 | Build 304, páginas físicas 39–44, inspeção direta | **APROVADAS visualmente** |
| TN-V-006 — Reidemeister I | Build 326, página física 33; versão posterior redesenhada ainda sem PDF aprovado | **PENDENTE de inspeção da nova versão** |
| TN-V-009 — Reidemeister I espelhado | Build 326, página física 33; versão posterior redesenhada ainda sem PDF aprovado | **PENDENTE de inspeção da nova versão** |

O build 329 falhou antes de gerar PDF devido ao caractere Unicode menos na legenda inglesa de TN-V-009. A fonte foi corrigida em `110101bee7e5b3fcb6e9bca18258dbfe19d3ffaf`; o build 330 está em execução. Não usar a falha do build 329 como evidência visual da nova versão, nem aprovar TN-V-006/009 sem abrir o PDF posterior.


## 15. Auditoria visual dedicada — build 330 (artefato 18464306907)

PDF de 219 páginas, commit `110101bee5e7b3fcb6e9bca18258dbfe19d3ffaf`. A página física 33 foi renderizada a 160 dpi e inspecionada integralmente, incluindo as figuras 4.2–4.4 e as duas legendas bilíngues.

| Código | Página física | Classificação | Justificativa |
|---|---:|---|---|
| TN-V-006 — Reidemeister I | 33 | **APROVADO visualmente** | O painel posterior mostra um arco único com uma auto-interseção transversal; a passagem horizontal inferior tem lacuna visível e a passagem de retorno é contínua. Sinal +1 indicado. A comparação antes/depois e a seta estão legíveis. |
| TN-V-009 — Reidemeister I espelhado | 33 | **APROVADO visualmente** | A reflexão vertical está legível, com a mesma convenção de lacuna no ramo inferior e ramo de retorno contínuo. O sinal −1 (escrito como `-1` no fonte) é oposto ao TN-V-006. |

As legendas PT/EN estão completas e legíveis. A auditoria aprova a composição visual e a codificação gráfica do sobre/baixo; não constitui, isoladamente, prova de que a parametrização do movimento nem a convenção algébrica de sinais sejam topologicamente corretas. O smoke test dedicado também compilou sem erro. Esta é a primeira aprovação visual das versões redesenhadas; as classificações CORRIGIR dos builds 324/326 permanecem no histórico, mas estão superadas.

## 16. Build 330 — métricas tipográficas e bibliográficas

O log `main.log` do artefato 18464306907 registra PDF de 219 páginas, um único overfull residual de `0.10214 pt` no capítulo 30 (linhas 179–182), sem overfulls nos capítulos 33–34. Permanecem cinco avisos de fonte: indisponibilidade de `U/rsfs/m/n` nos tamanhos 5.5, 10.5, 18.2 e 13.7, mais aviso de substituição de tamanho. A extração do log não mostra avisos hyperref; a contagem de referências/citações deve ser confirmada no `main.log` e `main.blg` antes de generalizar. `Tagged: no` continua sendo bloqueio para PDF/UA.


## 17. Auditoria visual dedicada — capítulos 30, 33 e 34 (build 330)

Fonte: PDF `main.pdf` do artefato `18464306907`, 219 páginas. Renderização e inspeção direta a 110 dpi; a página física é indicada abaixo. A auditoria cobre esquemas, caixas, tabelas e elementos visuais presentes, inclusive a ausência de figuras dedicadas onde o capítulo é textual.

| Elemento | Página física | Classificação | Observação |
|---|---:|---|---|
| Cap. 30 — tabela de estado (Demonstrated / Computationally verified / Conditional / Open) | 150 | **APROVADO** | Colunas e bordas alinhadas; conteúdo não invade margens; linhas e quebras legíveis. A linha de status editorial abaixo está visualmente separada. |
| Cap. 30 — mapa de leitura e lista de escopo | 149–150 | **APROVADO** | Hierarquia de títulos, enumeração e marcadores legíveis; sem sobreposição ou corte. Não há esquema gráfico dedicado nessas páginas. |
| Cap. 33 — bloco de síntese dos certificados TN-V-008 | 161–162 | **APROVADO** | Blocos em negrito e parágrafos recuados mantêm hierarquia consistente; não há figura/caixa gráfica dedicada no trecho. Texto denso, mas legível. |
| Cap. 34 — tabela de ordem dos cruzamentos Before/After | 164 | **APROVADO** | Tabela compacta, alinhada e sem corte; relações de ordem distinguíveis nas três linhas. |
| Cap. 34 — fórmulas de coordenadas e subseções de correspondência | 163–165 | **APROVADO** | Fórmulas centradas e separadas do texto; títulos e transições de seção legíveis; sem colisão visual. |

Não foram encontrados elementos gráficos dedicados adicionais nos trechos auditados dos capítulos 30, 33 e 34. Portanto, não há item a classificar como SUBSTITUIR; os elementos existentes estão APROVADOS visualmente. Esta classificação é tipográfica/visual, não certifica os resultados matemáticos nem amplia o escopo dos certificados AH. AH.854 continua não homologada e a identificação geométrica original de C15 permanece em aberto.


## 18. Auditoria visual dedicada — capítulos 35–43 (PDF build 330)

PDF `main.pdf` do artefato `18464306907`, 219 páginas. Foram inspecionadas em folhas de contato as páginas físicas 169–212; as quatro tabelas foram abertas em resolução de 150 dpi para conferência de bordas, quebras, alinhamento e margens.

| Elemento | Página física | Classificação no build 330 | Resultado |
|---|---:|---|---|
| Cap. 35 — fórmulas e sequência de Mayer–Vietoris | 169–174 | **APROVADO** | Equações centralizadas e separadas do texto; sem cortes ou sobreposição. Não há figura/tabela/caixa gráfica dedicada. |
| Cap. 36 — fórmulas de reticulados, regulador e Smith | 175–180 | **APROVADO** | Equações e matrizes legíveis; alinhamento consistente. Não há tabela/figura dedicada. |
| Cap. 37 — complexos celulares e mapas de cadeia | 181–186 | **APROVADO** | Diagramas de cadeia em notação matemática e blocos de equações legíveis; sem figura externa dedicada. |
| Cap. 38 — cone de mapeamento e cancelamentos | 187–190 | **APROVADO** | Fórmulas e enumeração do protocolo legíveis; sem tabela/figura dedicada. |
| Cap. 39 — síntese C15 e ressalva topológica | 191–194 | **APROVADO** | Blocos de estado epistemológico e proveniência legíveis; não há tabela/figura dedicada. |
| Cap. 40 — tabela de comparação C15/C21 | 197 | **APROVADO** | Bordas e três colunas nítidas; quebras de rótulos longos são legíveis e não invadem margens. |
| Cap. 41 — tabela “Levels and implications” | 201 | **CORRIGIR** | O cabeçalho da terceira coluna quebra “establish” com hifenização pouco elegante; conteúdo não sobrepõe, mas a leitura pode melhorar. |
| Cap. 42 — tabela “Epistemic status” | 206 | **APROVADO** | Sete linhas legíveis, colunas alinhadas, bordas completas e nenhuma colisão. |
| Cap. 43 — tabela “Final epistemic status” | 212 | **APROVADO** | Colunas e linhas legíveis, com quebras naturais e sem corte. |

**Correção aplicada:** no commit `56661776fd2e2e964bb89e09e3567315b160d846`, a tabela do capítulo 41 foi convertida de três larguras rígidas em `tabularx`, mantendo a primeira coluna controlada e distribuindo o espaço restante pelas duas colunas de texto. A correção é editorial e não altera conteúdo. **A nova versão ainda precisa ser recompilada e reinspecionada**; a classificação do build 330 permanece CORRIGIR até essa reconferência.

Não foram encontrados esquemas gráficos/caixas adicionais a substituir nos capítulos 35–43. As classificações APROVADO são estritamente visuais e não homologam os resultados matemáticos.


### Reconferência após correção — build 331

O PDF do build 331 (run `53300706745`, artefato `18467345710`, 219 páginas) foi recompilado após a alteração de `tabular` para `tabularx`. A página física 201 foi renderizada e inspecionada novamente.

- Capítulo 41, tabela “Levels and implications”, página física 201: **APROVADO**.
- O cabeçalho da terceira coluna agora cabe sem hifenização no próprio cabeçalho; as três colunas permanecem dentro das margens, linhas horizontais completas, sem colisão ou sobreposição.
- As quebras de palavras em células longas do corpo da tabela são tipográficas e legíveis; não comprometem a leitura.
- A classificação CORRIGIR do build 330 fica encerrada para este item. A aprovação é visual, não uma homologação matemática.


## 19. Auditoria visual dedicada — capítulos 6–16 (PDF build 331)

PDF `main.pdf`, artefato `18467345710`, 219 páginas. Foram examinadas as páginas físicas 47–88 em folhas de contato e abertas a 150 dpi as páginas com tabelas/caixas. A classificação é visual/editorial, não uma validação matemática.

| Elemento | Página física | Classificação | Observação |
|---|---:|---|---|
| Cap. 6 — tabela comparativa de invariantes | 49 | **APROVADO** | Três colunas, quebras naturais, margens preservadas e sem colisões. |
| Cap. 7 — caixa da característica orbifold e número de Euler | 52 | **APROVADO** | Caixas centralizadas, contornos completos e separação suficiente do texto. |
| Cap. 7 — tabela de regimes orbifold | 52 | **APROVADO** | Cabeçalho e sete linhas alinhados; sem corte. |
| Cap. 7 — tabela de exemplos exatos | 53 | **APROVADO** | Cinco linhas legíveis; colunas e regras horizontais consistentes. |
| Cap. 8 — tabela de exemplos de torus knots | 57 | **APROVADO** | Seis colunas legíveis, sem invasão de margens. |
| Cap. 8 — tabela de fluxo de construção | 58 | **APROVADO** | Numeração 1–6 e texto dentro da largura; sem colisão. |
| Cap. 9 — tabela de auditoria combinatória | 61 | **APROVADO** | Três colunas e oito linhas legíveis, regras completas. |
| Cap. 10 — tabela de contagens celulares | 63 | **APROVADO** | Duas colunas, rótulos e valores alinhados; sem corte. |
| Cap. 11 — tabela de contagens exatas | 67 | **APROVADO** | Duas colunas e cinco linhas legíveis. |
| Cap. 11 — equação do gênero e prosa subsequente | 68 | **APROVADO após correção** | O PDF build 333, página física 68, foi recompilado e inspecionado a 150 dpi. O display termina após `g=1`; “The resulting genus is one.” aparece em parágrafo separado, com espaçamento normal e sem colisão. |
| Cap. 12 — tabela de dados de Seifert | 70 | **APROVADO** | Três colunas e seis linhas legíveis; equações adjacentes bem separadas. |
| Caps. 13–15 — equações e caixas de resultados | 74–84 | **APROVADO** | Displays centrados e legíveis; não há tabelas/diagramas dedicados nesses trechos. |
| Cap. 16 — tabela de distância entre inclinações | 87 | **APROVADO** | Duas colunas, regra vertical contínua e cinco linhas alinhadas. |

**Correção aplicada:** o bloco do capítulo 11 foi reestruturado para encerrar `\[...\]` após a equação e deixar “The resulting genus is one.” em prosa normal. Não houve alteração matemática. A aprovação visual definitiva desse item depende do PDF recompilado.


## 20. Auditoria visual dedicada — capítulos 17–29 (PDF build 333)

PDF `main.pdf`, artefato `18468365116`, 219 páginas. Inspeção por folhas de contato de todas as páginas físicas 89–143; conferência ampliada das tabelas e displays nas páginas 91, 114 e 127, além dos trechos de abertura/fecho de cada capítulo. O exame procurou prosa capturada por ambientes matemáticos, concatenação, cortes de margem, colisões, sobreposição e quebras de tabela.

| Capítulo / elemento | Páginas físicas | Classificação | Resultado da inspeção |
|---|---:|---|---|
| 17 — tabela de exemplos exatos e fórmulas de geometria Seifert | 89–92 (tabela p. 91) | **APROVADO** | Tabela com seis linhas, cinco colunas visuais e regras verticais/horizontais legíveis; nenhuma célula invade margem. |
| 18 — fórmulas de inclinações e tabela/caixa de exemplos | 93–96 | **APROVADO** | Displays e texto permanecem separados; sem corte ou sobreposição. |
| 19 — classificação de lens spaces e fórmulas | 97–100 | **APROVADO** | Equações e listas numeradas legíveis; não foi detectada prosa dentro de display. |
| 20 — complexo celular e torsão | 101–104 | **APROVADO** | Matrizes e expressões centralizadas, com espaçamento regular; sem colisões. |
| 21 — critérios de homotopia simples e torsão de Whitehead | 105–108 | **APROVADO** | Equações alinhadas e texto explicativo em parágrafos próprios; sem clipping. |
| 22 — grupo de Whitehead, Bass units e fórmulas de posto | 109–112 | **APROVADO** | Fórmulas e listas legíveis; margens preservadas. |
| 23 — tabela de diagnósticos numéricos e mapa logarítmico | 113–116 (tabela p. 114) | **APROVADO** | Tabela de três linhas e cinco colunas legível, alinhada e sem colisões; nota de ressalva abaixo está separada. |
| 24 — subcampo real, unidades e regulador | 117–120 | **APROVADO** | Displays, expressões e parágrafos separados; sem sobreposição. |
| 25 — independência multiplicativa e certificado | 121–124 | **APROVADO** | Equações e blocos de cálculo legíveis; sem corte ou prosa concatenada. |
| 26 — índice das unidades ciclotômicas | 125–128 (p. 127 ampliada) | **APROVADO** | Fórmulas de transferência de Galois e expressões do regulador alinhadas; prosa não invade displays. |
| 27 — determinantes de caracteres de Bass | 129–134 | **APROVADO** | Sequências de fórmulas e conclusões com espaçamento adequado; sem colisões. |
| 28 — quadrado de Milnor ciclotômico | 135–138 | **APROVADO** | Diagramas algébricos e sequência de Mayer–Vietoris legíveis; sem clipping. |
| 29 — índice das Bass units em Wh(C7) | 139–143 | **APROVADO** | Fórmulas, blocos de coordenadas e ressalvas finais legíveis; sem sobreposição ou corte. |

**Conclusão visual:** nenhum defeito equivalente ao do capítulo 11 foi encontrado nos capítulos 17–29 do build 333. Não foi necessário classificar nenhum elemento como CORRIGIR ou SUBSTITUIR. As classificações são visuais e não constituem validação dos argumentos matemáticos.


## 21. Auditoria visual dedicada — capítulos 1–3 e 5 (PDF build 333)

Fonte: artefato `18468365116`, `main.pdf` com 219 páginas. Inspeção de folhas de contato e leitura ampliada das páginas físicas 20–31 e 42–46. Foram verificados títulos, displays, equações numeradas, caixas, tabelas, legendas PT/EN, referências cruzadas e texto alternativo disponível.

| Capítulo / elemento | Página física | Classificação | Resultado |
|---|---:|---|---|
| 1 — hierarquia de seções, listas de método e displays | 20–22 | **APROVADO** | Texto e equações separados, listas alinhadas, sem corte, colisão ou prosa capturada por display. Não há tabela, figura ou caixa gráfica independente. |
| 2 — dados exatos e matrizes da projeção | 23–26 | **APROVADO** | Matrizes e equações centralizadas e legíveis; texto explicativo não invade os displays. Não há figura/tabela/caixa independente. |
| 3 — enunciado, demonstração e corolários | 27–31 | **APROVADO** | Hierarquia de títulos e blocos de teorema/corolário legíveis; provas e equações separadas. |
| 3 — tabela “Comparison of the smooth and PL routes” | 29 | **APROVADO** | Três colunas e cinco aspectos; legenda PT/EN; regras horizontais completas; sem cortes ou colisões. |
| 5 — displays de unknot e Hopf link | 42–44 | **APROVADO** | Equações e expressões polinomiais separadas do texto; sem concatenação ou clipping. |
| 5 — tabela estrutural | 45 | **APROVADO** | Três linhas e três colunas; legenda PT/EN; largura equilibrada e sem colisão. |
| 5 — tabela de invariantes polinomiais | 45 | **APROVADO** | A célula do unlink quebra em várias linhas, mas permanece dentro da coluna e legível; sem sobreposição ou invasão de margem. Legenda PT/EN. |
| 5 — status epistemológico e rastreabilidade | 46 | **APROVADO** | Parágrafos e lista numerada separados, sem corte ou quebra anômala. |

Não foram encontrados defeitos tipográficos que exigissem CORRIGIR ou SUBSTITUIR. A aprovação é visual, não uma validação independente das fórmulas ou convenções matemáticas.

### Texto alternativo e legendas

- Capítulo 3: tabela com legenda PT/EN e descrição alternativa bilíngue registrada nesta auditoria. A macro `\alttext` atualmente emite apenas uma descrição; a inclusão das duas línguas em metadados semânticos depende da futura implementação de acessibilidade.
- Capítulo 5: ambas as tabelas têm legendas PT/EN e descrições alternativas no fonte; registro atualizado para APROVADO visualmente.
- Capítulos 1 e 2: não há figuras, tabelas ou caixas gráficas autônomas nas páginas auditadas. As equações são conteúdo matemático, não objetos gráficos separados.
- PDF/UA e marcação semântica permanecem pendentes; textos alternativos editoriais não equivalem a tags de acessibilidade.

## 22. Estado consolidado da auditoria visual — capítulos 1–43

| Capítulos | PDF / páginas físicas | Estado visual consolidado | Pendência |
|---|---|---|---|
| 1–3 | build 333, pp. 20–31 | **APROVADO** | Extensão bilíngue semântica do alt text da tabela do cap. 3; PDF/UA. |
| 4 | builds 320–331, pp. 32–40 | **APROVADO visualmente nos elementos dedicados auditados** | Reconciliar estados históricos de TN-V-006/009 e caixa de proposição; não confundir inspeção visual com certificação topológica. |
| 5 | build 333, pp. 42–46 | **APROVADO** | Revisão matemática independente e revisão final da tradução. |
| 6–10 | build 331, pp. 47–65 | **APROVADO** | Revisão de conteúdo/legendas e PDF/UA. |
| 11–16 | build 333, pp. 66–88 | **APROVADO**, incluindo correção do cap. 11 p. 68 | Marcação semântica e revisão editorial final. |
| 17–29 | build 333, pp. 89–143 | **APROVADO** | Revisão matemática e bibliográfica independente. |
| 30 | build 330, pp. 149–150 | **APROVADO** | Reinspeção no PDF mais recente se houver alteração de paginação/conteúdo. |
| 31–32 | build 333, pp. 151–158 | **APROVADO** | Auditoria dedicada concluída na seção 24; sem defeitos visuais. PDF/UA permanece pendente. |
| 33–34 | build 330, pp. 161–165 | **APROVADO** | Reinspeção após alterações futuras. |
| 35–43 | build 330, pp. 169–212 | **APROVADO**, com cap. 41 corrigido e reinspecionado no build 331 p. 201 | Reinspeção após mudanças; PDF/UA. |

**Cobertura visual:** 43/43 capítulos possuem blocos auditados. Não há faixa de capítulos sem auditoria inicial documentada. “Auditado” significa inspeção visual documentada, não aprovação matemática, bibliográfica ou de acessibilidade.

## 23. Revisão editorial das amostras em inglês — capítulos 4 e 5

Esta revisão é de consistência terminológica e apresentação, não uma aprovação de tradução final.

### Capítulo 4 — Reidemeister moves

**Consistente:** `regular diagram`, `over/under data`, `ambient isotopy`, `tame link`, `crossing sign`; a distinção entre `projected trace` e dados de sobre/baixo está explícita.

**Lacunas editoriais:** uniformizar o uso de `overpassing branch` / `overpass` / `overpassing visit` e os correspondentes `underpassing branch` / `underpass`; distinguir sempre `crossing number` (contagem de um diagrama) de `minimum crossing number` (mínimo do tipo de enlace); reconciliar o estado histórico da caixa `prop:sequence-preserves-link` no registry; preservar as ressalvas sobre a suficiência global e os casos PL ainda não reconstruídos integralmente.

### Capítulo 5 — The Unknot and the Hopf Link

**Consistente:** `unknot`, `positive Hopf link`, `two-component unlink`, `linking number`, `minimum crossing number` e `multivariable Alexander invariant`; a convenção do Jones polynomial é declarada antes de ser usada.

**Lacunas editoriais:** revisão independente da normalização de Jones e da orientação/sinal do Hopf positivo; conferência da convenção multivariável que atribui zero ao unlink de duas componentes; correspondência entre citações, bibliografia e edições; revisão linguística externa de fluidez, artigos, hifenização e estilo acadêmico; marcação PDF/UA.

**Estado das amostras:** capítulos 4 e 5 continuam como working English conversions. Não são amostras finais nem traduções aprovadas para submissão.


## 24. Auditoria visual dedicada — capítulos 31 e 32 (PDF build 333)

Fonte: artefato `18468365116`, `main.pdf` com 219 páginas. Páginas físicas 151–158 renderizadas individualmente e examinadas em folha de contato; os displays e a tabela/array de exemplos foram conferidos nas páginas de maior densidade.

| Capítulo / elemento | Página física | Classificação | Resultado |
|---|---:|---|---|
| 31 — abertura, seção 31.1 e equações de congruência | 151 | **APROVADO** | Título, texto e displays separados; fórmulas centradas e legíveis; sem corte ou sobreposição. |
| 31 — teorema de contagem e fatorização | 152 | **APROVADO** | Produto sobre primos, equivalência modular e fórmula em caixa estão alinhados; prosa não invade os displays. |
| 31 — prova pelo teorema chinês dos restos | 152 | **APROVADO** | Sequência de equações e parágrafos tem espaçamento regular; não há concatenação nem quebra anômala. |
| 31 — array de exemplos para n=3,5,9,15,21,35,105 | 153 | **APROVADO** | Quatro colunas alinhadas, cabeçalho identificável e valores legíveis; o array é matemática inline-display, não tabela flutuante. Sem legenda/alt text próprios porque não é figura nem tabela editorial autônoma. |
| 31 — ressalvas e proveniência técnica | 153 | **APROVADO** | Títulos e parágrafos legíveis; ressalva de que a contagem aritmética não classifica torsões está visualmente separada. |
| 32 — abertura e condições dos multiplicadores | 155 | **APROVADO** | Título, seções e equações de congruência legíveis; sem colisão ou clipping. |
| 32 — construção da unidade residual e identidade de cadeia | 155–156 | **APROVADO** | Displays em múltiplas linhas permanecem dentro das margens; índices e expoentes distinguíveis; texto separado. |
| 32 — certificado de unidade integral e inversa | 156 | **APROVADO** | Polinômios extensos alinhados em linhas; sem sobreposição, corte ou prosa capturada. |
| 32 — comparação de torsão e órbitas | 156–157 | **APROVADO** | Expressões de torsão e fórmula em caixa legíveis; parágrafos de interpretação e ressalva separados. |
| 32 — limites e proveniência técnica | 157 | **APROVADO** | Texto final e referências a arquivos cabem na mancha; não há elementos gráficos dedicados. |
| 32 — página final do capítulo | 158 | **APROVADO** | Fecho curto e espaço em branco editorial regular; não há conteúdo cortado nem objeto gráfico órfão. |

**Inventário de objetos:** os capítulos 31 e 32 não contêm ambientes `figure` ou `table`, caixas gráficas nem esquemas dedicados. O capítulo 31 contém um `array` matemático de exemplos na página 153. Não se exige legenda ou alt text de figura para esse array; a acessibilidade matemática geral permanece no escopo PDF/UA.

**Resultado do bloco:** nenhum defeito visual exigiu CORRIGIR ou SUBSTITUIR. Não foi necessário alterar o fonte desses dois capítulos. As classificações são visuais, não certificam os cálculos aritméticos nem a interpretação topológica.

## 25. Cobertura consolidada — 43/43 capítulos

Com a inspeção documentada dos capítulos 31 e 32, todos os capítulos 1–43 possuem agora pelo menos um bloco de auditoria visual registrado. A cobertura não significa que cada elemento de cada capítulo tenha recebido inspeção individual: onde não há figura, tabela ou caixa autônoma, foram examinados displays, estrutura tipográfica e fluxo textual representativos.

| Faixa | Referência de auditoria | Cobertura |
|---|---|---|
| 1–3 | build 333, pp. 20–31 | **Auditado** |
| 4 | builds 320–331, pp. 32–40 | **Auditado** |
| 5 | build 333, pp. 42–46 | **Auditado** |
| 6–10 | build 331, pp. 47–65 | **Auditado** |
| 11–16 | build 333, pp. 66–88 | **Auditado** |
| 17–29 | build 333, pp. 89–143 | **Auditado** |
| 30 | build 330, pp. 149–150 | **Auditado** |
| 31–32 | build 333, pp. 151–158 | **Auditado neste bloco** |
| 33–34 | build 330, pp. 161–165 | **Auditado** |
| 35–43 | build 330, pp. 169–212; cap. 41 reconferido no build 331 p. 201 | **Auditado** |

**Pendências restantes de cobertura visual:** nenhuma faixa de capítulos está sem bloco auditado. Permanecem pendentes, fora da cobertura visual, a marcação semântica PDF/UA, revisão matemática/bibliográfica independente e reinspeção de regressão caso futuras alterações modifiquem as páginas.

