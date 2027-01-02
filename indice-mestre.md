## AH.7.886 — censo exato dos cruzamentos inter-fios

CI `53229141457` (success). Em 108 instantes algébricos globais e 217 células abertas, a contagem de cruzamentos projetados permanece igual a um por par A–B, A–C e B–C. Cinco contatos em vértices da subdivisão (três A–C e dois B–C) são passagens da mesma interseção, sem criação/desaparecimento. **AH.854 permanece não homologada**, pois a etapa 886 não é um certificado composto de coerência over/under e isotopia ambiente. Verificador: `verificadores/tn_v_008_interstrand_crossing_census.py`; diário: `diario_de_pesquisa/etapa-583cz3ah7-886-tn-v-008-censo-exato-cruzamentos-interfios-2027-01-02.md`.

## Livro Volume I — estado editorial vigente após auditoria visual (02/01/2027)

**Auditoria visual do Capítulo 4 concluída: 8/8 objetos aprovados quanto à composição.** CI 53227944809 (paginação) e CI 53228262574 (referência da Figura 4.2) passaram; PDF final de 16 páginas, fontes incorporadas. A fonte da página pública foi atualizada em `docs/livro-volume-I/index.md`; o autor confirmou a versão anterior do portal diretamente. A confirmação direta da nova versão, após este deploy, ainda será feita. Permanecem pendentes revisão matemática independente, tradução integral/revisão linguística, PDF/UA e acessibilidade semântica (Tagged: no). AH.854 continua não homologada; identificação original C15 e classe Wh(C15) permanecem em aberto.

Auditoria: diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md.

## Livro Volume I — auditoria visual do Capítulo 4 concluída (02/01/2027)

A auditoria visual do Capítulo 4 foi concluída com **8/8 objetos aprovados quanto à composição**. A CI 53227944809 gerou a prova inicial corrigida de paginação; a CI 53228262574 recompilou a fonte após correção da referência residual à Figura 4.2. PDF final: 16 páginas, fontes incorporadas, Tagged: no. A página 9 foi inspecionada novamente e a referência textual agora está correta. Permanecem pendentes: verificação direta da página pública, PDF/UA, tradução integral e revisão matemática/editorial independente. Não avançar ao Capítulo 5 antes de resolver os gates editoriais remanescentes.

Auditoria: diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md.  
Etapa: diario_de_pesquisa/etapa-editorial-livro-volume-I-025-auditoria-visual-prova-corrigida-2027-01-02.md.

## Registro histórico — auditoria visual do Capítulo 4 antes da CI final (02/01/2027)

A CI 53227944809 gerou prova LaTeX de 16 páginas. Inspeção visual das páginas 7–13 confirmou a composição dos oito objetos; o Lema 4.1 agora permanece inteiro na página. Sete objetos receberam aprovação visual provisória. A Figura 4.2 aguarda recompilação após correção de referência textual antiga para o label fig:generic-crossing (commit 586d867; CI 53228262574 em andamento no registro). A página pública continua sem verificação direta, apesar de workflow Pages bem-sucedido. PDF/UA pendente (Tagged: no). Não avançar ao Capítulo 5 até fechar a prova atual e a verificação pública.

Auditoria: diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md.  
Etapa: diario_de_pesquisa/etapa-editorial-livro-volume-I-025-auditoria-visual-prova-corrigida-2027-01-02.md.

## Livro Volume I — inspeção da primeira prova visual (02/01/2027)

CI 53227502955 gerou PDF de 16 páginas; fontes incorporadas. Inspeção identificou bom resultado geral para mapa, cruzamento, tabela, caixa conceitual, lemas II/III e proposição, mas o Lema 4.1 ficou dividido entre páginas. Correção de paginação com needspace e referências cruzadas foi aplicada na fonte, mas ainda não recompilada. Auditoria: diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md. Etapa: diario_de_pesquisa/etapa-editorial-livro-volume-I-024-inspecao-pdf-e-ajuste-paginacao-2027-01-02.md. Estado: CORRIGIR / nova prova pendente; página pública não verificada; PDF/UA pendente.

## Prioridade editorial — padrão visual do Volume I (02/01/2027)

O Capítulo 4 recebeu redesenho TikZ e sistema de caixas/tabela; inventário bilíngue em latex/volume-I/figures/alt-text.md. Auditoria visual dedicada de oito itens: diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md. Nenhum item é aprovado até inspeção visual do PDF e conferência direta do site. Etapa: diario_de_pesquisa/etapa-editorial-livro-volume-I-023-padrao-visual-auditoria-capitulo-04-2027-01-02.md. PDF/UA pendente.

## AH.7.885 — isotopia PL explícita dos seis arcos (02/01/2027)

**HOMOLOGADA — CI 53226088409.** A auditoria posterior à CI corretiva confirmou a simplicidade dos seis arcos, interseção fonte/alvo somente nos extremos, 69 triângulos e sinais de orientação uniformes em cada triangulação. Quatro homeomorfismos PL de disco são reversores de orientação e dois preservam orientação; todos são homeomorfismos. Com AH.858/AH.882 e alturas disjuntas z(A)=2, z(B)=1, z(C)=0, a composição dá isotopia ambiente do tangle relativa aos seis extremos. Escopo e ressalvas em diario_de_pesquisa/etapa-583cz3ah7-885-tn-v-008-isotopia-pl-arcos-explicita-2027-01-02.md.
- **Volume I — pipeline LaTeX revalidado (02/01/2027):** CI `53226831835` passou; artefato `18436452878` contém PDF principal de 16 páginas e smoke test PT/EN de 2 páginas, logs e manifesto alt text. Fontes incorporadas, `.bbl` e `.ind` gerados, ambientes matemáticos em ambos os idiomas compilados. PDF sem tags semânticas (`Tagged: no`), portanto PDF/UA pendente; capítulo 4 segue tradução inglesa de trabalho, sem liberação para submissão. Ver `docs/livro-volume-I/latex-source.md` e Etapa editorial 022.
- **Estrutura LaTeX do Volume I:** documento mestre, preâmbulo matemático, macros `.sty`, capítulo 4 convertido, BibTeX de três referências auditadas, legendas PT/EN, registro de alt text, sumário, cabeçalhos e índice MakeIndex. Ambientes teoremáticos EN/PT e smoke test dedicados. A classe padrão `book` é base neutra; `amsbook` e os recursos Springer são referências de estilo, não exigências presumidas. Ver `latex/volume-I/README.md`.
- **Padrão editorial e fontes:** classe padrão `book` adotada como base neutra; `amsbook` e o template Springer Nature consultados como referências, não como exigências automáticas. As diretrizes Springer consultadas admitem `book` como alternativa para monografias. Fontes e limites estão no README LaTeX.
- **AH.885 — estado após auditoria inicial:** CI corretiva `53221237481` passou após trocar a reamostragem por refinamento comum exato; saída: 69 triângulos nas seis lentes e apenas os dois extremos comuns em cada par de arcos. **Não homologada**: ainda falta auditoria da correspondência cíclica de vértices, diagonais, coerência das seis aplicações PL e extensão ambiente tridimensional relativa aos extremos.
- **Padrão editorial e fontes:** classe padrão `book` adotada como base neutra; `amsbook` e o template Springer Nature consultados como referências, não como exigências automáticas. As diretrizes Springer consultadas admitem `book` como alternativa para monografias. Fontes e limites estão no README LaTeX.
- **AH.7.839 — TN-V-008:** verificador de incidência em segmentos finitos implementado; CI `53192749270` ainda pendente na última consulta.
- **AH.7.840 — TN-V-008:** grafo global de incidências finitas implementado; CI pendente.
- **AH.7.838 — TN-V-008:** CI `53192503364` aprovada; 214 registros agrupados em 108 instantes algébricos, 106 grupos com dois registros, máximo de dois por grupo. Agrupamento algébrico não implica incidência geométrica.
- **AH.7.839 — TN-V-008:** teste exato de incidência nos segmentos finitos implementado; CI pendente.
- **AH.7.837 — retificação:** a CI `53192304982` passou para 214 raízes, mas zero de determinante é apenas candidato de alinhamento com a reta suporte, não contato nos segmentos finitos. O rótulo foi corrigido; nova CI `53192620454` pendente.
- **AH.7.836 — TN-V-008:** CI `53192411352` aprovada; 217 amostras racionais em células complementares preservaram um cruzamento próprio por par. Resultado pontual, não certificado de isotopia.
- **AH.7.838 — TN-V-008:** agrupador exato de instantes algébricos simultâneos implementado; CI e interpretação geométrica pendentes.
- **AH.7.837 — TN-V-008:** implementada classificação exata local de eventos algébricos por sinais racionais certificados; compatibilidade global e CI pendentes.
- **AH.7.836 — TN-V-008:** implementado teste exato por amostras racionais das células entre eventos; não constitui ainda certificado de isotopia.
- **AH.7.835 — TN-V-008:** adicionada rotina de isolamento exato das raízes dos polinômios de evento da candidata PL; classificação geométrica e homologação da CI pendentes.
- **AH.7.834 — TN-V-008:** formulada candidata PL com extremos fixos no disco-modelo comum e reduzidos os eventos de cruzamento a polinômios racionais de grau ≤2. Classificação de raízes e certificação de isotopia pendentes. Verificador: verificadores/tn_v_008_semialgebraic_candidate.py.
- **AH.7.833 — TN-V-008:** transporte PL exato das seis poligonais para um disco-modelo comum, com subdivisão em todas as mudanças de triângulo e coordenadas baricêntricas racionais. Um cruzamento por par em cada estado transportado; isotopia intermediária ainda aberta. Verificador: verificadores/tn_v_008_common_disk_transport.py.
- **AH.7.832 — TN-V-008:** construídos dois colares poligonais simples de 18 vértices ancorados nos seis extremos reais do SVG; cartas PL por leques para um disco-modelo comum, preservando (R_B,R_A,R_C,L_B,L_A,L_C). Segmentos internos contidos e fronteira tocada apenas nos extremos. Sem isotopia entre os fios ainda. Verificador: verificadores/tn_v_008_pl_collar_charts.py; diário AH.7.832.
- [AH.7.677-C15 — triângulos e mistura de graus nos grafos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-677-c15-triangulos-mistura-graus-grafos-2027-01-01.md) — transportado: 34 triângulos, transitividade 0,61818; padrão: 465 triângulos, transitividade 0,65740. CI `53095673426` aprovada. Invariantes dos grafos finitos, sem conclusão topológica global.

- [AH.7.676-C15 — auditoria independente por determinantes de Cramer — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-676-c15-auditoria-independente-cramer-2027-01-01.md) — reproduz por aritmética racional exata os grafos da AH.675: transportado 48/30 e padrão 31/156 nós/arestas; histogramas de graus e multiplicidades dos testemunhos coincidem. CI `53094927376` aprovada. Escopo finito, sem conclusão topológica global.

- [AH.7.675-C15 — invariantes dos grafos de adjacência e imagens sob 384 isometrias — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-675-c15-invariantes-grafo-adjacencia-isometrias-2027-01-01.md) — corrige AH.657: fronteira herdada tinha órbita 16/estabilizador 24 e a contagem de arestas usava metade dos vértices. Com a fronteira correta do cubo: transportada 48 nós/30 arestas; padrão 31/156; 384 imagens distintas e estabilizador 1 para cada grafo. CI `53093932108` aprovada. Escopo finito, sem conclusão topológica global.\n- [AH.7.674-C15 — perfis locais de graus e vizinhança da articulação — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-674-perfis-locais-graus-articulacao-2027-01-01.md) — padrão: articulação do tipo vértice, grau 7, adjacente a hiperplanos de graus 1, 5, 13, 35, 50, 51 e 76; hiperplano de grau 1 forma a ponte. Transportada: um bloco biconexo com 18 hiperplanos e 126 vértices. CI `53092412569` aprovada. Perfis relativos aos grafos finitos de incidência.\n- [AH.7.673-C15 — pontos de articulação, pontes e blocos biconexos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-673-articulacoes-pontes-blocos-biconexos-2027-01-01.md) — componente principal transportada: 144 nós/581 arestas, 0 articulações, 0 pontes, 1 bloco biconexo; padrão: 183 nós/768 arestas, 1 articulação (grau 7), 1 ponte, 2 blocos. CI `53091651442` aprovada. Resultado relativo aos grafos finitos de incidência, não ao complemento topológico do arranjo.\n- [AH.7.672-C15 — certificados locais de componentes e vizinhanças de incidência — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-672-certificados-locais-incidencia-2027-01-01.md) — componente não trivial: transportada 18 planos/126 vértices/581 arestas; padrão 28/155/768. Hiperplanos isolados: 38 e 8. 4-ciclos: 5.114 e 8.171. CI `53090591572` aprovada. Isolamento é relativo à lista finita de vértices, não à interseção geométrica com o domínio.\n- [AH.7.671-C15 — invariantes dos grafos bipartidos de incidência — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-671-invariantes-grafos-incidencia-2027-01-01.md) — grafos não isomorfos: transportado 182 nós/581 arestas/39 componentes; padrão 191 nós/768 arestas/9 componentes. Refinamento conjunto 1-WL estabiliza em 6 rodadas e difere. CI `53089985463` aprovada. Resultado restrito aos grafos finitos de incidência definidos no domínio adaptado; não implica não equivalência topológica global.\n- [AH.7.670-C15 — invariância exata de incidência sob transformações afins — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-670-c15-incidencia-afim-exata-2027-01-01.md) — 12 transformações racionais invertíveis; incidências exatas preservadas: 581 na família transportada e 768 na padrão. CI `53088677072` aprovada. Domínio, pontos e hiperplanos são transformados simultaneamente; não confundir com recorte em domínio fixo.\n- [AH.7.669-C15 — distinção entre invariantes métricos e projetivos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-669-c15-invariantes-metricos-projetivos-2027-01-01.md) — seis cisalhamentos racionais preservam a disjunção projetiva (5 e 2 direções), mas alteram o ângulo euclidiano mínimo; CI `53088072965` aprovada. Ângulo inicial 0,364789907288 rad; sob cisalhamentos, valores entre 0,137983499344 e 0,612554738339 rad.\n- [AH.7.668-C15 — separação direcional sob cisalhamentos racionais — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-668-c15-separacao-direcional-cisalhamentos-racionais-2027-01-01.md) — 5.184 matrizes unimodulares inteiras testadas; 5 direções transportadas e 2 padrão permanecem disjuntas. A disjunção geral sob `GL(4,Q)` decorre da bijeção projetiva induzida por `A^{-T}`. CI `53087494708` aprovada. Não implica invariância de margens/offsets nem equivalência topológica.\n- [AH.7.667-C15 — invariância das margens de separação sob isometrias do cubo adaptado — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-667-c15-invariancia-margens-separacao-isometrias-cubo-2027-01-01.md) — 384 isometrias assinadas preservam os histogramas de lados (transportado 36 acima/2 abaixo; padrão 8 acima) e os multiconjuntos exatos de margens; mínimo 1/2 em ambos. CI `53086936304` aprovada após correção para coordenadas do cubo parâmetro.\n- [AH.7.666-C15 — estabilidade da separação direcional sob isometrias do cubo — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-666-c15-estabilidade-direcional-isometrias-cubo-2027-01-01.md) — as 384 permutações assinadas de coordenadas preservam 5 direções transportadas, 2 padrão e interseção vazia. CI `53086356894` aprovada. Invariância restrita às isometrias do cubo, sem extrapolação a transformações afins gerais.\n- [AH.7.665-C15 — comparação exata de direções e offsets dos hiperplanos excluídos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-665-c15-comparacao-direcoes-offsets-hiperplanos-excluidos-2027-01-01.md) — as 5 direções excluídas transportadas e as 2 padrão são disjuntas após normalização racional (incluindo escala e troca de sinal); não há offsets comuns a comparar. CI `53086128973` aprovada. Escopo restrito ao cubo adaptado.\n- [AH.7.664-C15 — classes de direções paralelas dos hiperplanos excluídos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-664-c15-classes-direcoes-paralelas-hiperplanos-excluidos-2027-01-01.md) — 38 hiperplanos transportados em 5 classes paralelas (2, 6, 8, 10, 12) e 8 padrão em 2 classes (2, 6); nenhuma classe ocupa ambos os lados; margem mínima 1/2. CI `53085725312` aprovada após correção do relatório. Escopo: cubo adaptado, sem conclusão topológica global.\n- [AH.7.659-C15 — multiplicidades de incidência após deduplicação geométrica — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-659-c15-multiplicidades-incidencia-deduplicadas-2027-01-01.md) — nos 67 vértices comuns, Δ=m_transportado−m_padrão tem histograma {-3:5, -2:13, -1:23, 0:23, 1:3}; apenas 3 gaps positivos, 23 nulos e 41 negativos. Substitui a interpretação geométrica de AH.641–649 baseada em registros brutos. CI `53083993580` aprovada.
> **Correção geométrica AH.659:** após deduplicar hiperplanos, o histograma assinado de Δ nos 67 vértices comuns é {-3:5, -2:13, -1:23, 0:23, 1:3}, não a distribuição de AH.644/AH.649 baseada em registros. AH.641–649 ficam superadas para multiplicidades geométricas; AH.653–655 seguem restritas a fingerprints/vizinhanças de registros. Ver [AH.659](diario_de_pesquisa/etapa-583cz3ah7-659-c15-multiplicidades-incidencia-deduplicadas-2027-01-01.md); CI `53083993580` aprovada.

- [AH.7.658-C15 — auditoria de deduplicação geométrica dos hiperplanos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-658-c15-auditoria-deduplicacao-geometrica-2027-01-01.md) — a deduplicação reduz 64/38 registros a 56/36 hiperplanos distintos, sem alterar os conjuntos de vértices (126/155; 67 comuns); as multiplicidades são recalculadas. CI `53083609535` aprovada. Resultados AH.641–649 e assinaturas AH.653–655 ficam limitados à representação por registros até auditoria específica.
> **Ressalva metodológica (AH.658-C15):** hiperplanos representados por equações proporcionais devem ser deduplicados antes de contar incidências. Os conjuntos de vértices de AH.640 permanecem 126/155, com 67 comuns, mas as multiplicidades de AH.641–649 precisam de recálculo geométrico. AH.653–655 classificam registros de equações, não necessariamente hiperplanos geométricos distintos. Ver [AH.658](diario_de_pesquisa/etapa-583cz3ah7-658-c15-auditoria-deduplicacao-geometrica-2027-01-01.md); CI `53083609535` aprovada.

