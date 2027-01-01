# Inventário de recursos visuais — Volume I

## 1. Arquivos vetoriais existentes

| ID | Arquivo | Dimensões / viewBox | Conteúdo | Estado editorial |
|---|---|---|---|---|
| TN-V-001 | diagramas/reidemeister-moves.svg | 1200×430 | Os três movimentos de Reidemeister I, II e III em painéis esquemáticos. | Vetorial existente; revisão topológica, legibilidade e legenda editorial pendentes. |
| TN-V-002 | diagramas/unknot-reidemeister-I.svg | 1100×420 | Diagrama mínimo do nó trivial e uma torção removível por RI. | Vetorial existente; revisar cruzamento e sequência do movimento. |
| TN-V-003 | diagramas/hopf-link.svg | 1100×470 | Enlace de Hopf positivo, duas componentes, dois cruzamentos e linking number +1. | Vetorial existente; descrição desc mistura espanhol e português; revisar orientação e sobre/baixo. |
| TN-V-004 | diagramas/hopf-group-comparison.svg | 1100×440 | Comparação esquemática de π₁ do complemento de Hopf e unlink de duas componentes. | Vetorial existente; revisar representação visual dos complementos e rótulos algébricos. |
| TN-V-005 | figuras/base-meridiana-esfera-puncturada.svg | 900×720 | Esquema próprio de base meridiana na esfera com quatro punctures. | Vetorial técnico; pertence ao acervo de pesquisa avançada. Inclusão no Volume I não decidida. |
| TN-V-006 | diagramas/reidemeister-I.svg | 1200×520 | Dois estados de um arco: arco simples e arco com uma volta e um cruzamento, indicando ramo horizontal sobre e ramo da volta sob. | Novo SVG dedicado; geometria transversal corrigida no segundo commit; revisão matemática independente ainda pendente. |

Não foram localizados PNG, TIFF, EPS ou PDF de produção entre os arquivos de imagem do repositório. Os SVGs são fontes vetoriais editáveis, mas ainda não estão no formato final exigido pela orientação Springer consultada.

## 2. Diagramas necessários — além dos existentes

| Recurso | Situação | Próxima ação |
|---|---|---|
| Reidemeister I | Novo SVG dedicado diagramas/reidemeister-I.svg | Conferir a realização espacial, os dois sinais possíveis de curl e a isotopia relativa à fronteira; criar caption/alt EN/PT finais. |
| Reidemeister II | Existe apenas no SVG combinado | Produzir figura dedicada com os dois cruzamentos de sinais opostos e ordem de altura coerente. |
| Reidemeister III | Existe apenas no SVG combinado | Produzir figura dedicada com três cruzamentos e ordem total de altura coerente. |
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
- **Alt text (PT):** Dois painéis mostram, à esquerda, um arco simples sem cruzamentos e, à direita, o mesmo arco com uma volta e um cruzamento. No cruzamento, o primeiro ramo diagonal é o sobrepassante e o segundo ramo diagonal é interrompido para indicar que passa por baixo. Uma seta dupla indica a operação local reversível.\
- **Alt text (EN):** Two panels show a simple arc with no crossings on the left and the arc with a curl and one crossing on the right. At the crossing, the first diagonal branch is the overpass and the second diagonal branch is interrupted to indicate the underpass. A double arrow indicates the reversible local move.\
- **Autoria/proveniência:** desenho vetorial original para este projeto; confirmar autoria e licença final antes da submissão.\
- **Resolução/formato:** SVG vetorial; arquivo de produção EPS/PDF ainda não gerado.\
- **Revisão matemática:** pendente; o desenho esquemático precisa ser cotejado com uma realização espacial e com as duas variantes de sinal do curl.\
- **Estado:** não aprovado para publicação.\