- [AH.7.657-C15 — grafo exato de interseção dos hiperplanos no domínio — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-657-c15-grafo-interseccao-hiperplanos-dominio-2027-01-01.md) — após deduplicação, 48 hiperplanos internos transportados e 28 padrão; grafos com 24 e 14 arestas, respectivamente, e histogramas de graus distintos. CI `53083510648` aprovada. Invariante finito, sem conclusão topológica global.
- [AH.7.656-C15 — classes paralelas e offsets afins exatos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-656-c15-classes-paralelas-offsets-afins-exatos-2027-01-01.md) — após normalização racional, 64 registros transportados representam 56 hiperplanos distintos (8 redundantes) em 6 direções; 38 registros padrão representam 36 hiperplanos (2 redundantes) em 9 direções. CI `53083496713` aprovada. AH.653–655 ficam sob auditoria quanto à interpretação geométrica das incidências.
- [AH.7.655-C15 — vizinhanças completas dos hiperplanos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-655-c15-vizinhos-completos-hiperplanos-2027-01-01.md) — mesmo usando todos os vértices (126 transportado, 155 padrão), persistem classes de vizinhança {1:10,2:8,38:1} e {1:26,2:2,8:1}; CI `53083113162` aprovada. Incidência em vértices não distingue todos os hiperplanos.
- [AH.7.654-C15 — classes de vizinhança dos hiperplanos na incidência colorida — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-654-c15-classes-vizinhos-hiperplanos-incidencia-colorida-2027-01-01.md) — entre os 64 hiperplanos transportados, 19 vizinhanças nos 67 vértices comuns; entre os 38 padrão, 29. Classes repetidas deixam permutações residuais possíveis; CI `53082839167` aprovada. Não é cálculo do grupo de automorfismos completo.
- [AH.7.653-C15 — assinaturas combinatórias de incidência — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-653-c15-assinaturas-combinatorias-incidencia-2027-01-01.md) — as 67 interseções de vértices têm fingerprints exatos distintos (67 singletons); graus de hiperplanos distintos nos dois arranjos. CI `53082488373` aprovada. Não identifica órbitas nem prova trivialidade do grupo de automorfismos.
- [AH.7.650-C15 — estabilizador por isometrias do hipercubo para os gaps — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-650-c15-estabilizador-simetrias-hipercubo-gaps-2027-01-01.md) — enumera as 384 isometrias do hipercubo adaptado; apenas a identidade preserva o conjunto dos 67 vértices comuns, e também preserva Δ; CI `53080824514` aprovada. Resultado finito, sem conclusão topológica global.
- [AH.7.649-C15 — gap assinado exato por assinatura de fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-649-c15-gap-assinado-por-assinatura-fronteira-2027-01-01.md) — cruza as 47 assinaturas exatas com os valores inteiros de Δ nos 67 vértices comuns; reconcilia o histograma assinado (-1:1, 0:9, 1:17, 2:25, 3:15); CI `53080283648` aprovada. Escopo finito, sem conclusão topológica global.
- [AH.7.648-C15 — valores exatos do gap por codimensão de fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-648-c15-valores-exatos-gap-codimensao-2027-01-01.md) — histogramas assinados exatos em 67 vértices; corrige a distribuição absoluta de AH.644 para 0:9, 1:18, 2:25, 3:15; CI `53080010663` aprovada. Escopo finito, sem conclusão topológica global.\n- [AH.7.647-C15 — agregação por codimensão de fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-647-c15-agregacao-codimensao-fronteira-2027-01-01.md) — entre 67 vértices comuns, codimensões 0–4 contêm respectivamente 3, 12, 25, 20 e 7 vértices; gap negativo único na codimensão 3; CI `53079710608` aprovada. Escopo finito, sem conclusão topológica global.\n- [AH.7.646-C15 — partição disjunta por assinatura exata de fronteira e sinal do gap — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-646-c15-particao-assinatura-fronteira-gap-2027-01-01.md) — classifica sem sobreposição os 67 vértices comuns em 47 assinaturas: 57 gaps positivos, 9 nulos e 1 negativo; CI `53079197430` aprovada. Escopo finito, sem conclusão topológica global.\n- [AH.7.645-C15 — perfis assinados de diferença de multiplicidade em cada face adaptada — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-645-c15-perfis-face-diferenca-multiplicidade-2027-01-01.md) — perfis exatos nas oito faces: sinal positivo em todas; o único vértice negativo pertence a três faces; contagens por face sobrepostas; CI `53078963918` aprovada. Escopo finito, sem conclusão topológica global.\n- [AH.7.644-C15 — distribuição exata das diferenças de multiplicidade por estrato de fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-644-c15-distribuicao-diferencas-multiplicidade-estratos-2027-01-01.md) — nos 67 vértices comuns, 57 têm multiplicidade maior no scaffold transportado, 9 igual e 1 menor; diferenças absolutas 0/1/2/3 ocorrem 9/17/25/16 vezes; CI `53078711365` aprovada. Resultado finito, sem conclusão topológica global.\n- [AH.7.643-C15 — cruzamento entre estratos de fronteira e multiplicidades de incidência — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-643-c15-cruzamento-estratos-fronteira-multiplicidades-2027-01-01.md) — tabela cruzada dos 67 vértices comuns: 9 multiplicidades iguais e 58 diferentes, discriminadas por 0–4 faces de fronteira incidentes; CI `53078413373` aprovada. Resultado finito, sem conclusão topológica global.
- [AH.7.642-C15 — estratos de fronteira dos vértices comuns — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-642-c15-estratos-fronteira-vertices-comuns-2027-01-01.md) — dos 67 vértices comuns, 3 são interiores e 64 estão na fronteira; histograma por 0–4 faces incidentes certificado pela CI `53078179128`. Classificação finita, sem conclusão topológica global.
- [AH.7.641-C15 — multiplicidades de incidência nos vértices comuns — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-641-c15-multiplicidades-incidencia-vertices-comuns-2027-01-01.md) — entre 67 vértices comuns, apenas 9 preservam a multiplicidade de incidência e 58 diferem; histograma exato certificado pela CI `53077945437`. Resultado local e finito, sem conclusão topológica global.
- [AH.7.640-C15 — comparação exata dos vértices de posto quatro — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-640-c15-comparacao-vertices-posto-quatro-2027-01-01.md) — 126 vértices no scaffold transportado e 155 no padrão M3, com 67 comuns; perfis de multiplicidade também diferem. CI `53077642992` aprovada; resultado finito, sem conclusão topológica global.
- [AH.7.639-C15 — comparação exata dos hiperplanos afins recortados — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-639-c15-comparacao-hiperplanos-recortados-2027-01-01.md) — compara pares (normal, nível) no domínio adaptado: 56 hiperplanos transportados, 30 padrão M3 e apenas 3 comuns; CI `53077246730` aprovada. Resultado finito, sem conclusão topológica global.
- [AH.7.638-C15 — comparação exata dos scaffolds de normais — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-638-c15-comparacao-scaffolds-normais-2027-01-01.md) — (P^{-T}) transforma o scaffold de M2 em 6 direções não orientadas; o scaffold padrão M3 também tem 6, mas compartilha apenas 1 direção com o transportado (5 exclusivas em cada conjunto); CI `53077161415` aprovada. Compara direções, não prova equivalência topológica global.
- [AH.7.637-C15 — enumeração com o scaffold de hiperplanos transportado por P — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-637-c15-enumeracao-scaffold-transportado-p-2027-01-01.md) — aplica (P^{-T}) aos normais e recupera exatamente os 1.086 segmentos transportados, sem ausentes ou adicionais; CI `53077039992` aprovada. Confirma covariância da enumeração finita com scaffold transportado, não equivalência topológica global.
- [AH.7.636-C15 — enumeração independente de M3 no paralelepípedo adaptado por P — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-636-c15-enumeracao-m3-dominio-p-adaptado-2027-01-01.md) — auditoria negativa com aritmética racional exata: 1.086 segmentos M2 transportados versus 992 segmentos M3 enumerados, com 960 ausentes e 866 adicionais; a diferença decorre do *scaffold* padrão de direções não ser transportado por P, sem implicar não-equivalência topológica; homologada (CI `53076753497`).
- [AH.7.635-C15 — transporte exato para o domínio fundamental adaptado por P — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-635-c15-transporte-dominio-adaptado-p-2027-01-01.md) — transporta 1.086 segmentos de M2 e 2.172 germes para P([0,1]^4), preservando 96 classes de vértices e as assinaturas locais; homologada computacionalmente (CI `53076302690`). Não é enumeração independente completa de M3 no paralelepípedo nem prova equivalência topológica global.
- [AH.7.634-C15 — auditoria da enumeração cúbica sob a conjugação afim M2–M3 — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-634-c15-transporte-germes-conjugacao-m2-m3-2027-01-01.md) — confirma a conjugação integral dos pares (H,a), mas a enumeração de segmentos recortada no cubo padrão não é equivariante sob P; discrepância reproduzida na CI `53076116884`; não implica não equivalência topológica.
- [AH.7.633-C15 — compatibilidade translacional da conjugação afim no toro — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-633-c15-compatibilidade-translacional-afim-2027-01-01.md) — acrescenta a condição \(Aa\u2261a\pmod 2\) aos filtros de rede e holonomia de AH.632; verifica a família de sete matrizes; somente a identidade passa pelos filtros de rede, holonomia e translação afim nos três modelos; homologada computacionalmente (CI `53075677998`).
- [AH.7.632-C15 — critério de descida à estrutura toroidal: rede e holonomia linear — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-632-c15-descida-toro-rede-holonomia-2027-01-01.md) — entre sete matrizes, três preservam a rede \(\mathbb Z^4\), mas apenas a identidade comuta com H nos três modelos; homologada computacionalmente (CI `53075427096`); a parte translacional afim permanece aberta.
- [AH.7.631-C15 — invariância do grafo de candidatos sob uma família ampliada de GL(4,Q) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-631-c15-invariancia-familia-gl4q-2027-01-01.md) — sete matrizes racionais invertíveis, incluindo escala, reflexão, permutação e determinantes não unitários; 3 modelos, 9.024 germes e 21 comparações; homologada computacionalmente (CI `53075105182`).
- [AH.7.630-C15 — invariância sob mudanças lineares racionais de coordenadas — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-630-c15-invariancia-linear-coordenadas-candidatos-2027-01-01.md) — invariância do grafo de candidatos verificada sob identidade e quatro cisalhamentos racionais invertíveis; homologada computacionalmente (CI `53074847241`); não cobre equivalência topológica global.
- [AH.7.629-C15 — invariância do grafo local de candidatos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-629-c15-invariancia-grafo-candidatos-locais-2027-01-01.md) — testa invariância sob permutações de registros e reescalas racionais positivas dos germes; homologada (CI 53074603333).
- [AH.7.628-C15 — estrutura de emparelhamento dos candidatos locais — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-628-c15-emparelhamento-parcial-candidatos-locais-2027-01-01.md) — testa quando a relação de raios opostos forma emparelhamento parcial; homologada (CI 53074175658); sem interpretação topológica automática.
- [AH.7.627-C15 — classificação de candidatos locais de continuação — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-627-c15-classificacao-candidatos-continuidade-local-2027-01-01.md) — classifica germes com zero, um ou múltiplos parceiros em raio oposto; homologada (CI 53074079215); candidato combinatório não equivale a continuação topológica.
- [AH.7.626-C15 — reconstrução dos germes locais no quociente finito — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-626-c15-reconstrucao-germes-locais-quociente-2027-01-01.md) — compara assinaturas de pares de germes por vértice com a construção direta de AH.613; homologada (CI 53073970138); sem alegação de link local completo.
- [AH.7.625-C15 — reconstrução de incidências de extremidade no quociente finito — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-625-c15-reconstrucao-incidencias-extremidade-quociente-2027-01-01.md) — preserva identidade de aresta e slot para reconstruir classes de extremidade no toro; homologada (CI 53073904739); sem alegação de completude global.
- [AH.7.624-C15 — recuperação de dados intervalares com informação enriquecida — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-624-c15-recuperacao-dados-intervalares-enriquecidos-2027-01-01.md) — testa reconstrução do multiconjunto de intervalos orientados a partir de extremos e orientação; homologada (CI 53073847145); não reconstrói incidências toroidais.
- [AH.7.623-C15 — representações finitas distintas da mesma união — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-623-c15-representacoes-equivalentes-uniao-2027-01-01.md) — compara subdivisões racionais e duplicações exatas que preservam a união, mas alteram a representação; homologada (CI 53073765653).
- [AH.7.622-C15 — invariância da união sob acréscimos redundantes — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-622-c15-invariancia-uniao-acrescimos-redundantes-2027-01-01.md) — testa subintervalos interiores e duplicatas exatas; homologada (CI 53073713723); separa invariância da união de multiplicidades combinatórias.
- [AH.7.621-C15 — certificados exatos de incidência das componentes finitas — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-621-c15-certificados-incidencia-componentes-finitas-2027-01-01.md) — atribuição única de intervalos, testemunhos racionais dos extremos e lacunas estritas; homologada (CI 53073636554).
- [AH.7.620-C15 — independência da ordem na saturação finita — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-620-c15-independencia-ordem-saturacao-finita-2027-01-01.md) — compara a partição final sob seis ordenações determinísticas dos intervalos; homologada (CI 53073537241); não prova saturação global.
- [AH.7.619-C15 — estabilidade monotônica sob refinamento finito — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-619-c15-estabilidade-refinamento-finito-2027-01-01.md) — corrigida após contraexemplo: componentes antigas não se dividem, mas novas componentes disjuntas podem surgir; homologada após correção (CI 53073609863).
- [AH.7.618-C15 — comparação de assinaturas finitas entre modelos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-618-c15-comparacao-assinaturas-modelos-2027-01-01.md) — compara fingerprints racionais das classes de suporte de M1, M2 e M3; homologada (CI 53073397693); não constitui classificação topológica.
- [AH.7.617-C15 — certificados canônicos das componentes finitas — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-617-c15-certificados-canonicos-componentes-2027-01-01.md) — define assinaturas invariantes por âncora com partição, comprimentos de componentes, lacunas e segmentos; extremos absolutos dependem do corte; homologada após correção (CI 53073355614).
- [AH.7.616-C15 — invariância sob mudança de representante da reta suporte — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-616-c15-invariancia-representante-suporte-2027-01-01.md) — compara componentes, lacunas e partições de segmentos sob âncoras alternativas e translações equivalentes; homologada (CI 53073216137).
- [AH.7.615-C15 — transitividade da continuação por contato de intervalos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-615-c15-transitividade-continuacao-intervalos-2027-01-01.md) — compara componentes do grafo de contato com a união maximal finita dos intervalos, usando aritmética racional exata; homologada (CI 53073158004).
- [AH.7.614-C15 — reconciliação entre germes locais e uniões de intervalos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-614-c15-reconciliacao-germes-intervalos-2027-01-01.md) — testa toque exato para raios opostos e sobreposição positiva para germes no mesmo raio, após alinhamento por translações inteiras; homologada (CI 53073089021).
- [AH.7.613-C15 — orientação local dos germes em vértices do quociente — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-613-c15-orientacao-local-germes-2027-01-01.md) — classifica pares de germes em raios opostos, mesmo raio ou direções não colineares, com aritmética racional exata; homologada (CI 53073047821).
- [AH.7.612-C15 — invariância afim das incidências de extremidade — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-612-c15-invariancia-afim-incidencias-extremidade-2027-01-01.md) — transporta segmentos, slots e classes toroidais dos extremos de componentes; CI falhou; não homologada.
- [AH.7.611-C15 — compatibilidade das extremidades e incidências no quociente — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-611-c15-incidencias-extremidades-componentes-2027-01-01.md) — rastreia extremos das componentes finitas a incidências (segmento, slot) no toro; homologada (CI 53073047804); não prova links locais completos nem estrutura CW global.
- [AH.7.610-C15 — maximalidade das componentes de união de intervalos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-610-c15-maximalidade-componentes-intervalos-2027-01-01.md) — certifica componentes maximais apenas na união finita de intervalos enumerados; CI pendente; não implica maximalidade global de arestas no toro.
- [AH.7.609-C15 — compatibilidade dos levantamentos e filtragem de falsas concatenações — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-609-c15-compatibilidade-levantamentos-concatenacao-2027-01-01.md) — classifica pares de germes por compatibilidade direcional após alinhamento por translação inteira; homologação condicionada à CI; não certifica maximalidade global.
- [Etapa AH.7.567-C15 — equações lineares exatas e bases explícitas de H² — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-567-c15-bases-explicitas-h2-2026-12-31.md) — determina sistemas lineares das tuplas válidas, subespaços de gauge e bases do quociente em dimensões 6/4/4; homologada (CI `53063813698`).
- [Etapa AH.7.566-C15 — classificação das extensões centrais por C₂ e identificação com H² — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-566-c15-extensoes-centrais-cohomologia-2026-12-31.md) — demonstra a bijeção entre órbitas do ansatz e \(H^2(\Gamma_i;\mathbb F_2)\), para extensões centrais por C₂; homologada (CI `53063565681`).
- [Etapa AH.7.565-C15 — núcleo da ação de mudança de levantamento e estabilizadores de gauge — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-565-c15-nucleo-acao-gauge-2026-12-31.md) — determina os núcleos exatos da ação finita: dimensão 3 em M1 e dimensão 2 em M2/M3; explica as contagens 64, 16 e 16 de órbitas. Homologada computacionalmente no escopo finito (CI `53063154828`).
- [Etapa AH.7.564-C15 — auditoria de órbitas de gauge e estabilizadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-564-c15-orbitas-gauge-estabilizadores-2026-12-31.md) — homologada computacionalmente no ansatz finito (CI `53062857853`).
- [Etapa AH.7.563-C15 — recomputação dos padrões de estabilizadores com kernel corrigido — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-563-c15-recomputacao-padroes-estabilizadores-kernel-corrigido-2026-12-31.md).
- [Etapa AH.7.562-C15 — correção do termo central de ordenação no transporte M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-562-c15-correcao-termo-central-ordenacao-transporte-m2-m3-2026-12-31.md).
- [Etapa AH.7.561-C15 — regressão consolidada da naturalidade M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-561-c15-regressao-consolidada-naturalidade-m2-m3-2026-12-31.md).
- [Etapa AH.7.560-C15 — transporte integral bidirecional M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-560-c15-transporte-integral-bidirecional-m2-m3-2026-12-31.md) — certifica separadamente a equivalência em \(GL(4,\mathbb Z)\) e o transporte da base-kernel.
- [Etapa AH.7.559-C15 — auditoria integrada da cadeia de transporte M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-559-c15-auditoria-integrada-transporte-m2-m3-2026-12-31.md) — reexecuta a cadeia corrigida AH.553–558.
- [Etapa AH.7.558-C15 — covariância dos estabilizadores sob o transporte M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-558-c15-covariancia-estabilizadores-transporte-m2-m3-2026-12-31.md) — compara subgrupos em coordenadas compatíveis com a base saturada.
- [Etapa AH.7.557-C15 — recomputação dos estabilizadores com a base saturada de M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-557-c15-recomputacao-estabilizadores-base-saturada-m3-2026-12-31.md) — recalcula frequências sem reutilizar a base anterior de índice 3.
- [Etapa AH.7.556-C15 — correção da base integral de M3 e transporte do estabilizador — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-556-c15-correcao-base-integral-m3-transporte-estabilizador-2026-12-31.md) — corrige a base não saturada de M3, de índice 3, e registra os impactos nas auditorias de transporte.
- [Etapa AH.7.555-C15 — covariância das mudanças de levantamento central — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-555-c15-covariancia-levantamentos-centrais-m2-m3-2026-12-31.md) — fórmula \(r_2=P^Tr_3\pmod2\) e verificação da compatibilidade com a conjugação M2–M3.
- [Etapa AH.7.554-C15 — naturalidade das mudanças de seção sob a conjugação M2–M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-554-c15-naturalidade-mudancas-secao-m2-m3-2026-12-31.md) — lema de naturalidade e verificador de compatibilidade com mudanças de seção.
- [Etapa AH.7.553-C15 — transporte dos parâmetros centrais entre M2 e M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-553-c15-transporte-parametros-centrais-m2-m3-2026-12-31.md) — teste exaustivo do transporte de \((c,b,q)\) induzido pela conjugação de AH.552; homologação condicionada à CI.
- [Etapa AH.7.552-C15 — conjugação unimodular explícita entre M2 e M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-552-c15-conjugacao-unimodular-m2-m3-2026-12-31.md) — apresenta P em GL(4,Z) que transporta (H_M2,a_M2) para (H_M3,a_M3).
- [Etapa AH.7.551-C15 — obstrução de equivalência integral módulo 2 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-551-c15-obstrucao-equivalencia-integral-mod2-2026-12-31.md) — separa M1 de M2 e M3 por obstrução módulo 2; M2 versus M3 permanece aberto.
- [Etapa AH.7.550-C15 — equivalência integral entre M1, M2 e M3 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-550-c15-equivalencia-integral-modelos-2026-12-31.md) — compara invariantes integrais e procura testemunhas unimodulares.
- [Etapa AH.7.549-C15 — invariância por mudança de base do núcleo — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-549-c15-invariancia-base-nucleo-2026-12-31.md) — separa cardinalidades intrínsecas dos rótulos de coordenadas.
- [Etapa AH.7.548-C15 — auditoria integrada dos núcleos e estabilizadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-548-c15-auditoria-integrada-nucleos-estabilizadores-2026-12-31.md) — consolida os núcleos inteiros, os cinco padrões de estabilizador e a invariância por levantamentos centrais.
- [Etapa AH.7.547-C15 — padrões de subgrupos realizados — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-547-c15-padroes-subgrupos-realizados-2026-12-31.md) — enumera os cinco subgrupos abstratos de F2² e audita quais aparecem no ansatz C15.
- [Etapa AH.7.546-C15 — órbitas dos estabilizadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-546-c15-orbitas-estabilizadores-mudancas-levantamento-2026-12-31.md) — mostra que as 16 mudanças de levantamento preservam cada estabilizador como conjunto no ansatz, embora permutem representantes centrais.
- [Etapa AH.7.545-C15 — transporte do estabilizador — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-545-c15-transporte-estabilizador-mudanca-levantamento-2026-12-31.md) — deriva o transporte por mudanças centrais dos levantamentos e separa-o da mudança da seção externa.
- [Etapa AH.7.544-C15 — subgrupos do estabilizador — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-544-c15-subgrupos-estabilizador-levantamentos-2026-12-31.md) — classifica a estrutura de subgrupo dos resíduos e distingue estabilização de transporte por mudanças de levantamento.
- [Etapa AH.7.543-C15 — redução exata do estabilizador da seção — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-543-c15-reducao-exata-estabilizador-secao-2026-12-31.md) — combina a rede integral de AH.542 com as condições de centralidade e coordenada central.
- [Etapa AH.7.542-C15 — núcleo inteiro de I+H — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-542-c15-nucleo-inteiro-identidade-mais-H-2026-12-31.md) — calcula as redes integrais completas que satisfazem a condição vetorial do estabilizador.
- [Etapa AH.7.541-C15 — estabilizador da seção normalizada — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-541-c15-estabilizador-secao-normalizada-2026-12-31.md) — caracteriza as mudanças \(x\in Z(N_c)\) com \(x\varphi(x)=1\) e distingue essa ação das mudanças de levantamento dos geradores.
- [Etapa AH.7.540-C15 — mudança de seção e transformação do sistema de fatores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-540-c15-mudanca-secao-transformacao-sistema-fatores-2026-12-31.md) — deriva \(u'=x\varphi(x)u\), \(\varphi'=\operatorname{Inn}(x)\varphi\) e distingue equivalência de extensões de cohomologia ordinária.
- [Etapa AH.7.539-C15 — construção por sistema de fatores e associatividade — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-539-c15-construcao-sistema-fatores-associatividade-2026-12-31.md) — constrói a extensão por \(C_2\) a partir de \(\varphi\) e \(u=z^qt^a\), com associatividade reduzida às condições de compatibilidade.
- [Etapa AH.7.538-C15 — ação quadrada e invariância do elemento de quadrado — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-538-c15-acao-quadrada-invariancia-elemento-quadrado-2026-12-31.md) — auditoria de \(\varphi^2=\operatorname{Inn}(t^a)\), \(\varphi(t^a)=t^a\) e fixação de \(z^qt^a\), no conjunto de parâmetros relacionalmente admissíveis.
- [Etapa AH.7.537-C15 — automorfismo integral e extensão global das relações — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-537-c15-automorfismo-integral-extensao-global-2026-12-31.md) — verifica \(H\in GL_4(\mathbb Z)\), \(H^2=I\), \(Ha=a\) e a preservação dos comutadores para os parâmetros do ansatz; a atribuição nos geradores estende-se a automorfismo de \(N_c\).
- [Etapa AH.7.536-C15 — identidade de cociclo por associatividade da extensão — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-536-c15-identidade-cociclo-associatividade-extensao-2026-12-31.md) — formula o lema estrutural que transforma a associatividade da extensão de classe dois na identidade de 2-cociclo; a conclusão é condicional e não classifica todas as classes de H².
- [Etapa AH.7.454-C15 — distinção integral dos três grupos de Bieberbach — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-454-c15-distincao-grupos-bieberbach-2026-12-31.md) — os três grupos sem torção são dois a dois não isomorfos; índices integrais de holonomia 1, 2 e 6. Verificador: verificadores/ah7454_c15_bieberbach_distinction.py.
- [Etapa AH.7.453-C15 — classes de extensão sem torção e grupos de Bieberbach — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-453-c15-torcao-extensoes-h2-2026-12-31.md) — exatamente 3 das 16 classes de H² são torsion-free; cada uma tem subgrupo de translações T≅Z⁴ normal maximal abeliano, holonomia efetiva C₂ e realiza uma variedade compacta plana de dimensão 4. Não implica realização em L(15,1). Verificador: verificadores/ah7453_c15_extension_torsion.py.
- [Etapa AH.7.452-C15 — representantes de extensão das classes de H² — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-452-c15-extensoes-grupo-h2-whitehead-2026-12-31.md) — constrói quatro extensões abstratas de G por L que representam uma base de H²(G,L)≅(Z/2)⁴; não há ainda realização por variedades ou autoequivalências lens. Verificador: verificadores/ah7452_c15_h2_extensions.py.
- [Etapa AH.7.451-C15 — cohomologia baixa, invariantes e coinvariantes de Whitehead — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-451-c15-cohomologia-baixa-invariantes-coinvariantes-2026-12-31.md) — para G={1,4,11,14}, calcula H⁰≅Z², H¹≅Z/2, H²≅(Z/2)⁴ e coinvariantes L_G≅Z²⊕Z/2. As classes de H² ainda não têm realização geométrica demonstrada. Verificador: verificadores/ah7451_c15_whitehead_cohomology.py.
- [Etapa AH.7.450-C15 — cohomologia integral do cociclo de Whitehead — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-450-c15-cohomologia-cociclo-whitehead-2026-12-31.md) — calcula H¹(G,Wh(C₁₅))≅Z/2 para G={1,4,11,14}; o cociclo geométrico v=(0,−2,0,3) é cobordo, pois v=(I−M₄)(0,−1,0,0). A classe não trivial é representada por (1,0,−1,0). Verificador: verificadores/ah7450_c15_whitehead_h1.py. Desambigua AH.7.450-C21 e outros registros.
- [Etapa AH.7.449-C15 — ação dos multiplicadores em Wh(C₁₅) e cociclo da torção — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-449-c15-acao-automorfismo-cociclo-whitehead-2026-12-31.md) — matriz M₄=[[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,3,0,1]], M₄²=I e M₄τ₄=−τ₄; as 16 identidades de cociclo são verificadas exatamente. Verificador: verificadores/ah7449_c15_whitehead_automorphism_cocycle.py.
- [Etapa AH.7.446-C15 — base integral de Whitehead e coordenadas da unidade residual — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-446-c15-base-integral-whitehead-coordenadas-residual-2026-12-31.md) — determina uma base integral (V₁,V₂,V₃,V₄) de Wh(C₁₅) e prova U₄=V₂²V₄⁻³; assim [F₃⁽⁴⁾]=(0,2,0,−3) e seu inverso tem coordenadas (0,−2,0,3). Verificador: verificadores/ah7446_c15_whitehead_integral_basis.py.
- [AH.7.447-C15 — comparação das torções nas duas órbitas de multiplicadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-447-c15-comparacao-torcoes-multiplicadores-2026-12-31.md) — para as autoaplicações de grau +1 de L(15,1), τ₁=τ₁₄=0 e τ₄=τ₁₁=(0,−2,0,3) na base integral de Wh(C₁₅); as duas órbitas de sinal têm torções distintas.

- [AH.7.448-C15 — significado topológico da torção nas autoequivalências de L(15,1) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-448-c15-significado-topologico-torcao-homotopia-simplicidade-2026-12-31.md) — separa quatro classes homotópicas em duas órbitas de sinal; {1,14} contém homeomorfismos e tem torção zero, enquanto {4,11} não contém homeomorfismos e tem torção (0,−2,0,3), não simples e de ordem infinita.

- [AH.7.449 — órbitas aritméticas dos multiplicadores em ordem ímpar — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-449-orbitas-aritmeticas-multiplicadores-ordem-impar-2026-12-31.md) — prova que, para n ímpar, há 2^ω(n) raízes de a²≡1 (mod n) e 2^(ω(n)−1) órbitas sob a↔−a. A contagem não afirma distinção topológica por torção. Exposição: capítulo 31.

- [AH.7.450-C21 — comparação topológica das órbitas de multiplicadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-450-c21-comparacao-torcoes-2026-12-31.md) — para L(21,1), τ₁=τ₂₀=0 e τ₈=τ₁₃=[F₃]⁻¹, classe de ordem infinita em Wh(C₂₁). Unidade residual e inverso integral verificados por aritmética exata. Exposição: capítulo 32.
- [Etapa AH.7.455-C15 — orientabilidade, Betti e homologia integral das variedades planas — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-455-c15-topologia-variedades-planas-2026-12-31.md) — as três variedades são orientáveis, têm Betti (1,2,2,2,1), Euler zero; homologia integral determinada por dualidade de Poincaré e UCT. Anéis de cohomologia permanecem abertos. Verificador: verificadores/ah7455_c15_flat_manifold_topology.py.
- [Etapa AH.7.456-C15 — anel de cohomologia racional — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-456-c15-anel-cohomologia-racional-2026-12-31.md) — as três variedades têm anéis racionais isomorfos: Λ_Q(x,y) ⊗ Q[z]/(z²), com graus 1,1,2. Produtos integrais com torção permanecem abertos. Verificador: verificadores/ah7456_c15_rational_cohomology_ring.py.
- [Etapa AH.7.457-C15 — modelo afim livre e página E2 de Cartan–Leray — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-457-c15-cartan-leray-cohomologia-integral-2026-12-31.md) — descrição explícita das variedades como quocientes livres de T⁴ por involuções afins; página E2 integral calculada por Smith. Diferenciais, extensões e produtos cup permanecem abertos. Verificador: verificadores/ah7457_c15_cartan_leray_e2.py.

- [Etapa AH.7.458-C15 — transgressão de grau um em Cartan–Leray — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-458-c15-transgressao-grau1-2026-12-31.md) — calcula (d_2^{0,1}(lambda)=lambda(a_i)\bmod2), mostra que é sobrejetivo nos três quocientes afins e determina núcleos de posto dois e índice dois. Os demais diferenciais e o anel integral permanecem em aberto. Verificador: verificadores/ah7458_c15_transgressao_grau1.py.

- [Etapa AH.7.459-C15 — anulação estrutural de \(d_2^{1,1}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-459-c15-d2-11-zero-2026-12-31.md) — como \(H^3(C_2;\mathbb Z)=0\), o diferencial \(d_2^{1,1}\) é nulo nos três casos e \(E_3^{1,1}=E_2^{1,1}\). O diferencial \(d_2^{0,2}\) permanece em aberto. Verificador: verificadores/ah7459_c15_d2_11_zero.py.

- [Etapa AH.7.460-C15 — diferencial \(d_2^{0,2}\) por contração — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-460-c15-d2-02-contraction-2026-12-31.md) — o diferencial é contração com a classe da extensão: tem imagem \(\mathbb Z/2\) em \(M_1\), com núcleo de índice dois, e é nulo em \(M_2,M_3\). Verificador: verificadores/ah7460_c15_d2_02_contraction.py.

- [Etapa AH.7.461-C15 — \(d_2^{2,1}\) e alvo de \(d_2^{1,2}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-461-c15-d2-21-d12-2026-12-31.md) — \(d_2^{2,1}\) é sobrejetivo nos três casos; \(E_2^{3,1}\) é não nulo: \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\). O valor de \(d_2^{1,2}\) permanece aberto.

- [Etapa AH.7.462-C15 — \(d_2^{1,2}\) por cup-contração — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-462-c15-d2-12-contraction-2026-12-31.md) — o diferencial é sobrejetivo nos três casos e elimina \(E_2^{3,1}\), dando \(E_3^{3,1}=0\). Verificador: verificadores/ah7462_c15_d2_12_contraction.py.

- [Etapa AH.7.463-C15 — diferencial \(d_2^{0,3}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-463-c15-d2-03-contraction-2026-12-31.md) — imagem \(\mathbb Z/2\) em \(M_1\), diferencial nulo em \(M_2,M_3\); a saída \(d_2^{2,2}\), calculada na AH.7.468, elimina a classe entrante e dá \(E_3^{2,2}=0\) nos três modelos. Verificador: verificadores/ah7463_c15_d2_03_contraction.py.

- [Etapa AH.7.464-C15 — diferencial \(d_2^{1,3}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-464-c15-d2-13-contraction-2026-12-31.md) — diferencial injetivo nos três modelos; \(E_3^{1,3}=0\); cokernel entrante de \(d_2^{1,3}\) calculado, mas a saída \(d_2^{3,2}\) foi fechada apenas na AH.7.467, que conclui \(E_3^{3,2}=0\).

- [Etapa AH.7.465-C15 — diferencial \(d_2^{0,4}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-465-c15-d2-04-contraction-2026-12-31.md) — imagem \(\mathbb Z/2\) nos três modelos; \(E_3^{0,4}\cong\mathbb Z\), enquanto a AH.7.468 calcula a saída \(d_2^{2,3}\) e conclui \(E_3^{2,3}=0\) nos três modelos. Verificador: verificadores/ah7465_c15_d2_04_contraction.py.

- [Etapa AH.7.466-C15 — anulação estrutural de \(d_3^{0,2}\) e \(d_3^{0,3}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-466-c15-d3-zero-targets-2026-12-31.md) — os dois diferenciais se anulam por nulidade dos alvos \(E_3^{3,0}\) e \(E_3^{3,1}\); \(d_3^{0,4}\) permanece aberto. Verificador: verificadores/ah7466_c15_d3_zero_targets.py.


- [Etapa AH.7.467-C15 — auditoria de \(d_2^{3,2}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-467-c15-d2-32-periodicity-2026-12-31.md) — periodicidade identifica \(d_2^{3,2}\) com a contração sobrejetiva de AH.7.462; a comparação entre núcleo de saída e imagem entrante, usando \(d_2^2=0\), dá \(E_3^{3,2}=0\) e \(d_3^{0,4}=0\). Corrige a interpretação do cokernel na AH.7.464. Verificador: verificadores/ah7467_c15_d2_32_periodicity.py.

- [Etapa AH.7.468-C15 — compilação integral da página \(E_3\) até grau total quatro — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-468-c15-e3-total-degree-le4-2026-12-31.md) — calcula \(d_2^{0,2}\), \(d_2^{2,2}\), \(d_2^{2,3}\) por Smith e compila todos os termos \(E_3^{p,q}\) com \(p+q\leq4\). Corrige os termos \(E_3^{2,2}\) e \(E_3^{2,3}\), que são nulos nos três modelos após considerar também os diferenciais de saída. Verificador: verificadores/ah7468_c15_e3_total_degree_le4.py.

- [Etapa AH.7.469-C15 — estabilização do termo superior e \(H^4\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-469-c15-top-degree-h4-2026-12-31.md) — periodicidade e comparação entre núcleo e imagem mostram \(E_3^{4,1}=0\); todos os diferenciais possíveis que saem de \(E_3^{0,4}\) são nulos. Assim \(E_\infty^{0,4}=2\mathbb Z\cong\mathbb Z\) e \(H^4(M_i;\mathbb Z)\cong\mathbb Z\) nos três modelos. Verificador: verificadores/ah7469_c15_top_degree_h4.py.

- [Etapa AH.7.470-C15 — grupos abelianos de cohomologia integral — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-470-c15-additive-cohomology-2026-12-31.md) — após estabilizar os termos de Cartan–Leray e cindir as extensões por quocientes livres, determina \(H^k(M_i;\mathbb Z)\) para \(0\leq k\leq4\). Os grupos \(H^2,H^3\) têm torsão \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\). O anel integral continua aberto. Verificador: verificadores/ah7470_c15_additive_cohomology.py.

- [Etapa AH.7.471-C15 — produto cup dos geradores livres de \(H^1\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-471-c15-cup-h1-h1-2026-12-31.md) — calcula por redes integrais a projeção de \(x_1\smile x_2\) em \(E_\infty^{0,2}\), com coordenadas corrigidas \((1,6),(-2,6),(2,-6)\) para \(M_1,M_2,M_3\). A projeção é primitiva apenas em M1; em M2/M3 é duas vezes uma classe primitiva. Verificador: verificadores/ah7471_c15_cup_h1_h1.py.

- [Etapa AH.7.472-C15 — anulação dos quadrados de classes de grau um — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-472-c15-h1-squares-zero-2026-12-31.md) — usa \(Sq^1\), redução módulo dois e o expoente da torção de \(H^2\) para provar \(x^2=0\) para todo \(x\in H^1(M_i;\mathbb Z)\). A componente torsional de \(x_1\smile x_2\) permanece em aberto.

- [Etapa AH.7.473-C15 — diagnóstico de Bockstein módulo dois — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-473-c15-bockstein-mod2-2026-12-31.md) — determina dimensões de \(H^1,H^2,H^3\) com coeficientes \(\mathbb F_2\) e as imagens dos Bocksteins; delimita a informação necessária para identificar a componente torsional de \(x_1\smile x_2\).

- [Etapa AH.7.474-C15 — mapa cup em grau (1,1) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-474-c15-cup-map-structure-2026-12-31.md) — determina a imagem cíclica infinita e o núcleo do mapa \(H^1\otimes H^1\to H^2\), com a componente torsional posteriormente determinada em AH.501–502; divisibilidade livre corrigida em AH.568.

- [Etapa AH.7.475-C15 — cociclo explícito do produto de grau um — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-475-c15-cup-cocycle-2026-12-31.md) — constrói representantes cociclos usando os valores dos homomorfismos nos geradores cristalográficos, incluindo o valor não necessariamente nulo no levantamento \(g\).

- [Etapa AH.7.476-C15 — cociclo cup na lei de grupo completa — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-476-c15-full-group-cup-cocycle-2026-12-31.md) — estende a fórmula do produto cup a todos os pares de elementos dos grupos cristalográficos e audita a identidade de cociclo.

- [Etapa AH.7.477-C15 — restrição ao toro e invisibilidade da torção — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-477-c15-translation-restriction-2026-12-31.md) — mostra que a restrição recupera \(x\wedge y\), mas necessariamente elimina a componente torsional; identifica a informação de extensão que falta.

- [Etapa AH.7.478-C15 — filtração de Cartan–Leray em grau dois — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-478-c15-cl-filtration-degree2-2026-12-31.md) — explicita a sequência exata \(0\to T_i\to H^2\to\mathbb Z^2\to0\), sua cisão abstrata não canônica e a ambiguidade do levantamento do produto cup.

- [Etapa AH.7.479-C15 — restrição ao subgrupo afim cíclico — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-479-c15-affine-subgroup-restriction-2026-12-31.md) — identifica \(\langle g,T(a_i)\rangle=\langle g\rangle\cong\mathbb Z\) e prova que o produto cup se restringe a zero.

- [Etapa AH.7.480-C15 — restrição do produto cup a subgrupo de posto dois — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-480-c15-rank2-subgroup-cup-2026-12-31.md) — avaliações exatas \(1,-2,2\) em subgrupos abelianos de posto dois; corrige o sinal M3 em AH.479.

- [Etapa AH.7.481-C15 — funcional de restrição na rede fixa completa — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-481-c15-full-fixed-lattice-cup-2026-12-31.md) — imagem \(\mathbb Z\) em M1 e \(2\mathbb Z\) em M2/M3.

- [Etapa AH.7.482-C15 — núcleo e conúcleo do funcional de restrição — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-482-c15-restriction-kernel-cokernel-2026-12-31.md) — núcleo \(\mathbb Za_i\) e conúcleos \(0,\mathbb Z/2,\mathbb Z/2\).

- [Etapa AH.7.483-C15 — invisibilidade da torção sob restrições — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-483-c15-torsion-invisibility-restrictions-2026-12-31.md) — prova que restrições a \(B\mathbb Z^2\) anulam a torção de \(H^2\).

- [Etapa AH.7.484-C15

**Correção de auditoria:** Versão corrigida: seis ciclos bar genuínos de comutadores, com avaliações exatas; os caminhos de conjugação e quadrado foram excluídos por não serem ciclos isoladamente.

- [Etapa AH.7.485-C15 — coinvariantes integrais de \(H_2(T^4)\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-485-c15-h2-torus-coinvariants-2026-12-31.md) — SNF de \(I-\Lambda^2H_i\) e descida do funcional cup.

- [Etapa AH.7.486-C15 — termo \(E^2_{2,1}\) da sequência homológica — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-486-c15-homological-e2-21-2026-12-31.md) — cálculo de \(H_2(C_2;H_1(T^4;\mathbb Z))\).

- [Etapa AH.7.487-C15 — classe integral da extensão afim — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-487-c15-affine-extension-class-2026-12-31.md) — cálculo de \(H^2(C_2;\mathbb Z^4)\) e da classe afim de ordem dois.

- [Etapa AH.7.488-C15 — diferencial homológica por cap com a classe afim — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-488-c15-homological-d2-affine-cap-2026-12-31.md) — fórmula \(d_2([u])=[a_i\wedge u]\), matrizes e cokernels; possível \(d_3\) ainda será auditada.

- [Etapa AH.7.489-C15 — auditoria condicional da linha q=0 — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-489-c15-d2-killing-e3-30-2026-12-31.md) — hipótese não homologada; dualidade integral impõe restrições.

- [Etapa AH.7.490-C15 — restrições de Poincaré na sequência homológica — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-490-c15-poincare-spectral-constraints-2026-12-31.md) — comparação entre torção de (H_1), (H^2) e (E^3_{0,2}); mapas espectrais continuam em aberto.


- [Etapa AH.7.491-C15 — abelianização independente da apresentação afim — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-491-c15-affine-abelianization-2026-12-31.md) — SNF da apresentação cristalográfica com a relação \(2g=T(a_i)\).

- [Etapa AH.7.492-C15 — classificação algébrica da extensão final de \(H_2\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-492-c15-h2-extension-classification-2026-12-31.md) — enumeração Smith das classes em \(\operatorname{Ext}^1(\mathbb Z/2,A)\).

- [Etapa AH.7.494-C15 — ação matricial explícita de automorfismos nas extensões — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-494-c15-explicit-aut-action-2026-12-31.md) — ação em blocos e enumeração das três órbitas.

- [Etapa AH.7.495-C15 — sobre-rede de índice dois na extensão livre-acoplada — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-495-c15-index-two-overlattice-2026-12-31.md) — matriz de inclusão, determinante e SNF.

- [Etapa AH.7.496-C15 — cálculo em cadeias de \(d_2:E^2_{3,0}\to E^2_{1,1}\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-496-c15-chain-level-d2-2026-12-31.md) — cociclo de fator e cap-produto.
- [Etapa AH.7.497-C15 — reconstrução de \(H_2\) a partir de \(E^\infty\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-497-c15-reconstruct-h2-2026-12-31.md) — filtração, dualidade e tipos abstratos de \(H_2\).

- [Etapa AH.7.498-C15 — detecção módulo dois da componente torsional do produto cup — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-498-c15-mod2-torsion-detection-2026-12-31.md) — UCT, redução e critério de detecção.

- [Etapa AH.7.499-C15 — paridade das avaliações bar e Bockstein do produto — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-499-c15-cup-mod2-parity-2026-12-31.md) — avaliações em ciclos genuínos e anulação de \(Sq^1\).

- [Etapa AH.7.500-C15 — decomposição UCT de \(H_2(M_i;\mathbb F_2)\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-500-c15-uct-homology-mod2-2026-12-31.md) — separação da imagem integral e da contribuição Tor.

- [Etapa AH.7.501-C15 — representantes bar da contribuição Tor e produto cup — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-501-c15-tor-bar-cup-2026-12-31.md) — cadeias com fronteira \(2z\) e avaliação do cociclo.

- [Etapa AH.7.502-C15 — mapa cup integral completo em grau (1,1) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-502-c15-complete-h1-cup-map-2026-12-31.md) — coordenadas livres e torsionais, imagem e núcleo do mapa \(H^1\otimes H^1\to H^2\).

- [Etapa AH.7.503-C15 — restrições estruturais para \(H^1\times H^2\to H^3\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-503-c15-h1-h2-structural-constraints-2026-12-31.md) — determina destinos e restrições de expoente, sem inventar matrizes cup.

- [Etapa AH.7.504-C15 — anulação dos produtos com \(z=x_1\smile x_2\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-504-c15-h1-cup-z-vanish-2026-12-31.md) — consequência de associatividade e quadrados nulos.

- [Etapa AH.7.505-C15 — forma de interseção e dualidade de Poincaré — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-505-c15-intersection-form-constraints-2026-12-31.md) — forma livre unimodular com vetor isotrópico primitivo.

- [Etapa AH.7.506-C15 — levantamento Spin e forma de interseção par — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-506-c15-spin-lifts-2026-12-31.md) — demonstração de \(w_2=0\), contagem de estruturas spin e forma hiperbólica.

- [Etapa AH.7.507-C15 — estruturas spin como torsor de \(H^1(M;\mathbb F_2)\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-507-c15-spin-torsor-2026-12-31.md) — separação entre caracteres de levantamento e diferenças de spin.

- [Etapa AH.7.508-C15 — postos de \(Sq^1\) via Bockstein — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-508-c15-sq1-bockstein-2026-12-31.md) — postos e dimensões dos núcleos em graus um e dois.

- [Etapa AH.7.509-C15 — anulação global de \(Sq^2\) pela fórmula de Wu — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-509-c15-sq2-wu-2026-12-31.md) — instabilidade e \(v_2=0\) implicam \(Sq^2=0\).

- [Etapa AH.7.510-C15 — relações de Adem e operações de Steenrod — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-510-c15-adem-relations-2026-12-31.md) — \(Sq^1Sq^1=0\), \(Sq^3=0\) e redução das operações possíveis a \(Sq^1\).

- [Etapa AH.7.511-C15 — redução módulo dois do produto integral — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-511-c15-reduce-integral-cup-mod2-2026-12-31.md) — corrigida em AH.568: a redução é não nula apenas em M1 e zero em M2/M3.

- [Etapa AH.7.512-C15 — quadrados das classes adicionais de grau um — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-512-c15-extra-h1-squares-2026-12-31.md) — injetividade do mapa de quadrados no quociente por classes integrais.

- [Etapa AH.7.513-C15 — polarização e produtos mistos de classes adicionais — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-513-c15-mixed-extra-h1-constraints-2026-12-31.md) — identifica o produto adicional (u_1u_2=[c_{01}]\ne0) em M1; a tabela completa é homologada em AH.569.

- [Etapa AH.7.514-C15 — cociclos explícitos de \(H^1(M;\mathbb F_2)\) — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-514-c15-explicit-mod2-cocycles-2026-12-31.md) — bases de caracteres e representantes cociclo para os produtos cup.

- [Etapa AH.7.515-C15 — testemunhas de meia-relação para a 2-torção — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-515-c15-half-relator-torsion-2026-12-31.md) — certificados inteiros \(B_ic=2z\) para os geradores de torção em \(H_1\).

- [Etapa AH.7.516-C15 — ciclos bar explícitos da parcela Tor e avaliações cup — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-516-c15-bar-tor-cycles-2026-12-31.md) — realiza as meias-relações em cadeias bar e avalia os cociclos.

- [Etapa AH.7.517-C15 — posto conjunto do emparelhamento cup — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-517-c15-joint-cup-pairing-rank-2026-12-31.md) — postos 5, 2, 2; o emparelhamento de produtos de grau um não detecta todas as dimensões UCT.

- [Etapa AH.7.518-C15 — obstruções de Bockstein nos reladores afins — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-518-c15-bockstein-relator-obstruction-2026-12-31.md) — matrizes explícitas cochain-level para os cinco reladores da apresentação.

- [Etapa AH.7.519-C15 — identificação global do modelo bar por Bieberbach — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-519-c15-bieberbach-bar-model-2026-12-31.md) — \(M_i\) é \(K(\Gamma_i,1)\); o bar calcula a cohomologia global.

- [Etapa AH.7.520-C15 — auditoria cruzada independente dos ciclos Tor — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-520-c15-tor-cup-crossaudit-2026-12-31.md) — duas construções bar concordam em 50 avaliações cup.


- [Etapa AH.7.521-C15 — detecção da imagem de Frobenius nos ciclos Tor da UCT — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-521-c15-frobenius-tor-detection-2026-12-31.md) — matrizes de avaliação dos quadrados \(\chi^2=Sq^1(\chi)\) nos ciclos Tor, com postos 2, 1 e 1; prova da igualdade entre o núcleo das avaliações e o núcleo global de \(Sq^1\). Não certifica a geração de todo \(H_2(M_i;\mathbb F_2)\). Verificador: verificadores/ah7521_c15_frobenius_tor_detection.py.


- [Etapa AH.7.522-C15 — auditoria do pareamento cup em relação às dimensões UCT — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-522-c15-uct-pairing-rank-audit-2026-12-31.md) — postos 5, 2 e 2 para as matrizes de avaliação de (H^1\smile H^1), abaixo das dimensões UCT 6, 4 e 4; confirma lacuna na separação das classes de grau dois, sem identificar ainda os cociclos adicionais.


- [Etapa AH.7.523-C15 — núcleos exatos do pareamento cup restrito — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-523-c15-cup-pairing-kernels-2026-12-31.md) — núcleos à esquerda/direita com dimensões (3,11), (5,7), (5,7); linhas de avaliação nula identificadas sem extrapolação para a cohomologia global.


- [Etapa AH.7.524-C15 — cociclos globais de Bockstein no complexo bar — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-524-c15-integral-bockstein-bar-cocycles-2026-12-31.md) — construção explícita dos cociclos integrais globais \(b_\\chi\), redução \(Sq^1=\\chi\\smile\\chi\) e avaliação nos ciclos Tor.


- [Etapa AH.7.525-C15 — não trivialidade e independência das classes de Bockstein — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-525-c15-bockstein-class-independence-2026-12-31.md) — identidade \(2b_\\chi=\\delta\\tilde\\chi\), avaliações não nulas e postos 2, 1, 1.


- [Etapa AH.7.526-C15 — saturação do termo Ext pela imagem de Bockstein — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-526-c15-cohomology-uct-bockstein-exact-sequence-2026-12-31.md) — UCT cohomológica, dimensões Ext 2/1/1 e Hom 4/3/3.


- [Etapa AH.7.527-C15 — subespaço explícito gerado por produtos cup de caracteres — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-527-c15-explicit-cup-product-subspace-2026-12-31.md) — matriz de pareamento e limites de geração.


- [Etapa AH.7.528-C15 — escopo e limite da família de produtos cup — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-528-c15-cup-product-scope-audit-2026-12-31.md) — auditoria parcial dos postos 5/2/2, superada pela complementação bar AH.568 e tabela completa AH.569.


- [Etapa AH.7.529-C15 — restrições de consistência para levantamentos centrais de classe dois — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-529-c15-class2-central-lift-constraints-2026-12-31.md) — sistema linear necessário e dimensões 8/7/7 do ansatz.


- [Etapa AH.7.530-C15 — quociente por mudanças dos levantamentos — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-530-c15-central-lift-gauge-quotient-2026-12-31.md) — ação de equivalência e dimensões 7/5/5 do quociente do ansatz.


- [Etapa AH.7.531-C15 — auditoria exata das relações levantadas de classe dois — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-531-c15-full-class2-relation-audit-2026-12-31.md) — enumeração exaustiva: 16, 8 e 8 tuplas sobreviventes.


- [Etapa AH.7.532-C15 — órbitas de equivalência das apresentações sobreviventes — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-532-c15-survivor-gauge-orbits-2026-12-31.md) — 8, 2 e 2 órbitas nos modelos M1, M2 e M3.


- [Etapa AH.7.533-C15 — derivação exata das restrições afins — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-533-c15-exact-affine-relation-system-2026-12-31.md) — correção da lei de grupo e substituição das contagens anteriores.


- [Etapa AH.7.534-C15 — representantes canônicos e estabilizadores — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-534-c15-canonical-orbit-representatives-2026-12-31.md).

- [Etapa AH.7.568-C15 — pareamento global de \(H^2\), bases de extensão e coordenadas UCT/Bockstein — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-568-c15-pareamento-global-h2-uct-bockstein-2027-01-01.md) — ciclos bar geram \(H_2(-;\mathbb F_2)\) por pareamento de posto completo; identifica \(x_1\smile x_2\) e \(Sq^1\) na base AH.567; corrige a rede-norma de AH.471. Homologada por CI `53065195684`.

- [Etapa AH.7.569-C15 — tabela completa do produto cup módulo dois em grau (1,1) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-569-c15-tabela-completa-cup-mod2-2027-01-01.md) — determina todas as entradas das tabelas de multiplicação; em M1 \(u_1u_2=[c_{01}]\ne0\), imagem cup de dimensão 6; em M2/M3 imagem de dimensão 2. homologada por CI `53065582941`.

- [Etapa AH.7.570-C15 — normalização integral da forma de interseção livre — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-570-c15-forma-intersecao-hiperbolica-2027-01-01.md) — prova que a forma livre é isométrica à forma hiperbólica \(U\) nos três modelos, usando spin e Wu; homologada por CI `53065902289`.

- [Etapa AH.7.571-C15 — classificação abstrata do pareamento de ligação torsional — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-571-c15-pareamento-ligacao-torsional-2027-01-01.md) — determina o tipo abstrato perfeito entre \(\operatorname{Tor}H^2\) e \(\operatorname{Tor}H^3\), de postos 2/1/1; a base dual explícita em \(H^3\) permanece aberta. CI `53124705096` aprovada.

- [Etapa AH.7.572-C15 — cociclos integrais de Bockstein em grau três — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-572-c15-bockstein-integral-grau3-2027-01-01.md) — constrói \(B_f=\delta\widetilde f/2\) para cada classe da base AH.567; imagem e independência em \(H^3(\mathbb Z)\) permanecem abertas. CI `53124998772` aprovada.

- [Etapa AH.7.573-C15 — postos exatos do Bockstein de grau dois pela UCT — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-573-c15-bockstein-uct-ranks-2027-01-01.md) — dimensões do núcleo e imagem determinadas; coordenadas explícitas ainda abertas. CI `53125116836` aprovada.

- [Etapa AH.7.574-C15 — redução do Bockstein integral e \(Sq^1\) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-574-c15-bockstein-sq1-2027-01-01.md) — equivalência dos núcleos \(\ker\beta_2=\ker Sq^1\); matriz explícita ainda aberta. CI `53125365720` aprovada.

- [Etapa AH.7.575-C15 — posto e núcleo de \(Sq^1\) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-575-c15-sq1-rank-kernel-2027-01-01.md) — postos 2/1/1 e núcleos 4/3/3; matriz explícita ainda aberta. CI `53125534608` aprovada.

- [Etapa AH.7.576-C15 — auditoria de suficiência do complexo bar para coordenadas de \(Sq^1\) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-576-c15-auditoria-complexo-bar-sq1-2027-01-01.md) — lacuna identificada: faltam 3-ciclos e comparação de cadeias em grau três.

- [Etapa AH.7.577-C15 — auditoria exata das dimensões de \(Sq^1\) — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-577-c15-auditoria-exata-sq1-2027-01-01.md) — dedução por sequência exata; coordenadas da matriz permanecem abertas. CI `53129788297` homologada.

- [Etapa AH.7.578-C15 — auditoria estrutural para modelo finito de cadeias — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-578-c15-modelo-finito-cadeias-2027-01-01.md) — extensão não cindida, página (E_2) LHS e requisitos de comparação bar. CI `53130068484` homologada.

- [Etapa AH.7.579-C15 — grade racional invariante no toro — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-579-c15-grade-invariante-toro-2027-01-01.md) — invariância da grade e critério de refinamento poliédrico equivariante. CI `53130443639` homologada.

- [Etapa AH.7.580-C15 — arranjo periódico de hiperplanos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-580-c15-arranjo-hiperplanos-periodico-2027-01-01.md) — construção de família racional finita módulo a rede, invariante pela involução afim. CI `53130649026` homologada.

- [Etapa AH.7.581-C15 — vértices exatos do arranjo — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-581-c15-vertices-arranjo-exato-2027-01-01.md) — enumeração racional e invariância do 0-esqueleto. CI `53131275927` homologada.

- [Etapa AH.7.582-C15 — estratos unidimensionais — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-582-c15-estratos-unidimensionais-2027-01-01.md) — enumeração racional de segmentos no cubo; colagem toroidal pendente.

- [Etapa AH.7.583-C15 — quociente toroidal das arestas — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-583-c15-quociente-arestas-toro-2027-01-01.md) — descritores de segmentos e teste de invariância afim; CI `53131378709` homologada.

- [Etapa AH.7.584-C15 — auditoria dos extremos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-584-c15-auditoria-extremos-incidencias-2027-01-01.md) — separação entre vértices do arranjo e cortes do domínio fundamental.

- [Etapa AH.7.585-C15 — classes toroidais dos extremos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-585-c15-classes-extremos-toro-2027-01-01.md) — quociente dos extremos por translações inteiras; segmentos ainda não colados.

- [Etapa AH.7.586-C15 — incidência extremos-segmentos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-586-c15-incidencia-extremos-segmentos-2027-01-01.md) — grafo de incidência dos descritores no toro; CI `53131631733` homologada.

- [Etapa AH.7.587-C15 — germes tangentes e continuidade — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-587-c15-germes-tangentes-continuidade-2027-01-01.md) — candidatos a concatenação colinear e invariância afim.

- [Etapa AH.7.588-C15 — assinaturas de incidência nos extremos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-588-c15-assinaturas-incidencia-extremos-2027-01-01.md) — posto das normais ativas e candidatos a vértices genuínos.

- [Etapa AH.7.589-C15 — compatibilidade entre incidência e germes tangentes — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-589-c15-compatibilidade-incidencia-germes-2027-01-01.md) — posto das normais que anulam cada direção tangente.

- [Etapa AH.7.590-C15 — alinhamento por translações inteiras — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-590-c15-alinhamento-translacoes-inteiras-2027-01-01.md) — teste de pares de germes opostos no recobrimento.

- [Etapa AH.7.591-C15 — auditoria dos intervalos após alinhamento — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-591-c15-auditoria-intervalos-alinhados-2027-01-01.md) — adjacência local, positividade e candidatos a sobreposição.

- [Etapa AH.7.592-C15 — auditoria de sobreposição na mesma direção — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-592-c15-sobreposicao-mesma-direcao-2027-01-01.md) — comparação exata dos comprimentos e candidatos a sobreposição.

- [Etapa AH.7.593-C15 — suportes afins e relações entre intervalos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-593-c15-suportes-retas-intervalos-2027-01-01.md) — duplicação, inclusão, sobreposição parcial e contato no mesmo suporte levantado.

- [Etapa AH.7.594-C15 — equivalência de suportes por translações inteiras — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-594-c15-equivalencia-suportes-translacoes-2027-01-01.md) — teste pareado de equivalência e relações entre intervalos.

- [Etapa AH.7.595-C15 — axiomas da equivalência de suportes — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-595-c15-axiomas-equivalencia-suportes-2027-01-01.md) — classes finitas de suportes por translações inteiras.

- [Etapa AH.7.596-C15 — uniões de intervalos nas classes de suporte — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-596-c15-unioes-intervalos-classes-suporte-2026-12-31.md) — componentes conexas e lacunas por aritmética racional.

- [Etapa AH.7.597-C15 — invariância afim das classes de intervalos — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-597-c15-invariancia-afim-unioes-intervalos-2026-12-31.md) — ação afim nas classes finitas de suportes.

- [Etapa AH.7.598-C15 — transporte afim das uniões normalizadas de intervalos — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-598-c15-transporte-afim-unioes-intervalos-2026-12-31.md) — comparação exata de intervalos sob a ação afim.

- [Etapa AH.7.599-C15 — involutividade nos dados finitos de segmentos — 31/12/2026](diario_de_pesquisa/etapa-583cz3ah7-599-c15-involutividade-segmentos-toro-2026-12-31.md) — ação afim ao quadrado nos registros do toro.

- [Etapa AH.7.600-C15 — auditoria da cadeia de dependências — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-600-c15-auditoria-cadeia-dependencias-2027-01-01.md) — correção do caminho de AH.594 e verificação estática das dependências.

- [Etapa AH.7.601-C15 — independência da ordem de enumeração das classes de suporte — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-601-c15-independencia-ordem-classes-suporte-2027-01-01.md) — comparação de partições sob quatro ordens determinísticas.

- [Etapa AH.7.602-C15 — independência da escolha do representante de suporte — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-602-c15-independencia-representante-suporte-2027-01-01.md) — comparação racional das uniões para todas as âncoras da classe.

- [Etapa AH.7.603-C15 — invariância sob translações inteiras dos levantamentos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-603-c15-invariancia-translacoes-levantamento-2027-01-01.md) — independência da união normalizada sob mudanças de levantamento.

- [Etapa AH.7.604-C15 — reversão de orientação e normalização do levantamento — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-604-c15-reversao-orientacao-normalizacao-levantamento-2027-01-01.md) — identidade (t\mapsto-t) e invariância da união normalizada.

- [Etapa AH.7.605-C15 — compatibilidade da equivalência de suportes com reversão — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-605-c15-equivalencia-suportes-reversao-orientacao-2027-01-01.md) — comparação orientada e não orientada dos suportes.

- [Etapa AH.7.606-C15 — separação entre suportes, segmentos e componentes de intervalos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-606-c15-suportes-segmentos-componentes-intervalos-2027-01-01.md) — três níveis combinatórios distintos.

- [Etapa AH.7.607-C15 — incidência e adjacência sob colagem da fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-607-c15-adjacencia-colagem-fronteira-2027-01-01.md) — candidatos a concatenação após quociente toroidal.

- [Etapa AH.7.608-C15 — invariância afim da adjacência de fronteira — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-608-c15-invariancia-afim-adjacencia-fronteira-2027-01-01.md) — preservação dos candidatos e slots de incidência.


- [Etapa AH.7.651-C15 — estabilizador racional finito dos vértices comuns — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-651-c15-estabilizador-racional-vertices-comuns-2027-01-01.md) — entre sete matrizes explícitas em \(GL(4,\mathbb Q)\), somente a identidade preserva o conjunto dos 67 vértices comuns e a rotulagem por \(\Delta\); não é uma classificação de todo \(GL(4,\mathbb Q)\).


- [Etapa AH.7.652-C15 — estabilizador afim exato dos vértices comuns — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-652-c15-estabilizador-afim-exato-vertices-comuns-2027-01-01.md) — enumeração exata por centroide e métrica de covariância: o estabilizador afim do conjunto finito de 67 vértices é trivial; sem conclusão sobre equivalência topológica global.


- [Etapa AH.7.660-C15 — fingerprints de incidência e vizinhanças após deduplicação geométrica — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-660-c15-fingerprints-vizinhanças-deduplicadas-2027-01-01.md) — os 67 vértices comuns têm fingerprints bilaterais unitários; após deduplicação, as classes de vizinhança completas dos hiperplanos têm histogramas transportado {1: 18, 38: 1} e padrão {1: 28, 8: 1}. Corrige a interpretação geométrica das etapas AH.653–AH.655; não classifica automorfismos completos nem equivalência topológica. CI 53084366824 aprovada.


- [Etapa AH.7.661-C15 — diagnóstico das classes residuais de vizinhança dos hiperplanos — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-661-c15-diagnostico-vizinhanças-vazias-2027-01-01.md) — as classes não unitárias de AH.660 são classes de vizinhança vazia nos vértices de posto quatro: 38 hiperplanos transportados e 8 padrão, nenhum deles de fronteira. Não implica redundância, ausência de interseções de posto inferior ou automorfismo. CI 53084724062 aprovada.


- [Etapa AH.7.662-C15 — vértices das seções dos hiperplanos no domínio — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-662-c15-vertices-secoes-hiperplanos-dominio-2027-01-01.md) — os 38 hiperplanos transportados e 8 padrão sem vértices de posto quatro também não interceptam o cubo adaptado fechado; histogramas de vértices das seções: transportado {0:38, 4:2, 8:14, 12:2}, padrão {0:9, 1:1, 2:3, 3:2, 4:2, 8:14, 9:1, 10:1, 12:3}. CI 53084874683 aprovada.


- [Etapa AH.7.663-C15 — certificados racionais de separação estrita do domínio — 01/01/2027](diario_de_pesquisa/etapa-583cz3ah7-663-c15-certificados-separacao-estrita-2027-01-01.md) — 38 hiperplanos transportados sem incidência ficam 36 acima e 2 abaixo do cubo; 8 hiperplanos padrão ficam acima. Margem absoluta mínima 1/2. CI 53085175476 aprovada.

- **AH.7.678-C15 — Estrutura de cliques maximais dos grafos de adjacência:** homologada computacionalmente; CI 53095979546 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-678-c15-estrutura-cliques-2027-01-01.md).


- **AH.7.679-C15 — Número cromático exato dos grafos de adjacência:** homologada computacionalmente; `χ(G_t)=5` e `χ(G_s)=7`, com limites inferior e superior coincidentes e CI 53096680174 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-679-c15-numero-cromatico-exato-2027-01-01.md).


- **AH.7.680-C15 — Número de independência e conjuntos independentes máximos:** homologada computacionalmente; `α(G_t)=43` e `α(G_s)=15`, com exatamente um conjunto independente máximo em cada grafo. CI 53097100171 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-680-c15-numero-independencia-conjuntos-maximos-2027-01-01.md).


- **AH.7.681-C15 — Número de dominação dos grafos de adjacência:** homologada computacionalmente; `γ(G_t)=40` com 24 conjuntos dominantes mínimos e `γ(G_s)=10` com 21. CI 53097455561 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-681-c15-invariantes-dominacao-grafos-2027-01-01.md).


- **AH.7.682-C15 — Conectividade por vértices:** homologada computacionalmente; ambas as componentes não triviais têm conectividade 3 e exatamente um corte mínimo de três vértices. CI 53097936512 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-682-c15-conectividade-vertices-grafos-2027-01-01.md).

- **AH.7.683-C15 — Estrutura dos separadores mínimos:** separadores únicos de cardinalidade 3; decomposições residuais 1+6 (transportado) e 1+19 (padrão); estrutura induzida 1 aresta versus triângulo. CI 53098534025 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-683-c15-estrutura-separadores-minimos-2027-01-01.md`. Resultado apenas combinatório; questão topológica C15 permanece aberta.

- **AH.7.684-C15 — Conectividade por arestas:** homologada computacionalmente; conectividade 3 em ambas as componentes não triviais, com um único corte mínimo em cada (decomposições 1+9 e 1+22). CI 53098751375 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-684-c15-conectividade-arestas-2027-01-01.md).

- **AH.7.685-C15 — Vizinhança do vértice isolado:** homologada; o único corte mínimo de três arestas coincide com a estrela de um vértice de grau 3 em cada grafo. CI 53099422558 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-685-c15-vizinhanca-vertice-isolado-2027-01-01.md).

- **AH.7.686-C15 — Relação entre cortes mínimos de vértices e arestas:** homologada; em ambos os grafos, o separador mínimo único por vértices coincide com a vizinhança do vértice isolado pelo corte mínimo por arestas. CI 53100070476 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-686-c15-relacao-cortes-vertices-arestas-2027-01-01.md).

- **AH.7.687-C15 — Decomposição pela vizinhança do vértice isolado:** homologada; componentes residuais 1+6 e 1+19; separador induz uma aresta e um triângulo, respectivamente; incidências com a componente maior [6,6,6] e [10,12,16]. CI 53100415493 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-687-c15-decomposicao-vizinhanca-isolado-2027-01-01.md).

- **AH.7.688-C15 — Perfil de graus e interface do separador:** homologada; identidade (d_G=d_L+d_S+1) verificada vértice a vértice. No transportado, graus [7,8,8], incidências [6,6,6] e separador com uma aresta; no padrão, graus [13,15,19], incidências [10,12,16] e separador triangular. CI 53101150870 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-688-c15-perfil-interface-separador-2027-01-01.md).

- **AH.7.689-C15 — Incidência rotulada do separador:** homologada; listas exatas de vizinhos na componente maior verificadas. Incidências [6,6,6] no transportado e [10,12,16] no padrão. CI 53101959265 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-689-c15-incidencia-rotulada-separador-2027-01-01.md).

- **AH.7.690-C15 — Sobreposição par a par das vizinhanças:** homologada; os três conjuntos de vizinhos do separador coincidem no transportado (interseções 6,6,6); no padrão, interseções 4,10,9 e união global de 19 vértices. CI 53102843821 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-690-c15-sobreposicao-vizinhancas-separador-2027-01-01.md).

- **AH.7.691-C15 — Multiplicidade de incidência:** homologada; perfil (0,1,2,3) = [0,0,0,6] no transportado e [0,4,11,4] no padrão; interseções triplas de tamanhos 6 e 4. CI 53103177338 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-691-c15-multiplicidade-incidencia-separador-2027-01-01.md).

- **AH.7.692-C15 — Grafo bipartido de incidência:** homologada; transportado: 9 vértices, 18 arestas, conexo e sem pontes; padrão: 22 vértices, 38 arestas, conexo e com quatro pontes. CI 53103507727 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-692-c15-grafo-bipartido-incidencia-2027-01-01.md).

- **AH.7.693-C15 — Classificação das pontes de incidência:** homologada; quatro pontes pendentes no padrão, produzindo componentes [1,1,1,1,18]; nenhuma ponte no transportado. CI 53103810808 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-693-c15-classificacao-pontes-incidencia-2027-01-01.md).


- **AH.7.694-C15 — Núcleo de incidência sem pontes:** homologada; após remoção das quatro pontes do padrão, os núcleos transportado (9 vértices, 18 arestas) e padrão (18 vértices, 34 arestas) são conexos e sem pontes, com perfis de graus distintos. CI 53104453207 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-694-c15-nucleo-incidencia-sem-pontes-2027-01-01.md).


- **AH.7.695-C15 — Pontos de articulação dos núcleos:** homologada; zero pontos de articulação nos núcleos transportado e padrão, ambos biconexos. CI 53104832955 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-695-c15-pontos-articulacao-nucleos-incidencia-2027-01-01.md).


- **AH.7.696-C15 — Conectividade por vértices:** homologada; conectividade 3 no núcleo transportado e 2 no padrão; dois cortes mínimos de tamanho 2 no padrão. CI 53105789289 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-696-c15-conectividade-vertices-nucleos-2027-01-01.md).


- **AH.7.697-C15 — Classificação dos cortes mínimos de vértices:** homologada; dois cortes de tamanho 2 no núcleo padrão, ambos contendo S2, com decomposições residuais distintas. CI 53106120451 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-697-c15-classificacao-cortes-minimos-vertices-2027-01-01.md).


- **AH.7.698-C15 — Perfis de folhas dos cortes mínimos:** homologada; {S0,S2} deixa seis componentes unitárias e bloco de tamanho 10; {S1,S2} deixa cinco componentes unitárias e bloco de tamanho 11. CI 53106444989 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-698-c15-perfis-folhas-cortes-minimos-2027-01-01.md).


- **AH.7.699-C15 — Sobreposição dos conjuntos de folhas:** homologada; os conjuntos isolados pelos dois cortes mínimos são disjuntos, com cardinalidades 6 e 5 e união de 11 vértices. CI 53107101645 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-699-c15-sobreposicao-conjuntos-folhas-cortes-2027-01-01.md).


- **AH.7.700-C15 — Complemento da união de folhas:** homologada; quatro vértices restantes no lado L, todos de grau 3 e com vizinhança {S0,S1,S2}. CI 53107865091 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-700-c15-complemento-uniao-folhas-2027-01-01.md).


- **AH.7.701-C15 — Classes de gêmeos verdadeiros:** homologada; três classes no lado L, de tamanhos 4, 5 e 6, com vizinhanças {S0,S1,S2}, {S1,S2} e {S0,S2}. CI 53108840111 aprovada. [Registro](diario_de_pesquisa/etapa-583cz3ah7-701-c15-classes-gemeos-verdadeiros-2027-01-01.md).

- **AH.7.702-C15** — quociente pelas classes de gêmeos verdadeiros; 6 vértices, 7 arestas, perfil [2,2,2,2,3,3]. CI 53109740797 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-702-c15-quociente-classes-gemeos-2027-01-01.md`.


- **AH.7.703-C15** — automorfismos do quociente: grupo bipartição-preservante de ordem 2; quatro órbitas de vértices e quatro de arestas. CI 53110078548 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-703-c15-automorfismos-quociente-2027-01-01.md`.


- **AH.7.704-C15** — Teorema da Árvore de Kirchhoff: o quociente tem exatamente 15 árvores geradoras, por determinante laplaciano exato (Bareiss). CI 53110837351 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-704-c15-arvores-geradoras-quociente-2027-01-01.md`.


- **AH.7.705-C15** — órbitas das 15 árvores geradoras: 3 árvores fixas e 6 órbitas de tamanho 2; total de 9 órbitas. CI 53111589944 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-705-c15-orbitas-arvores-geradoras-2027-01-01.md`.


- **AH.7.706-C15** — participação de arestas nas 15 árvores geradoras: C0-S2 aparece em 9; as outras seis arestas em 11. CI 53111673253 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-706-c15-participacao-arestas-arvores-geradoras-2027-01-01.md`.


- **AH.7.707-C15** — perfis de graus das 15 árvores geradoras: multiplicidades globais 8, 6 e 1 para os perfis (2,2,2,2,1,1), (3,2,2,1,1,1) e (3,3,1,1,1,1). CI 53112305866 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-707-c15-perfis-graus-arvores-geradoras-2027-01-01.md`.


- **AH.7.708-C15** — diâmetros das 15 árvores geradoras: 1 com diâmetro 3, 6 com diâmetro 4 e 8 com diâmetro 5; centros de tamanho 1 em 6 árvores e 2 em 9. CI 53112416491 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-708-c15-diametro-centro-arvores-geradoras-2027-01-01.md`.

- **AH.7.709-C15** — distâncias entre pares nas 15 árvores geradoras: histograma agregado (75, 68, 52, 22, 8) para distâncias 1 a 5; três perfis de árvore, com multiplicidades 8, 6 e 1. CI 53113081738 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-709-c15-distancias-pares-arvores-geradoras-2027-01-01.md`.

- **AH.7.710-C15** — os 15 pares de vértices formam nove órbitas sob a involução; cada órbita tem perfil de distância comum, com 225 observações totais. CI 53113860011 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-710-c15-perfis-distancia-orbitas-pares-2027-01-01.md`.

- **AH.7.711-C15** — índices de Wiener das 15 árvores geradoras: W=29 (1), W=31 (6), W=35 (8); soma 495 e média 33. CI 53114227339 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-711-c15-indice-wiener-arvores-geradoras-2027-01-01.md`.

- **AH.7.712-C15** — transmissões dos vértices: C0/S2 têm perfil (7:4, 9:6, 11:3, 15:2); C1/C2/S0/S1 têm (9:4, 11:5, 13:3, 15:3). CI 53114880063 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-712-c15-transmissao-vertices-arvores-geradoras-2027-01-01.md`.

- **AH.7.713-C15** — raio 2 em 7 árvores e raio 3 em 8; perfis de excentricidades (2,2,3,3,3,3), (2,3,3,3,4,4), (3,3,4,4,5,5), com multiplicidades 1, 6 e 8. CI 53114969674 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-713-c15-excentricidade-raio-centros-2027-01-01.md`.

- **AH.7.714-C15** — unicidade dos caminhos geodésicos: contagem 1 em todas as 225 observações par-árvore. CI 53115648792 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-714-c15-contagem-caminhos-geodesicos-2027-01-01.md`.

- **AH.7.715-C15** — carga geodésica das arestas: 5 (38 ocorrências), 8 (28), 9 (9); soma 495. CI 53116008437 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-715-c15-carga-geodesica-arestas-2027-01-01.md`.

- **AH.7.716-C15** — carga geodésica dos vértices: C0/S2 (0:3, 4:4, 6:4, 7:1, 8:3); C1/C2/S0/S1 (0:8, 4:5, 6:2); soma global 270. CI 53116076663 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-716-c15-carga-geodesica-vertices-2027-01-01.md`.

- **AH.7.717-C15** — identidade por árvore: soma das cargas das arestas menos soma das cargas dos vértices internos = 15; totais globais 495−270=225. CI 53116687271 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-717-c15-identidade-cargas-arestas-vertices-2027-01-01.md`.

- **AH.7.718-C15** — carga geodésica máxima: 8 em seis árvores (duas arestas máximas) e 9 em nove árvores (uma aresta máxima); três multiconjuntos de cargas. CI 53116764382 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-718-c15-carga-maxima-arestas-2027-01-01.md`.

- **AH.7.719-C15** — carga geodésica máxima dos vértices: máximo 6 (8 árvores, multiplicidade 2), 7 (1 árvore, multiplicidade 2), 8 (6 árvores, multiplicidade 1). CI 53116845783 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-719-c15-carga-maxima-vertices-2027-01-01.md`.

- **AH.7.720-C15** — incidência entre maximizadores: classes conjuntas (8,8,2,1):6; (9,6,1,2):8; (9,7,1,2):1. Há exatamente duas incidências em cada árvore. CI 53117435588 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-720-c15-incidencia-maximizadores-carga-2027-01-01.md`.

- **AH.7.721-C15** — ação da involução nas 15 árvores: nove órbitas (3 unitárias, 6 duplas); estabilizadores de ordem 2 em três árvores e triviais nas outras doze. Quatro classes de assinatura de maximizadores. CI 53117678410 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-721-c15-orbitas-estabilizadores-maximizadores-2027-01-01.md`.

- **AH.7.722-C15** — subgrafo das arestas de carga máxima: K2 em 9 árvores e caminho P3 em 6; conexo e acíclico em todos os casos. CI 53117893364 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-722-c15-subgrafo-arestas-carga-maxima-2027-01-01.md`.

- **AH.7.723-C15** — simetrias internas dos subgrafos maximizadores: grupo de ordem 2 em todas as nove órbitas; oito árvores K2 (9,6), uma K2 (9,7) e seis P3 (8,8). CI 53118134417 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-723-c15-simetrias-internas-subgrafos-maximizadores-2027-01-01.md`.

- **AH.7.724-C15** — composição da simetria local com a involução global: ordem 2 em 5 árvores, 4 em 2 e 6 em 8; simetrias coincidem no suporte em 2 árvores. CI 53118370626 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-724-c15-composicao-simetria-local-global-2027-01-01.md`.

- **AH.7.725-C15** — componentes não triviais dos grafos de adjacência: transportada (10 vértices, 30 arestas, posto do ciclo 21) e padrão (23 vértices, 156 arestas, posto 134); ambas sem pontes/articulações e com 1 bloco biconexo. Sob as 384 isometrias assinadas, cada componente tem 384 imagens distintas e estabilizador trivial. CI 53119847704 aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-725-c15-orbitas-componentes-grafo-384-isometrias-2027-01-01.md`.

- **AH.7.726-C15** — conjugação afim integral dos modelos M2/M3: matriz (P\in GL(4,\mathbb Z)) com (PH_2=H_3P) e (Pa_2=a_3); induz isomorfismo explícito dos grupos cristalográficos e homeomorfia dos quocientes afins. Verificação aritmética local aprovada; CI 53120392596 e 53120415614 aprovadas; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-726-c15-conjugacao-afim-bieberbach-m2-m3-2027-01-01.md`.


- **AH.7.727-C15** — sistema \(PH_1=H_2P\), \(Pa_1=a_2\) resolvido exatamente: todo intertwiner integral tem determinante par, logo não há conjugação linear unimodular com origem fixa M1–M2. Não exclui conjugação afim com translação nem isomorfismo abstrato. CI 53120896972 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-727-c15-obstrucao-conjugacao-integral-m1-m2-origem-fixa-2027-01-01.md`.

- **AH.7.728-C15** — solução inteira completa de \(PH_1=H_2P\): todo intertwiner tem determinante par. Logo, não há conjugação afim das ações de toro M1–M2, mesmo com translação. CI 53121520432 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-728-c15-obstrucao-conjugacao-afim-completa-m1-m2-2027-01-01.md`.

- **AH.7.729-C15** — solução inteira completa de \(PH_1=H_3P\): todo intertwiner tem determinante par, logo não existe conjugação afim das ações de toro M1–M3, mesmo permitindo translação. CI 53122250879 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-729-c15-obstrucao-conjugacao-afim-completa-m1-m3-2027-01-01.md`.

- **AH.7.730-C15** — não isomorfismo abstrato dos grupos de Bieberbach M1 e M3: o reticulado de translações é característico; um isomorfismo induziria \(P\in GL(4,\mathbb Z)\) com \(PH_1=H_3P\), impossível pois AH.729 prova determinante sempre par. CI 53122406063 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-730-c15-nao-isomorfismo-abstrato-m1-m3-2027-01-01.md`.

- **AH.7.731-C15** — centros e derivados calculados exatamente: todos têm posto 2; abelianizações \(M1: \mathbb Z^2\oplus C_2^2\), \(M2,M3: \mathbb Z^2\oplus C_2\). O reticulado de translações, o centro e o derivado são característicos. M1 distingue-se de M2/M3 por abelianização. CI 53122700068 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-731-c15-invariantes-algebricos-m1-m2-m3-2027-01-01.md`.

- **AH.7.732-C15** — inclusão do derivado no reticulado: fatores de Smith M1 (2,2), M2/M3 (1,2); centros primitivos; em todos os modelos \(D\cap Z=0\) e \(\Lambda/(D+Z)\cong C_2\oplus C_2\), índice 4. CI 53123270413 aprovada; etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-732-c15-inclusoes-reticulado-centro-derivado-2027-01-01.md`.


- **AH.7.733-C15** — série central inferior dos modelos M1–M3: \(\gamma_n=2^{n-2}D\) para \(n\ge2\), com fatores sucessivos \(C_2\oplus C_2\); grupos metabelianos, não nilpotentes e residualmente nilpotentes. CI run `53123440552` aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-733-c15-serie-central-inferior-m1-m2-m3-2027-01-01.md`.


- **AH.7.734-C15** — quocientes \(Q_k=\Gamma/2^kD\): classe nilpotente exata \(k+1\), camadas centrais sucessivas \(C_2^2\), derivado \(D/2^kD\cong C_{2^k}^2\); torsão de \(\Lambda/2^kD\) distingue M1 de M2/M3. CI run `53132800493` aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-734-c15-quocientes-nilpotentes-camadas-2027-01-01.md`.


- **AH.7.735-C15** — centros dos quocientes \(Q_k=\Gamma/2^kD\): \(Z(Q_k)\cong\mathbb Z^2\oplus C_2^2\), para M1–M3 e todo \(k\ge1\); nenhum elemento com componente de holonomia é central. CI run `53123638652` aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-735-c15-centros-quocientes-nilpotentes-2027-01-01.md`.


- **AH.7.736-C15** — centralizadores em \(Q_k\): para translações, o centralizador é todo \(Q_k\) ou o subgrupo de translações; para \(t_vg\), é \(L_k\sqcup(v+L_k)g\), abeliano. CI run `53123843965` aprovada. Diário: `diario_de_pesquisa/etapa-583cz3ah7-736-c15-centralizadores-quocientes-nilpotentes-2027-01-01.md`.


- **AH.7.737-C15** — classes de conjugação em \(Q_k\): classes de translações com tamanho 1 ou 2; classes de elementos com holonomia com tamanho \(2^{2k}\). Verificador e CI dedicada adicionados; homologação pendente.

- **AH.7.736-C15** — centralizadores em quocientes nilpotentes: homologada por CI `53123843965`.
- **AH.7.737-C15** — classes de conjugação em quocientes nilpotentes: homologada por CI `53123859581`.


- **AH.7.738-C15** — subgrupos abelianos maximais dos quocientes \(Q_k\): exatamente \(1+2^{2k}\), todos normais e auto-centralizadores. CI `53124457420` aprovada.


- **AH.7.739-C15** — interseções dos maximais abelianos e quociente central: \(Q_k/Z\cong C_{2^k}^2\times C_2\); maximais distintos intersectam-se exatamente em \(Z\). CI `53124538108` aprovada.


- **Errata AH.738–739:** corrigida a inclusão indevida \(D\subseteq L_k\) para todo k. O quociente central é generalizado diedral \(\operatorname{Dih}(C_{2^k}^2)\); os \(B_v\) só são normais para k=1. Contagem e interseções dos maximais permanecem válidas. Verificadores corrigidos, CI `53131677995` homologada.


- **AH.7.740-C15** — órbitas de conjugação dos subgrupos abelianos maximais: quatro órbitas da família \(B_v\), cada uma com tamanho \(2^{2k-2}\); \(A_k\) é fixo. CI `53124640496` aprovada.

- **AH.7.738-C15 (corrigida)** — subgrupos abelianos maximais: CI `53124100950` aprovada; contagem `1+2^(2k)`, com `B_v` normal somente para k=1.
- **AH.7.739-C15 (corrigida)** — quociente central generalizado diedral e interseções: CI `53124105804` aprovada.
- **AH.7.740-C15** — quatro órbitas de conjugação dos `B_v`, cada uma de tamanho `2^(2k-2)`: CI `53124168408` aprovada.


- **AH.7.741-C15** — normalizadores dos maximais \(B_v\): \(N(B_v)/B_v\cong C_2^2\), índice \([Q_k:N(B_v)]=2^{2k-2}\), em acordo com AH.740. CI dedicada pendente.


- **AH.7.742-C15** — ação do normalizador: \([N(B_v),N(B_v)]\cong C_2^2\), central; \(Z(N(B_v))=Z(Q_k)\), \(N(B_v)/Z\cong C_2^3\). CI dedicada pendente.

- **AH.7.741-C15** — normalizadores dos maximais: `N(B_v)/B_v ≅ C2²`, índice `2^(2k−2)`. CI `53124269685` aprovada.
- **AH.7.742-C15** — ação do normalizador e comutadores: derivado central `C2²`, centro `Z(Q_k)`, quociente por esse centro `C2³`. CI `53124357446` aprovada.


- **AH.7.743-C15** — \(\operatorname{Inn}(N_v)\cong C_2^3\), deduzido de \(N_v/Z(N_v)\). CI dedicada pendente.


- **AH.7.744-C15** — torção do centro \(C_2^2\) característica; quociente livre \(\mathbb Z^2\); parâmetros necessários de \(Aut(Z(N_v))\). CI dedicada pendente.

- **AH.7.745-C15** — auditoria e consolidação das correções AH.738–739: normalidade apenas em k=1, quociente generalized dihedral e quatro órbitas dos B_v. CI dedicada pendente.

- **AH.7.746-C15** — forma de comutadores \(\beta:F_2^3\times F_2^3\to F_2^2\), sobrejetiva e com radical zero; dados de quadrados dos levantamentos ainda necessários. CI `53131956988` homologada.
- **AH.7.747-C15** — auditoria dos quadrados dos levantamentos: tipo de \(N_v/Z(N_v)\) e forma de comutadores permanecem provisórios até cálculo integral explícito. CI `53132176981` homologada.
- **AH.7.748-C15** — prova de expoente dois: `N_v/Z(N_v) ≅ C2³`, fechando a lacuna AH.747. CI `53124873543` aprovada.
- **AH.7.749-C15** — grupo de isometrias de β: `AGL(2,2) ≅ S4`, ordem 24; levantamento a `Aut(N_v)` ainda aberto. CI pendente.
- **AH.7.750-C15** — realização integral da forma de comutadores β em M1–M3; as 24 isometrias classificadas em AH.749 aplicam-se aos três modelos. Levantamento a `Aut(N_v)` ainda aberto. CI pendente.
- **AH.7.751-C15** — imagem das isometrias de β que levantam a `Aut(N_0)`: M1 dá S4 para todo k; M2/M3 dão D8 em k=1 e S4 em k≥2. CI pendente.
- **AH.7.752-C15** — núcleo de `Aut(N_v) → Isom(β)`: descrição por estabilizador das três classes de quadrados; imagem residual de ordem 8 (M1, todos k; M2/M3, k≥2) e ordem 1 (M2/M3, k=1). CI pendente.
- **AH.7.753-C15** — módulo de torções centrais `Hom(V,T) ≅ C₂⁶`, ação da imagem `S₄`/`D₈` e órbitas dos 64 mapas; CI `53125665519` aprovada.
- **AH.7.754-C15** — estrutura integral do núcleo: `C₂⁶ × C₀`, com `C₀ ≅ C₂² × Γ_w` (caso dim W=1) ou `Γ(2)` (dim W=2); CI `53125836411` aprovada. A extensão final por G permanece sem cisão demonstrada.
- **AH.7.755-C15** — auditoria da extensão final `1→K→Aut(N_v)→G→1`: quociente G fechado por composição; cisão permanece não decidida. CI pendente.
- **AH.7.756-C15** — apresentações explícitas de `G`: `S4` nos regimes de ordem 24 e `D8` no regime de ordem 8; cisão da extensão total ainda não decidida.
- **AH.7.757-C15** — fator de extensão calculado em modelo finito de classe 2; defeitos da seção canônica não decidem cisão. CI pendente.
- **AH.7.758-C15** — critério de cobordo para levantamentos individuais; não decide a existência de seção global. CI pendente.
- **AH.7.759-C15** — equações de composição e teste de compatibilidade par a par para a seção global; cisão ainda não decidida. CI pendente.
- **AH.7.760-C15** — decomposição da obstrução de cisão em extensão quociente por H e obstrução residual em H; conclusão ainda aberta.
- **AH.7.761-C15** — imagem módulo 2 de C₀: C₂³ com núcleo Γ(2) se dim W=1; C₀=Γ(2) se dim W=2. A extensão integral continua aberta.
- **AH.7.762-C15** — ação por conjugação em C₀/Γ(2) tem imagem S₃ nos casos não triviais, homologada por CI; ação sobre Γ(2) permanece por determinar.
- **AH.7.763-C15** — núcleo da ação residual em C₀/Γ(2): V₄, com fator S₄/V₄ ≅ S₃; ação sobre Γ(2) permanece aberta.
- **AH.7.764-C15** — módulo residual homologado: soma direta do módulo trivial 1D com o módulo natural 2D de S₃ (CI run 53127696699).
- **AH.7.764-C15** — decomposição do módulo residual R como módulo trivial mais representação natural bidimensional de S₃; verificação reforçada pendente.
- **AH.7.765-C15** — reticulado de submódulos invariantes do módulo residual: apenas 0, reta fixa, plano natural e R.
- **AH.7.766-C15** — centralizador da ação residual de S₃ em GL(R): trivial; CI `53127938713` homologada.
- **AH.7.767-C15** — normalizador da ação residual de S₃ em GL(R): coincide com a imagem S₃, ordem 6; CI `53128168444` homologada.
- **AH.7.768-C15** — anel de endomorfismos equivariantes do módulo residual: F₂ × F₂; dois projetores não triviais; CI `53128336351` homologada.
- **AH.7.769-C15** — estabilizador dos fatores residuais: GL(1,2) × GL(2,2) ≅ S₃; automorfismos S₃-equivariantes apenas identidade; CI `53128590367` homologada.
- **AH.7.770-C15** — fatoração da ação residual: S₄/V₄ ≅ S₃; representação em R inflada do quociente; CI `53128818032` homologada.
- **AH.7.771-C15** — Hom_{S₃}(V₄,R) ≅ F₂: somente mapa nulo e identificação com o plano natural; CI `53128966689` homologada.
- **AH.7.772-C15** — complementos da extensão finita S₄ por V₄: enumeração de complementos e ação conjugada de V₄; CI pendente.
- **AH.7.773-C15** — Hⁿ(S₃,V_nat)=0 para todo n≥0, por LHS e ação sem fixos de C₃; CI `53129404788` homologada.
- **AH.7.774-C15** — cohomologia do módulo residual completo: Hⁿ(S₃,R) ≅ F₂ para todo n≥0, contribuição apenas da reta trivial; CI `53129547762` homologada.
- **AH.7.775-C15** — duas classes em H²(S₃,F₂): extensão cindida C₂×S₃ e pullback não cindido C₃ ⋊ C₄; CI pendente.
- **AH.7.776-C15** — H²(S₃,R) ≅ F₂: duas classes de extensões, uma cindida (ordem 24) e outra não cindida (ordem 48); CI pendente.
- **AH.7.777-C15** — classe não nula detectada em cada C₂ de reflexão e nula em C₃; CI pendente.
- **AH.7.778-C15** — restrição a C₂ de reflexão, índice 3, injeta em H²(S₃,F₂) por transferência; CI pendente.
- **AH.7.779-C15** — critério local-global: a cisão da extensão residual equivale à cisão da restrição a qualquer C₂ de reflexão; CI pendente.
- **AH.7.780-C15** — S₄ tem três Sylow-2 D₈ conjugados de índice 3; restrição detecta apenas parte 2-primária em contexto de módulo; C₀ exige extensão não abeliana; CI pendente.
- **AH.7.781-C15** — cada Sylow D₈ de S₄ contém V₄ e projeta em um C₂ de reflexão distinto de S₃; obstrução residual permanece detectada; CI pendente.
- **AH.7.782-C15** — Sylow D₈ distintos intersectam em V₄ e quaisquer dois geram S₄; CI pendente.
- **AH.7.783-C15** — ação de S₄ sobre V₄ tem imagem GL(2,2)≅S₃; três involuções locais compatíveis; CI pendente.
- **AH.7.784-C15** — pré-imagens dos Sylow se intersectam em π⁻¹(V₄) e geram E; colagem exige anular núcleo do produto amalgamado; CI pendente.
- **AH.7.785-C15** — ker(D₈ *_V₄ D₈ → S₄) ≅ ℤ por Bass–Serre e característica de Euler; cisão equivale a anular a imagem do gerador; CI pendente.
- **AH.7.786-C15** — grafo quociente de Bass–Serre é um ciclo de seis arestas; Betti₁=1; gerador do núcleo corresponde ao ciclo; CI pendente.
- **AH.7.787-C15** — árvore geradora com 5 arestas identifica uma única corda, geradora do núcleo cíclico; CI pendente.
- **AH.7.788-C15** — gerador explícito do núcleo: (ba)³, a=(2 3)∈A\V₄, b=(1 2)∈B\V₄; CI pendente.
- **Auditoria AH.7.734-C15** — CI `53132800493` aprovada; a execução anterior `53123518903` falhou.
- **AH.7.760-C15** — redução estrutural sem workflow/CI própria; não homologada por CI.
- **AH.7.789-C15** — levantamentos integrais nos modelos auxiliares; CI `53135206283` aprovada; cubo canônico é twist não trivial em H e a amostra de C0 altera o defeito; cisão global permanece aberta.
- **AH.7.790-C15** — relações completas de Coxeter; seção integral S4→Aut(N_v) construída para M1 (k=1…8) e M2/M3 (k=2…8); CI `53135972412` aprovada. Resultado restrito aos modelos auxiliares; Wh(C15) permanece aberto.
- **AH.7.791-C15** — as 512 seções de S4 dividem-se em 8 órbitas livres de tamanho 64 sob H=Hom(V,T), em 21 casos; CI 53136421356 aprovada. Ação de C0 e conjugação integral completa permanecem abertas.
- **AH.7.792-C15** — amostra de 144 elementos integrais de C0 por caso de posto um; ação induzida nas oito órbitas de H apresenta quatro permutações V4 na amostra, sem variação entre representantes amostrados do mesmo resíduo. CI 53137238678 aprovada; fatoração para todo C0 ainda não provada.
- **AH.7.793-C15** — os quatro geradores padrão de Gamma(2) agem trivialmente nas oito órbitas de seções módulo H; a ação de C0 fatora por C0/Gamma(2), com imagem V4 e núcleo de ordem 2. CI 53137462110 aprovada. Escopo: conjunto de oito órbitas, não seções individuais.
- **AH.7.794-C15** — V4 age livremente nas oito órbitas H, com decomposição 4+4; há exatamente duas classes de seções sob conjugação pelo núcleo K nos modelos auxiliares e k cobertos. CI 53137692349 aprovada.
- **AH.7.795-C15** — a ação de G=Aut(N)/K≅S4 nas duas classes de seções sob K é trivial nos 21 casos enumerados; ambas permanecem distintas sob Aut(N). CI 53138208326 aprovada. Casos D8 (M2/M3, k=1) não incluídos.
- **AH.7.796-C15** — M2/M3, k=1 (quociente D8): busca integral limitada |Uij|≤2 encontrou 1024 seções e 32 órbitas H de tamanho 32 em cada modelo. CI 53138938435 aprovada; não é classificação exaustiva.
- **AH.7.796-C15** — nos casos D8 M2/M3, k=1, busca limitada a |Uij|≤2 encontrou 1024 seções e 32 órbitas H de tamanho 32 em cada modelo. CI 53139003975 aprovada. Não é classificação exaustiva; U fora da faixa ainda pode acrescentar casos.
- **AH.7.797-C15** — em M2/M3, k=1, a ação dos geradores de Gamma(2) leva parte das 32 órbitas H para fora da amostra limitada AH.796: 32/32, 16/32, 0/32 e 32/32 imagens internas. CI 53139246898 aprovada. A amostra D8 não é fechada nem exaustiva.
- **AH.7.797-C15** — CI 53139365441 aprovada. Em M2/M3, k=1, a ação dos geradores de Gamma(2) mostra que a busca D8 limitada |Uij|≤2 não é invariante: o gerador superior mantém 16/32 imagens e o inferior 0/32 dentro da busca. Não se concluem órbitas integrais totais.
- **AH.7.798-C15** — CI 53139932105 aprovada. Em M2/M3, k=1, cada levantamento individual dos geradores D8 é parametrizado por U∈GL(2,Z) numa classe fixa U≡[[1,0],[1,1]] (mod 2) e τ∈F₂⁶; B depende do modelo/gerador e F=0. As relações simultâneas dos pares continuam por resolver.
- **AH.7.799-C15** — CI 53140327813 aprovada. Em M2/M3, k=1, busca |Uij|≤2: 256 levantamentos R, 64 levantamentos S e 1024 pares satisfazendo R⁴=S²=SRSR=1 em cada modelo. Contagem restrita à janela; não é total global nem decide cisão.
- **AH.7.800-C15** — CI 53140688176 aprovada. A relação D8 no bloco livre equivale a X=U_sU_r∈GL(2,Z), X²=I, X≡I mod 2; X=±I ou reflexões [[a,b],[c,−a]] com a ímpar, b,c pares e a²+bc=1. Blocos finitos e twists ainda pendentes.
- **AH.7.801-C15** — CI 53141033606 aprovada. Para U_r=U_s=T (X=I), todos os 4096 pares de twists τ_r,τ_s∈F₂⁶ foram testados em M2/M3, k=1; nenhum satisfaz SRSR=1. Obstrução apenas nessa fibra, não global.
- **AH.7.802-C15 (corrigida pela AH.824)** — CI 53141364070 para SRSR=1; auditoria CI 53152377342. Na fibra X=[[3,2],[-4,-3]], U_r=T e U_s=XT⁻¹, 512/4096 pares satisfazem apenas SRSR=1. Não há levantamentos R⁴=1 nem S²=1 nessa fibra; logo, não há seções D8 nela.
- **AH.7.803-C15 (escopo corrigido pela AH.824)** — CI 53141627443. Comparação correta dos conjuntos de soluções apenas de SRSR=1, não de seções D8; a fibra fixa não satisfaz R⁴=1 nem S²=1 (AH.824, CI 53152377342).
- **AH.7.804-C15 (escopo corrigido pela AH.824)** — CI 53141878404. A interseção c+W, dimensão 6 e 64 pontos, é dos conjuntos SRSR=1; não parametriza seções D8, pois a fibra fixa falha R⁴=1 e S²=1 (AH.824).
- **AH.7.805-C15 (escopo corrigido pela AH.824)** — CI 53142206795. A equivalência afim abstrata F,G relaciona conjuntos que satisfazem apenas SRSR=1; não é equivalência entre famílias de seções D8, pois a fibra fixa não satisfaz as relações individuais.
- **AH.7.806-C15 (escopo corrigido pela AH.824)** — CI 53142626535. O teste de 576 ações admissíveis continua válido para os conjuntos SRSR=1 da AH.802, mas não descreve famílias de seções D8; a fibra fixa falha R⁴=1 e S²=1.
- **AH.7.807-C15** — CI 53142937358 aprovada. Para M1–M3, k=1…8, C0 fixa os 64 elementos de H=Hom(V,T); resíduos C0 mod 2 têm ordem 8 quando dimW=1 e ordem 1 quando dimW=2. Não calcula conjugação sobre seções completas.
- **AH.7.808-C15** — CI 53143369645 aprovada. Para M2/M3, k=1, 20 matrizes U∈Γ(2) com |Uij|≤2 conjugadas sobre 1024 seções D8 por modelo; todas as imagens satisfazem as relações D8. Não classifica órbitas sob todo Γ(2).
- **AH.7.809-C15** — CI 53143775514 aprovada. Em M2/M3, k=1, as 1024 seções D8 enumeradas têm duas assinaturas emparelhadas (traços/determinantes das ações no centro livre), multiplicidades 512/512; invariância testada sob 20 conjugadores de Γ(2). Não classifica órbitas integrais.
- **AH.7.810-C15** — CI 53144047382 aprovada. Assinaturas conjuntas de nove invariantes para M2/M3, k=1: três classes de valores, multiplicidades 256, 256 e 512; invariância verificada sob 20 conjugadores amostrados de Γ(2). Não constitui classificação de órbitas.
- **AH.7.811-C15** — CI 53144499659 aprovada. Para as 1024 seções enumeradas em M2/M3, k=1: 512 pares (elíptica, reflexão) e 512 (reflexão, reflexão) em cada modelo. Classificação espectral real grosseira; não classifica órbitas integrais.
- **AH.7.812-C15** — CI 53144866335 aprovada. Dimensões racionais dos centralizadores simultâneos nas três assinaturas de M2/M3, k=1: 2, 2 e 1 (multiplicidades 256, 256 e 512). Nos 20 conjugadores Γ(2) amostrados, apenas ±I centralizam cada par. A análise integral completa nas dimensões 2 permanece pendente.
- **AH.7.813-C15** — CI 53145306172 aprovada. Nas duas assinaturas com dimensão racional 2, B=±A e o centralizador simultâneo integral é {±I,±A}; na terceira assinatura, é {±I}. Classificação aplicada aos 2048 pares enumerados em M2/M3, k=1.
- **AH.7.814-C15** — CI 53145882683 aprovada. Para os 2048 pares enumerados em M2/M3, k=1, C_GL(2,Z)(Ur,Us)∩Γ(2)={±I}; os quatro elementos dos centralizadores completos nas classes de dimensão 2 reduzem a ±I em Γ(2). Estabilizador do par, não da seção completa.
- **AH.7.815-C15 (corrigida)** — CI 53146889088 aprovada. A imagem completa de Γ(2) inclui determinante ±1: ordens 16 (mod 4) e 128 (mod 8). Os 16 pares distintos de M2/M3, k=1, dividem-se em 4 órbitas modulares de tamanho 4; pelo menos 4 classes integrais e no máximo 16 na coleção.
- **AH.7.816-C15 (corrigida)** — CI 53146988637 aprovada. Com a imagem completa de Γ(2), ordens 1024 (mod 16) e 8192 (mod 32); a partição dos 16 pares em 4 órbitas modulares de tamanho 4 persiste nos dois níveis. Pelo menos 4 classes integrais na coleção; equivalência integral dentro dos blocos não provada.
- **AH.7.817-C15** — CI 53147648524 aprovada. Para os 16 pares distintos enumerados em M2/M3, k=1, 244 conjugadores X∈Γ(2), entradas |xᵢⱼ|≤8, fornecem testemunhas explícitas; cada bloco modular módulo 4 tem quatro pares integralmente conjugados. Com a separação modular da AH.815, a coleção tem exatamente 4 órbitas integrais em cada modelo. Não estende a conclusão a todas as seções ou k.
- **AH.7.818-C15** — CI 53148045662 aprovada. Foram encontradas 64 conjugações cruzadas explícitas entre 16 pares M2 e 16 M3; grafo bipartido com quatro componentes (4+4). As quatro órbitas integrais enumeradas em M2 correspondem uma a uma às quatro de M3. Resultado no nível dos pares de matrizes, não dos grupos completos.
- **AH.7.819-C15** — CI 53148739876 aprovada. M2→M3: k=1, 8 mapas quadráticos compatíveis/8 isometrias; k=2,3, 192 mapas/24 isometrias em cada nível. Verificada a identidade de cociclo nos 64 pares de F₂³×F₂³; obtidos isomorfismos explícitos dos quocientes finitos de classe dois (ordem 128). Não prova isomorfia integral dos grupos N_v.
- **AH.7.820-C15** — CI 53149127162 aprovada. M2→M3: k=1, 8 isometrias (A,B), uma transformação central (U,F) compatível por isometria; k=2,3, 24 isometrias e oito (U,F) por isometria. Totais 8, 192 e 192; fibras uniformes. Resultado finito, sem prova de levantamento integral.
- **AH.7.821-C15** — auditoria da tentativa restrita aos cochains quadráticos canônicos; CI run 53150165543 concluída com sucesso. A busca não decide existência de seção. A inclusão das correções lineares independentes e a conclusão para os quocientes finitos pertencem à AH.7.822.
- **AH.7.822-C15** — CI 53151225976 aprovada. Sistemas afins sobre F₂ encontraram seções homomórficas para as extensões finitas de classe dois M2/M3, k=1 (D8) e k=2,3 (S4), considerando todas as 24 correções lineares dos dois levantamentos de geradores. Isso não decide a cisão integral de Aut(N_v).
- **AH.7.823-C15** — CI 53151906362 e 53151901377 aprovadas. Seção integral explícita de C₀→C₀/Γ(2): para dim(W)=1, uma involução integral R e quatro shears F formam C₂³; para dim(W)=2, quociente residual trivial. Não cinde a extensão total Aut(N_v)→G.
- **AH.7.824-C15** — CI 53152377342 aprovada. Auditoria das relações completas D8 na fibra X=[[3,2],[-4,-3]], U_r=T, U_s=XT⁻¹: 512 pares satisfazem apenas SRSR=1, mas há zero levantamentos com R⁴=1 e zero com S²=1 em M2/M3, k=1. Corrige a interpretação de AH.802–AH.806: os conjuntos afins ali calculados não são famílias de seções. AH.799 permanece evidência independente de seções em outra busca limitada.
- **AH.7.825-C15** — CI 53153103918 aprovada. Testemunhas integrais explícitas de seções D8 para M2/M3, k=1: matrizes U_r,U_s e twists τ_r,τ_s registrados no diário e capítulo; verificadas exatamente R⁴=S²=SRSR=1. Com AH.790, a extensão integral dos modelos auxiliares cinde em M1–M3, k=1,…,8. Isso não identifica os modelos com a colagem original C15 nem determina Wh(C15).
- **AH.7.826-C15** — CI 53153712735 aprovada. Classificação exata: as involuções não centrais X∈Γ(2) são P diag(1,−1)P⁻¹; há seis classes de conjugação por Γ(2), indexadas por GL(2,F₂), além de I e −I.
- **AH.7.827-C15 (corrigida)** — CI 53154991059 aprovada. O produto correto da relação D8 é X=U_sU_r. A reflexão AH.825 tem rótulo P mod 2=[[1,1],[0,1]], e AH.802 tem [[1,1],[1,0]]; são classes Γ(2) distintas. O conjugador GL(2,Z) G=[[1,0],[1,1]] não pertence a Γ(2).
- **AH.7.828-C15 (corrigida)** — CI 53154999953 aprovada. Como as reflexões AH.802 e AH.825 pertencem a classes distintas sob Γ(2), a seção AH.825 não pode ser transportada à reflexão AH.802 pelo núcleo residual C₀=Γ(2). As CIs anteriores usavam o produto incorreto U_sU_r⁻¹ e ficam sem efeito para essa conclusão.
- **AH.7.829-C15** — CI 53154957771 aprovada. Com X=U_sU_r, as 1024 seções da janela |Uᵢⱼ|≤2 em M2/M3, k=1, distribuem-se igualmente: 256 para X=I, 256 para X=−I e 256 em cada uma de duas classes de reflexão. As outras duas classes não aparecem nessa janela; não é classificação global.

## Frente editorial prioritária — Livro, Volume I

A prioridade imediata é preparar o Livro, Volume I de Teoria dos Nós. Dossiê inicial homologado por CI 53157504247; publicação Pages concluída em 53157503881, com build e testes internos das páginas editoriais aprovados. Esta frente editorial não substitui nem mistura os registros AH, que permanecem como pesquisa científica independente.

- [Dossiê editorial do Livro — Volume I](docs/livro-volume-I/index.md) — plano aprovado: Springer Nature primeiro, AMS em segunda tentativa; inglês como edição principal, português complementar; digital e impresso; revisão científica externa solicitada; ISBN/DOI e acesso aberto conforme direitos e contrato.
- [Proposta editorial em inglês](docs/livro-volume-I/proposal-en.md) — título provisório, resumo, público, comparáveis e sinopse dos 43 capítulos.
- [Matriz de capítulos 1–43](docs/livro-volume-I/chapter-map-pt.md) — 32 documentos existentes; capítulos 33–43 planejados, ainda não escritos.
- [Checklist de submissão](docs/livro-volume-I/submission-checklist.md) — itens existentes, faltantes e dependentes do autor/editora.
- [Inventário visual](docs/livro-volume-I/visual-inventory.md) — SVGs existentes e recursos ainda necessários.
- [Padrão de manuscrito](docs/livro-volume-I/manuscript-standard.md) — estrutura LaTeX, figuras, tabelas, equações, referências e índice.
- [Decisões pendentes do autor](docs/livro-volume-I/author-decisions.md).
- [Auditoria editorial dos capítulos 1–6](docs/livro-volume-I/audit-capitulos-01-06.md)
- [Figura vetorial de trabalho do movimento I (TN-V-006)](diagramas/reidemeister-I.svg) — criada; não aprovada até revisão matemática.
- [Figura vetorial de trabalho do movimento II (TN-V-007)](diagramas/reidemeister-II.svg) — corrigida; rótulo e setas reposicionados; CI/Pages aprovadas; revisão matemática pendente.
- [Figura vetorial de trabalho do movimento III (TN-V-008)](diagramas/reidemeister-III.svg) — pontas de seta separadas nos dois painéis; CI 53167613237/Pages 53167613462 aprovadas; auditoria geométrica em docs/livro-volume-I/reidemeister-math-audit.md; cruzamentos RI/RII calculados das Bézier e RIII auditado com os vértices efetivos do SVG; CI 53172381556 aprovada; seta de orientação do RI corrigida após inspeção do PDF; exportações regeneradas no artefato 18415062483; CI 53173060321 e Pages 53173059976 aprovadas; TN-V-006 corrigido com caminho único, sobrepassante contínuo e lacuna estreita; TN-V-009 espelhado; legendas PT/EN registradas; CI 53176381903 aprovada; Pages 53176381893 aprovada; PDF/EPS TN-V-006/TN-V-009 no artefato 18415763112; RII com lacunas centralizadas e tangentes alinhadas; auditoria RII/RIII agora extrai geometria dos próprios SVGs; CI 53177875871 aprovada; PDF/EPS regenerados no artefato 18417290112; revisão independente pendente. — identifica pontos fortes, lacunas, riscos e ordem recomendada de preparação das primeiras amostras.

**Ressalva C15:** a identificação da colagem geométrica original com os modelos algébricos auxiliares e a questão da torção de Whitehead associada a C15 permanecem em aberto. Nenhuma síntese editorial deve apresentar a torção C15 como resolvida.

## Movimento de Reidemeister III — realização espacial

- [Capítulo 33 — Modelo espacial explícito para Reidemeister III](docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md): isotopia ambiente F_t(x,y,z)=(x,y+t z(z−1)/2,z), com F_t^{-1} explícita; ordem projetada AC–BC–AB ↔ AB–BC–AC. O ponto triplo é apenas projetado. A correspondência exata com o SVG permanece pendente.
- Verificador racional: `verificadores/reidemeister_III_spatial_isotopy.py`.

- **Reidemeister III, versão relativa à fronteira:** Capítulo 33, seção 33.5; campo suave compacto-suportado em K=[−3/2,3/2]×[−2,2]×[−2,2], fluxo identidade na fronteira e isotopia normal-form no sub-tangle central para |t|≤1/4. Ver [Etapa editorial 015](diario_de_pesquisa/etapa-editorial-livro-volume-I-015-reidemeister-III-suporte-compacto-fronteira-fixa-2027-01-01.md). Correspondência exata com o SVG ainda pendente.

- **TN-V-008 — correspondência geométrica:** [Capítulo 34](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md). Coordenadas recalculadas diretamente dos caminhos SVG; correção de B–C After para (76360/67,20780/67). A correspondência por isotopia direta com o modelo normal-form ainda não está demonstrada.

- **Volume I — auditoria TN-V-008, etapa 017:** verificador limpo de referência antiga duplicada para B–C After; coordenada preservada em (76360/67, 20780/67); inventário editorial sincronizado em 34 capítulos. A CI deve confirmar a execução final.

- **Livro Volume I — Etapa Editorial 018:** Capítulo 33, seção 33.5, agora contém a construção explícita do campo vetorial suave compacto-suportado e a prova relativa à fronteira do bloco K. A correspondência direta com os poligonais do TN-V-008 permanece em aberto.

## Reconciliação editorial — retomada de ciclo (01/01/2027)

- Livro Volume I: 42 documentos técnicos de capítulo existentes (01–42); 43 permanece planejado, ainda sem arquivo. Capítulo 42: limitações, problemas abertos e protocolos de verificação; fontes Markdown e LaTeX de trabalho integradas ao mestre; build e inspeção pendentes. Capítulo 40: comparação restrita dos casos C21 e C15, fonte Markdown e LaTeX de trabalho integradas; build e inspeção pendentes. Capítulo 39: síntese do caso C15, resultados algébricos e lacuna topológica, fonte Markdown e LaTeX de trabalho integradas; build e inspeção pendentes. Capítulo 38: método reprodutível para torção de Reidemeister e Whitehead, síntese Markdown e LaTeX de trabalho criada; revisão e inspeção pendentes. Capítulo 37: aplicações de cadeia celulares para espaços lens, fonte e LaTeX de trabalho criados; build e inspeção pendentes. Capítulo 36: reticulados integrais de unidades e índices, fonte e LaTeX de trabalho criados; revisão e inspeção pendentes. Capítulo 35: quadrados de Milnor e Mayer–Vietoris em K-teoria, fonte e LaTeX de trabalho criados; ver docs/pesquisa/35-quadrados-de-milnor-mayer-vietoris-k-teoria.md. A antiga afirmação de inexistência de 33–43 está superada.
- Dossiê CI 53157504247 é histórico; última homologação anterior à rodada: CI 53183453388 e Pages 53183453340. Nova publicação depende da CI/Pages desta reconciliação e de inspeção pública efetiva.
- Capítulo 30: sequência técnica atualmente chega a 30.335/AH.829. AH.745 foi inserida como 30.250-A, preservando os números históricos seguintes. O antigo 30.43.2 foi desambiguado como 30.43-A. As subseções 30.301.a/b e 30.302.a/b foram tituladas para distinguir busca, consolidação e conclusão, sem apagar registros.
- A cisão integral continua sem decisão; a identificação da colagem C15 com os modelos auxiliares e a classe Wh(C15) continuam em aberto.

- [Retomada editorial 019 — reconciliação do Volume I e capítulo 30](diario_de_pesquisa/etapa-editorial-retomada-ciclo-019-reconciliacao-capitulo30-inventario-2027-01-01.md) — 34 capítulos existentes, 35–43 planejados; AH.745 em 30.250-A; numeração histórica preservada; capítulo 30 atualizado até 30.335/AH.829.


- **AH.7.830 — TN-V-008:** auditoria exata dos seis extremos e dos cruzamentos poligonais; CI dedicada `53189842166` aprovada para os certificados aritméticos. A ordem dos extremos é preservada (esquerda B–A–C; direita C–A–B), mas não existe alinhamento por uma única transformação afim (postos 6/7). A extensão PL da fronteira e a interpolação poligonal relativa aos extremos permanecem não demonstradas. Verificador: `verificadores/tn_v_008_endpoint_interpolation_audit.py`; diário AH.7.830.

- [AH.7.821-C15 — auditoria do levantamento quadrático canônico](diario_de_pesquisa/etapa-583cz3ah7-821-c15-auditoria-levantamento-quadratico-canonico-2027-01-01.md) — CI 53150165543 concluída com sucesso; busca quadrática restrita não decide existência de seção. A formulação com correções lineares e a conclusão para os quocientes finitos pertencem à AH.7.822.


- **AH.7.831 — TN-V-008:** correspondência PL explícita entre discos abstratos com seis pontos marcados, preservando a ordem cíclica (R_B,R_A,R_C,L_B,L_A,L_C). O leque de seis triângulos tem determinantes positivos e define uma homeomorfia PL orientada. A realização dos discos nos extremos reais do SVG, a interpolação dos fios e a isotopia ambiente permanecem abertas. Verificador: `verificadores/tn_v_008_marked_boundary_pl_map.py`; diário AH.7.831.

- **AH.7.839 — TN-V-008:** CI `53192749270` aprovada; 214 raízes testadas, zero incidências de extremo em segmento finito. Resultado limitado à classe testada.
- **AH.7.840 — TN-V-008:** CI `53192885161` aprovada; grafo de incidências vazio, sem prova global de ausência de interseções.
- **AH.7.841 — TN-V-008:** auditoria completa dos quatro sinais de orientação por raiz implementada; CI `53193050732` pendente. Não homologada.

- **AH.7.841 — TN-V-008:** verificador de auditoria de interseção finita implementado; CI `53193050732` ainda na fila, sem resultado homologado.
- **AH.7.842 — TN-V-008:** deduplicação por instante algébrico e auditoria de colinearidade persistente implementadas; CI `53193236660` na fila.

- **AH.7.841 — TN-V-008:** CI `53193050732` aprovada; 214 raízes em 130 chaves, zero interseções próprias e zero contatos de extremos; 214 eventos sem interseção finita.
- **AH.7.842 — TN-V-008:** deduplicação algébrica implementada; CI `53193236660` em execução na última consulta.
- **AH.7.843 — TN-V-008:** análise por projeção de pares persistentemente colineares implementada; CI `53193372882` na fila.

- **AH.7.842 — resultado homologado:** CI `53193236660` aprovada. 394 pares de segmentos, 214 registros e 214 grupos par-tempo; 0 interseções próprias, 0 contatos de extremos, 214 eventos apenas de reta-suporte; nenhum par com polinômio de orientação identicamente nulo. A busca de colinearidade persistente foi vazia neste inventário.
- **AH.7.843 — ressalva de escopo:** AH.842 não encontrou pares persistentemente colineares; a análise por projeção é, portanto, contingencial/vazia nos dados atuais. CI `53193372882` ainda em execução.

- **AH.7.843 — resultado homologado:** CI `53193372882` aprovada; zero pares persistentemente colineares, zero células projetadas. Ramo de contingência vazio para a parametrização atual.

- **AH.7.844 — síntese reproduzível de eventos TN-V-008:** verificador e workflow criados. Reexecuta AH.841, AH.836 e AH.843 e reconcilia 214 registros sem interseção finita, 217 células racionais aprovadas e zero pares persistentemente colineares. **CI própria ainda não localizada/concluída; não homologar até sucesso.**

- **AH.7.844 — homologada:** CI `53193746538` aprovada. Reexecução consistente de AH.841/AH.836/AH.843: 214 registros sem interseção finita, 217 células racionais aprovadas, zero pares persistentemente colineares. Auditoria de consistência, não prova de isotopia.

- **AH.7.845 — reconciliação dos livros de eventos:** verificador e CI criados. Distingue 108 instantes algébricos globais de 214 grupos locais par-segmentos/instante; reconcilia 214 registros brutos e zero pares persistentemente colineares. CI própria pendente.

- **AH.7.846 — livro global de eventos simultâneos:** verificador e CI criados. Agrupa registros de determinantes por instante algébrico e identifica os tipos de pares de fios envolvidos. A interpretação geométrica permanece condicionada aos testes de segmentos finitos; CI pendente.

- **AH.7.845 — homologada:** CI `53193945115` aprovada. Reconciliados 214 registros brutos, 108 instantes globais e 214 grupos locais par-segmentos/instante; 106 instantes com múltiplos registros-fonte, máximo dois; zero pares persistentemente colineares.

- **AH.7.846 — homologada:** CI `53194068459` aprovada. 214 registros, 108 instantes globais; 106 clusters múltiplos; máximo dois registros por cluster. Nenhum cluster reúne mais de um tipo de par de fios (AB/AC/BC). Coincidência temporal de determinantes não é, por si, incidência geométrica.

- **AH.7.847 — reconciliação global/segmentos finitos:** verificador e CI criados. Confronta os 108 clusters globais (nenhum com mais de um tipo de par de fios) com a auditoria de 214 raízes, todas sem interseção de segmentos finitos, em 130 chaves de pares. CI pendente; não prova exaustividade nem isotopia.

- **AH.7.847 — homologada:** CI `53194250454` aprovada. Reconciliação dos 214 registros em 108 clusters globais com 214/214 sem interseção finita, em 130 chaves de pares. Sem prova de exaustividade ou isotopia.
- **AH.7.848 — em verificação:** construção exata de um homeomorfismo PL da fronteira do retângulo que alinha os seis extremos marcados, preservando a ordem cíclica. A extensão por leque triangulado é auxiliar; não interpola os fios internos nem prova isotopia.

- **AH.7.848 — homologada:** CI `53194447272` aprovada. Alinhamento PL explícito dos seis extremos marcados, com ordem cíclica preservada e 10 triângulos de área positiva em cada triangulação. O resultado é apenas uma extensão PL da correspondência de fronteira; a isotopia interior permanece aberta.

- **AH.7.849 — inventário homologado:** CI `53194618353` aprovada. 169 pares não adjacentes de segmentos do mesmo fio, 34 intervalos distintos de eventos e 67 amostras racionais sem auto-interseção própria. A classificação dos instantes algébricos permanece pendente.

- **AH.7.850 — homologada com escopo restrito:** CI `53194804431` aprovada. 59 registros par-evento classificados; zero padrões de cruzamento próprio e zero padrões inconclusivos desse tipo. Os contatos de extremos em segmentos finitos não foram testados; simplicidade integral dos fios e isotopia não estão certificadas.

- **AH.7.851 — homologada:** CI `53194987674` aprovada. Nos 59 registros par-evento algébricos, foram encontrados zero cruzamentos próprios, zero contatos extremo-segmento, zero candidatos a sobreposição e zero segmentos degenerados. Escopo limitado à lista atual de eventos; não constitui prova de isotopia.

- **AH.7.852 — homologada:** CI `53195167228` aprovada. 169 pares de segmentos, 59 raízes isoladas e 283 células temporais abertas; zero cruzamentos próprios nas células, zero orientações persistentemente nulas e zero interseções nos diagramas extremos. Com AH.851, não há auto-interseções no inventário atual da candidata; exaustividade e isotopia ambiente permanecem ressalvas.

- **AH.7.853 — homologada:** CI `53195393518` aprovada. 59 registros reconciliados em 59 raízes algébricas distintas por gcd; intervalos isolantes estritamente separados; 228 células abertas certificadas, zero cruzamentos próprios, zero orientações persistentemente nulas e zero interseções nos extremos. Fortalece a auditoria de simplicidade individual dos fios; cruzamentos entre fios e isotopia ambiente permanecem separados.

- **AH.7.854 — em diagnóstico, não homologada:** a CI inter-fios corrigida `53195876104` identificou 14 incidências extremo-segmento e 16 mudanças de indicador por par de segmentos entre 394 pares e 214 raízes algébricas. Mudanças podem corresponder à passagem de cruzamentos por vértices PL, mas a deduplicação geométrica ainda não foi feita. Contagens estritas A–C nos extremos diferem (0→1), exigindo recontagem com incidências em vértices. Não há conclusão sobre preservação dos cruzamentos mútuos.

- **AH.7.855 — homologada no escopo de extremos:** CI `53196100980` (success) encontrou exatamente um ponto geométrico de interseção para cada par A–B, A–C e B–C nos diagramas inicial e final do disco PL comum. O cruzamento inicial A–C é representado por dois pares de segmentos adjacentes no mesmo ponto, explicando a discrepância da contagem estrita da AH.854. Eventos intermediários, alturas e isotopia ambiente permanecem abertos.

- **AH.7.856 — homologada no escopo de agrupamento de eventos:** CI `53196252523` (success). Foram isolados 108 instantes algébricos globais; 5 instantes contêm contatos finitos de extremos. Dez registros de incidência foram agrupados em 5 pontos geométricos únicos (3 A–C, 2 B–C), cada um com duas incidências segmentares coincidentes. Isso identifica cinco passagens por vértices PL, não cinco cruzamentos independentes. A preservação global dos cruzamentos, alturas e isotopia ambiente permanece aberta.

- **AH.7.857 — homologada no escopo de censo das amostras das células abertas:** CI `53196507539` (success). Foram identificados 108 instantes algébricos globais e 109 células complementares. Uma amostra racional exata de cada célula contém um único ponto geométrico de cruzamento para cada par A–B, A–C e B–C. Isso não prova, isoladamente, constância em toda a célula, nem classifica todos os instantes algébricos ou alturas.

- **AH.7.858 — homologada:** CI `53196742957` (success). AH.853/AH.851 revalidadas; 32 pares adjacentes auditados, 28 instantes de colinearidade, zero retornos/sobreposições e zero segmentos degenerados. O levantamento constante `z_A=2`, `z_B=1`, `z_C=0` preserva A>B>C em todo o movimento. Para a candidata PL específica com seis extremos fixos, obtém-se uma família contínua de embeddings e, por extensão de isotopia, uma isotopia ambiente relativa aos extremos.

- **AH.7.859 — homologada:** CI `53196999467` (success). O SVG Before corresponde combinatoriamente ao modelo normal-form do Capítulo 33 em `t=+1/4`; o SVG After, em `t=-1/4`. A ordem de cruzamentos rotulados ao longo de A, B e C e a altura A>B>C coincidem. A direção temporal do SVG é inversa à direção crescente do parâmetro do Capítulo 33. Não foi certificada conjugação ambiente ponto a ponto.


**Resultado CI AH.7.860:** execução `53197323811` concluída com sucesso. Nos painéis Before e After, os três cruzamentos rotulados AB, AC e BC têm sistemas locais de rotação cíclica compatíveis com os do modelo normal-form do Capítulo 33, por comparação exata das quatro semirretas incidentes. A comparação preserva a orientação do plano (admite apenas rotação cíclica, não reversão). Isso confirma a equivalência combinatória local das vizinhanças de cruzamento, em complemento à ordem dos cruzamentos e aos dados over/under certificados em AH.859.

**Limite:** a verificação local não constrói um homeomorfismo PL global do disco que identifique simultaneamente os seis caminhos, nem uma isotopia relativa à fronteira. Portanto, a correspondência geométrica global entre o SVG e a forma normal continua pendente.

- **AH.7.861 — homologada como obstrução planar:** CI `53197578479` (success). Nos dois painéis há 9 vértices e 9 arestas; os sistemas locais de rotação e a ordem dos seis extremos coincidem, mas a incidência rotulada dos nove trechos muda. Não existe homeomorfismo planar que preserve simultaneamente os fios A/B/C e as identidades dos cruzamentos AB/AC/BC. Isso é esperado: Reidemeister III é um movimento em 3D, não uma isotopia planar dos grafos projetados rotulados. Próxima direção: ponte tridimensional direta, não equivalência planar rotulada.

- **AH.7.862 — homologada:** CI `53197831267` (success). No modelo normal-form, (x_{AB}=0), (x_{AC}=t), (x_{BC}=t/2); os três cruzamentos projetados coincidem em (t=0), mas os pontos espaciais têm alturas 1, 0 e −1 e permanecem distintos. A transformação ambiente explícita tem jacobiano 1 e leva (C_0) a (C_t). O evento triplo é apenas da projeção. Não há identificação ponto a ponto com as poligonais SVG.

- **AH.7.863 — homologada:** CI `53198033894` (success). Foram obtidas seis reparametrizações PL estritamente crescentes, pareando os extremos marcados e os dois cruzamentos rotulados de cada fio nos painéis Before/After com a forma normal do Capítulo 33. O resultado é uma correspondência paramétrica individual dos arcos; não é equivalência planar global nem conjugação ambiente ponto a ponto.

- **AH.7.864 — homologada:** CI `53198252575` (success). Os seis eventos de cruzamento dos painéis Before/After foram verificados no modelo normal-form: os dois ramos de cada par chegam à mesma coordenada projetada, mantendo alturas distintas e ordem A>B>C. Certifica compatibilidade tridimensional do esqueleto de eventos, não um mapa dos arcos completos nem conjugação ambiente global.

- **AH.7.865 — homologada:** CI `53198455288` (success). As reparametrizações da AH.863 foram estendidas a todos os vértices das seis poligonais transportadas (76 vértices). Cada mapa individual é PL, estritamente crescente, preserva os extremos marcados e os dois cruzamentos rotulados. Isso fornece homeomorfismos PL individuais dos arcos para os arcos da forma normal; não um mapa comum do disco nem uma conjugação ambiente.

- **AH.7.866 — homologada como auditoria/retificação:** CI `53198725567` (success). A transformação (F_t) da forma normal fixa os extremos de A e B, mas desloca os dois extremos compactos de C por ((0,t,0)). Logo, AH.862 prova isotopia ambiente da configuração não marcada, não relativa aos seis extremos. A isotopia relativa à fronteira da AH.858 é uma construção separada.

- **AH.7.867 — homologada:** CI `53199263544` (success). A correção (\widetilde F_t(x,y,z)=(x,y+t(1-4x^2)z(z-1)/2,z)) fixa os seis extremos marcados, tem jacobiano 1 e inversa explícita. A imagem de C é (C_t(x)=(x,-x+t(1-4x^2),-1)). Para (t=\pm1/4), os três cruzamentos projetados são distintos e os dois eventos AC/BC são interiores. É uma família ambiente relativa aos seis extremos para o novo modelo corrigido; não está identificada com o SVG TN-V-008.

- **AH.7.868 — homologada:** CI `53199919302` (success). Para todo (t\in[-1/4,1/4]), os pares AC e BC têm exatamente um cruzamento projetado no intervalo aberto, e AB tem um em (x=0). A ordem é (x_{AC}<x_{BC}<0) para (t<0), (0<x_{BC}<x_{AC}) para (t>0), e os três coincidem em (t=0). A monotonicidade estrita e os limites nos extremos provam a unicidade para todo parâmetro; as inclinações certificam transversalidade. Os níveis (z=1,0,-1) mantêm os fios separados em 3D.

- **AH.7.869 — homologada:** CI `53200252729` (success). Para ambos os painéis, os sinais orientados (operatorname{sgn}\det(v_a,v_b)) coincidem entre SVG e forma normal: AB (+1), AC (-1), BC (-1). A hierarquia de alturas é A>B>C. Com AH.859 e AH.868, isso confirma concordância combinatória orientada dos diagramas (ordem dos cruzamentos, sinais e over/under), mas não uma conjugação ambiente ponto a ponto.

- **AH.7.870 — homologada:** CI `53200482435` (success). Consolida a assinatura orientada dos dois diagramas extremos TN-V-008 e da forma normal corrigida: ordem de Gauss rotulada coincide em cada painel; sinais orientados AB (+1), AC (-1), BC (-1); hierarquia over/under A>B>C. A ordem dos eventos se inverte em cada fio entre Before e After. É certificado dos dados combinatórios dos diagramas extremos, não uma conjugação ambiente ponto a ponto. A isotopia ambiente da candidata PL explícita permanece o resultado separado AH.858.

- **AH.7.871 — homologada:** CI `53200695244` (success). Para cada painel e cada fio A/B/C, foi construída uma aplicação PL crescente do intervalo de parâmetros que leva os quatro marcos ordenados (extremo inicial, dois cruzamentos rotulados, extremo final) da poligonal transportada do SVG aos marcos correspondentes da poligonal-alvo corrigida. As três inclinações de cada mapa são estritamente positivas. Isso dá equivalências PL individuais dos arcos, preservando orientação, extremos e cruzamentos rotulados. **Não** prova extensão conjunta a um homeomorfismo ambiente da 3-bola.

- **AH.7.872 — homologada:** CI `53200945349` (success). Os seis extremos marcados mantêm seus rótulos e pareamentos entre os painéis, mas suas coordenadas na carta do SVG transportado diferem das coordenadas normalizadas da forma normal corrigida. Logo, a identidade da carta não pode ser usada como mapa de fronteira. Isso não é obstrução a um homeomorfismo: exige incorporar uma aplicação PL explícita de fronteira marcada. AH.831 fornece um mapa abstrato de discos, cuja compatibilidade com os caminhos e com a realização 3D ainda precisa ser demonstrada.

- **AH.7.873 — homologada:** CI `53201235076` (success). Foi construído um mapa PL entre discos usando os seis extremos reais do SVG, na ordem (R_B,R_A,R_C,L_B,L_A,L_C), e os seis pontos normalizados da forma normal. Os polígonos são fracamente convexos; no Before há um trio consecutivo colinear, tratado explicitamente. Os seis triângulos de cada leque são não degenerados e têm orientação consistente; todas as razões de determinantes afins são positivas. O mapa leva os seis extremos aos correspondentes e preserva orientação. Ainda não mapeia necessariamente os caminhos completos dos três fios nem fornece extensão ambiente 3D.

- **AH.7.874 — homologada:** CI `53201644220` (success). A compatibilidade dos seis extremos foi verificada na carta do disco comum usada por AH.871. O mapa PL em leque nessa carta tem seis determinantes estritamente negativos e razões afins positivas; A, B e C têm correspondências exatas (L_A\to R_A), (L_B\to R_B), (L_C\to R_C) nos dois painéis. A primeira execução revelou que a carta do SVG bruto (AH.873) não pode ser confundida com a carta transportada ao disco comum (AH.871); a transição entre elas ainda precisa ser composta explicitamente. O teste não certifica compatibilidade dos traços interiores nem extensão ambiente 3D.

- **AH.7.875 — homologada:** CI `53201799320` (success). Foi construída a transição PL da carta de fronteira do SVG bruto (AH.873) para a carta do disco comum (AH.874), nos painéis Before e After. Os seis vértices marcados mantêm a ordem (R_B,R_A,R_C,L_B,L_A,L_C); os polígonos são fracamente convexos, os doze triângulos de leque são não degenerados e todas as razões de determinantes afins são positivas. Isso fornece um homeomorfismo PL de discos que preserva orientação e rótulos. Não certifica ainda o transporte dos traços interiores completos nem uma extensão ambiente 3D.

- **AH.7.876 — homologada como resultado negativo específico:** CI `53202330164` (success). O mapa PL em leque construído apenas com os seis extremos não transporta os traços completos do SVG aos caminhos AH.871. No Before, as falhas de inclusão imagem/referência são A (3/15), B (5/9), C (7/10). No After, os traços A/B/C saem do hexágono de seis extremos em ((920,370)), ((920,190)), ((920,430)), respectivamente; o mapa nem está definido nesses pontos. Conclusão: a construção de seis pontos não é compatível com os fios completos. Não é obstrução à existência de outro mapa de discos ou de isotopia ambiente.

- **AH.7.877 — homologada:** CI `53202654133` aprovada. Envoltórias convexas exatas dos traços completos do SVG, calculadas com todos os vértices: Before, 13 vértices de fios e hull com 5 vértices; After, 12 vértices de fios e hull com 4 vértices. Os seis extremos marcados estão na fronteira de cada envoltória, e todos os segmentos completos estão contidos. Isso fornece domínios convexos que cobrem os fios, mas ainda não uma correspondência PL comum nem isotopia. Verificador: `verificadores/tn_v_008_full_trace_convex_enclosure.py`.

- **AH.7.878 — homologada:** CI `53202953739` (success). Extração exata dos grafos planares dos traços completos: Before e After têm 15 vértices geométricos, 15 arestas subdivididas nos cruzamentos, sequência de graus (1^6,2^6,4^3), grafo conexo e (F=2), satisfazendo Euler. Cruzamentos Before: AB ((230,250)), AC ((450,250)), BC ((22800/67,20760/67)); After: AB ((450,370)), AC ((230,370)), BC ((22760/67,20780/67)). Mesmo perfil abstrato, mas isomorfismo marcado, correspondência dos fios e isotopia 3D permanecem por demonstrar.


## AH.7.879 — isomorfismo combinatório marcado dos grafos TN-V-008

- **Homologada como certificado negativo específico:** CI `53212325699` (success). As palavras dos vértices marcados, do extremo L ao R, são Before: A (L_A<AB<AC<R_A), B (L_B<AB<BC<R_B), C (L_C<BC<AC<R_C); After: A (L_A<AC<AB<R_A), B (L_B<BC<AB<R_B), C (L_C<AC<BC<R_C). A ordem dos dois cruzamentos inverte-se em cada fio, e as nove arestas marcadas mudam. Portanto, não existe isomorfismo que preserve simultaneamente os extremos nomeados, os rótulos dos fios, os cruzamentos AB/AC/BC e a orientação L→R. É uma obstrução planar marcada, não uma obstrução à isotopia ambiente 3D.



## AH.7.880 — isomorfismo não marcado com seis extremos fixos

- **Homologada como certificado negativo específico:** CI inicial `53214440129` e verificação corrigida `53215334528` (success). O verificador reconstrói exatamente os dois grafos completos do SVG TN-V-008, com 15 vértices e 15 arestas cada. Fixando individualmente `L_A`, `L_B`, `L_C`, `R_A`, `R_B`, `R_C`, A primeira busca, que preservava também as subdivisões de grau 2, testou 4320 bijeções. Como vértices de grau 2 não são intrínsecos ao grafo topológico, a versão corrigida os suprimiu: o núcleo tem 9 vértices e 9 arestas, restando 3! = 6 permutações dos três vértices de grau 4. Nenhuma preserva as arestas: há zero isomorfismos topológicos endpoint-fixos, mesmo esquecendo rótulos de fios e pares de cruzamento. Também não há isomorfismo compatível com sistemas de rotação, nem preservando nem revertendo orientação. É uma obstrução a um homeomorfismo planar entre os grafos fixos com os seis extremos nomeados; não obstrui isotopia ambiente 3D, que pode alterar a projeção. Verificador: `verificadores/tn_v_008_unmarked_endpoint_fixed_graph_isomorphism.py`; diário: `diario_de_pesquisa/etapa-583cz3ah7-880-tn-v-008-isomorfismo-nao-marcado-extremos-fixos-2027-01-01.md`.

**Ressalvas consolidadas do TN-V-008:** AH.854 continua não homologada (CI `53195876104` falhou); AH.855–856 não certificam constância global dos cruzamentos/over-under; AH.876 refuta apenas o leque específico de seis extremos; AH.858/AH.881 certificam a candidata PL interpolada a partir dos dois painéis SVG após transporte ao disco comum; ela ainda não está identificada ponto a ponto com a forma normal do Capítulo 33. AH.879 e AH.880 são obstruções a isomorfismos entre os grafos de projeção fixos, não a isotopia ambiente 3D. AH.882–883 fornecem a ponte ambiente dos diagramas extremos à forma normal corrigida, relativa aos seis extremos, sem conjugação ponto a ponto nem mapa planar comum. Há isotopia ambiente da candidata PL entre os painéis, relativa aos seis extremos marcados (AH.858/AH.881), mas não uma isotopia que fixe toda a fronteira do disco de projeção nem uma conjugação ponto a ponto com a forma normal do Capítulo 33. Wh(C15) permanece em aberto.


## AH.7.881 — separação espacial uniforme e extensão relativa

CI `53215873163` (success). A AH.881 reexecuta AH.858/AH.851/AH.853 e confirma seis extremos fixos, 38 trajetórias de vértices PL, contenção uniforme em `[-100,100]^2`, níveis constantes `z_A=2`, `z_B=1`, `z_C=0` e separação vertical mínima 1 entre fios distintos. Com a ausência de auto-interseções e a regularidade dos segmentos adjacentes já auditadas, cada instante é uma união de três intervalos PL embutidos. O teorema PL de extensão de isotopias fornece extensão ambiente relativa aos seis extremos. Isso não fixa a fronteira inteira do disco de projeção nem identifica ponto a ponto a família com a forma normal do Capítulo 33. Verificador: `verificadores/tn_v_008_uniform_spatial_separation.py`; diário: `diario_de_pesquisa/etapa-583cz3ah7-881-tn-v-008-separacao-espacial-uniforme-2027-01-01.md`.


## AH.7.882 — ponte PL para os extremos da forma normal

CI `53217136637` (success). Um mapa PL comum de discos, com 18 triângulos de leque não degenerados e seis extremos correspondidos exatamente, transporta os representantes PL da forma normal ao disco comum. Em cada painel, os arcos SVG e os arcos-alvo correspondentes são arcos PL próprios com os mesmos extremos. O teorema PL de isotopia de arcos fornece isotopias de disco relativas à fronteira; como os fios ocupam alturas distintas, elas se estendem em faixas disjuntas e compõem uma isotopia ambiente do tangle relativa à fronteira do cilindro. A construção depende de z e não fornece um mapa planar comum, preservando a obstrução AH.861. Verificador: `verificadores/tn_v_008_normal_form_endpoint_bridge.py`; diário: `diario_de_pesquisa/etapa-583cz3ah7-882-ponte-pl-alturas-separadas-forma-normal-2027-01-01.md`.


## AH.7.883 — fatoração pela forma normal corrigida

CI `53217136631` (success). A ponte AH.882 identifica cada painel SVG com o representante PL extremo correspondente. A AH.883 verifica que o arco C desse representante e o arco analítico corrigido do Capítulo 33 são arcos próprios simples com os mesmos extremos e os mesmos marcos algébricos; A e B coincidem. O teorema PL de isotopia de arcos permite a identificação por isotopias individuais em faixas de altura disjuntas. A transformação ambiente corrigida de AH.867 conecta `t=+1/4` a `t=−1/4`, com jacobiano 1 e seis extremos fixos. Compondo as pontes, os dois painéis SVG são ambientemente isotópicos relativamente aos seis extremos através da forma normal corrigida. Não é conjugação ponto a ponto nem fórmula explícita única da isotopia composta. Verificador: `verificadores/tn_v_008_composite_normal_form_isotopy.py`; diário: `diario_de_pesquisa/etapa-583cz3ah7-883-composicao-isotopia-forma-normal-2027-01-01.md`.


## AH.7.884 — isotopia explícita por gráficos

A AH.884 constrói, para cada painel, `f_s(x)=(1-s)g(x)+s f(x)`, onde `g` é a interpolação PL dos quatro nós do arco C (extremos e cruzamentos AC/BC) e `f(x)=-x+t(1-4x²)` é a curva corrigida. Os dois gráficos coincidem nos quatro nós. A monotonicidade estrita de `f`, `f-x` e de suas interpolações nodais mostra que, para todo `s`, C_s tem exatamente os cruzamentos AC/BC marcados; a origem permanece fora de C_s, e AB continua cruzando apenas na origem. Esta é uma isotopia explícita por gráficos, em geral não PL nos instantes intermediários. CI final `53218298563`; verificador `verificadores/tn_v_008_explicit_graph_arc_isotopy.py`; diário `diario_de_pesquisa/etapa-583cz3ah7-884-isotopia-explicita-grafos-corrigidos-2027-01-01.md`. A ponte SVG→PL de AH.882 continua apoiada no teorema PL de isotopia de arcos.

 
## AH.7.885 — isotopia PL explícita dos seis arcos (02/01/2027)

- **Homologada:** CI `53226088409` (success). Para os seis arcos (A, B, C nos painéis before/after), a subdivisão comum exata, a simplicidade, a interseção apenas nos extremos, as lentes poligonais e 69 triângulos não degenerados certificam homeomorfismos PL de discos e isotopias PL individuais relativas aos extremos. Com AH.858/AH.882, a composição dá isotopia ambiente do tangle relativa à fronteira do cilindro. Não fornece um homeomorfismo planar único para os três fios nem resolve AH.854, C15 ou Wh(C15). Verificador: `verificadores/tn_v_008_explicit_arc_isotopy.py`.

## AH.7.886 — censo de cruzamentos únicos nas células abertas (02/01/2027)

- **Homologada no escopo restrito:** CI `53229600506` (success). As 108 raízes algébricas globais particionam o parâmetro em 109 células abertas não vazias. Em um representante racional exato de cada célula, o censo por pontos geométricos únicos foi AB=1, AC=1 e BC=1, constante em todas as células. Isso elimina a discrepância de contagem genérica no interior das células e complementa AH.855/AH.856. Não classifica, sozinho, os tipos locais de todos os eventos nos instantes algébricos, não certifica over/under e não substitui a extensão ambiente. AH.854 permanece não homologada como auditoria completa. Verificador: `verificadores/tn_v_008_unique_crossing_open_cell_census.py`.


## AH.7.887 — classificação algébrica dos eventos de orientação (02/01/2027)

- **Homologada no escopo algébrico restrito:** CI `53229926820` (success). Em 108 instantes algébricos, foram classificadas 214 incidências de polinômios de orientação; todas mudam de sinal, sem contatos de sinal preservado nem raízes nos extremos. Distribuição: AB=8, AC=122, BC=84. Isso não equivale à classificação topológica dos cruzamentos nem à auditoria over/under; AH.854 permanece não homologada. Verificador: `verificadores/tn_v_008_orientation_event_classification.py`.


## AH.7.888 — ordem over/under nas células abertas (02/01/2027)

- **Homologada no escopo genérico:** CI `53230244035` (success). Em 109 células abertas, 327 observações (um cruzamento por par em cada célula) confirmaram a ordem vertical constante A sobre B, A sobre C e B sobre C, usando níveis z_A=2, z_B=1, z_C=0. Não classifica separadamente os instantes algébricos; AH.854 permanece não homologada como auditoria completa. Verificador: `verificadores/tn_v_008_generic_cell_over_under.py`.


## AH.7.889 — reconciliação diagnóstica dos livros de eventos (02/01/2027)

- Diagnóstico em CI: comparar AH.856 (108 tempos, 10 incidências, 5 pontos) com AH.847 (214/214 raízes sem interseção finita). A divergência é preservada, não resolvida; não autoriza classificar nascimentos/desaparecimentos nem homologar AH.854. Verificador: `verificadores/tn_v_008_event_ledger_discrepancy.py`.


## AH.7.890 — comparação exata dos predicados de incidência (02/01/2027)

Verificador `verificadores/tn_v_008_event_incidence_predicate_crosscheck.py`: compara, nos mesmos eventos algébricos e segmentos, o teste por produto escalar de AH.856 com o teste coordenado de AH.841. A etapa é diagnóstica e depende de CI; não reconcilia, sozinha, a enumeração das raízes nem homologa AH.854.
