# Reconstrução visual parcial de G2 para L=3 — figuras omega_3 e omega_4

Data: 2026-12-17  
Fonte primária: Carmi & Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, G2, figuras `omega_3.png` e `omega_4.png`.

## Escopo desta inspeção

As figuras oficiais `omega_3.png` e `omega_4.png` foram abertas e comparadas visualmente. As figuras `omega_1.png` e `omega_5.png` não ficaram acessíveis no visualizador usado nesta sessão. Portanto, esta nota registra apenas o que é observável nas duas imagens intermediárias e não tenta completar a transcrição do diagrama inteiro.

## Observações visuais seguras

1. As duas figuras mostram o mesmo arranjo exterior: dois fios verticais orientados para cima, um à esquerda e outro à direita, ligados pela região central sinuosa.
2. A região central conserva a mesma sequência aparente de ramos e as mesmas setas de orientação nas duas figuras.
3. As diferenças visuais concentram-se nas vizinhanças circuladas em verde, junto aos dois fios verticais:
   - em `omega_3.png`, a vizinhança esquerda contém um pequeno trecho tracejado/oculto na parte inferior; a vizinhança direita apresenta uma pequena volta/retorno junto ao ramo superior;
   - em `omega_4.png`, a vizinhança esquerda apresenta um pequeno retorno junto à extremidade inferior; a vizinhança direita apresenta uma volta compacta no ramo superior.
4. A legenda matemática da fonte associa a passagem `omega_3 -> omega_4` à etapa `2 × R1`. Isso é compatível com a leitura de que os dois laços locais são removidos, um em cada extremidade, mas a inspeção raster isolada não permite atribuir com segurança crossing IDs, sinais locais ou a ordem de passagem por cada ramo.

## O que ainda não pode ser certificado

- correspondência inequívoca entre cada pequeno laço visível e o crossing extremo (z_L) ou (z_R);
- over/under em cada cruzamento durante o movimento;
- rotação cíclica dos quatro semiarcos em cada crossing;
- discos de suporte explícitos para cada R1;
- transcrição PD/DT ou Gauss completa;
- verificação independente de que as duas remoções são movimentos R1 válidos no diagrama orientado.

## Protocolo de transcrição para a próxima etapa

Para cada crossing local, registrar antes e depois:
- identificador provisório e posição (extremo esquerdo/direito);
- quatro semiarcos na ordem cíclica;
- par de semiarcos que pertence ao mesmo fio;
- relação over/under;
- orientação de cada semiarco;
- sinal do crossing na convenção da fonte;
- disco local contendo apenas o crossing e o laço a remover;
- fronteira do disco e fios que a atravessam.

A transcrição só será promovida a certificado quando `omega_1`, `omega_3`, `omega_4` e `omega_5` puderem ser comparadas e os dados combinarem com os movimentos (2R3), (2R1) e (R2) descritos no texto.

## Conclusão provisória

A comparação visual parcial sustenta a localização das duas simplificações R1 nas extremidades do desenho intermediário. Ela não é suficiente para reconstruir os crossing IDs ou certificar geometricamente G2. A sequência formal do artigo continua sendo a fonte da afirmação (2R3+2R1+R2); esta nota é uma inspeção visual auxiliar, não uma nova prova.


## Aditamento após acesso direto às figuras oficiais (revisão)

Em consulta posterior ao HTML oficial, as figuras `omega_3.png` e `omega_4.png` foram abertas diretamente. Esta inspeção permite corrigir e precisar a descrição visual anterior:

- Em `omega_3`, as duas regiões verdes ainda contêm pequenas voltas locais junto aos dois fios verticais.
- Em `omega_4`, essas voltas foram removidas: à esquerda resta uma pequena extremidade/curva de retorno sem o laço anterior; à direita a pequena volta superior desaparece.
- A parte central do desenho permanece visualmente inalterada entre as duas figuras.
- A legenda textual da fonte identifica precisamente esta transição como (2\times R1), depois da transição anterior (2\times R3).

**Limite da leitura:** os desenhos são esquemáticos e não trazem identificadores de crossing nem uma codificação explícita dos quatro semiarcos. A comparação visual confirma a alteração local esperada para dois R1 no nível ilustrativo, mas não determina sozinha os discos de suporte nem uma prova combinatória formal dos movimentos.

A fonte também mostra explicitamente que o estado inicial e o final da sequência são rotulados, respectivamente, por
[
([s,s;s,s];Z=(s,s,s))
quad\longrightarrow\quad
([s,s;s,s];Z=(-s,s,s)).
]
Assim, o estado final tem um sinal oposto e dois sinais (s) para (L=3), conforme a descrição algébrica geral em G2.

**Correção de rastreabilidade:** os resultados de imagem obtidos nesta inspeção correspondem a `omega_3.png` e `omega_4.png`; não se deve inferir que `omega_1.png` ou `omega_5.png` foram visualmente inspecionadas. A nota permanece parcial.


## Revisão decisiva: prancha completa no PDF oficial, página impressa 46

A figura completa de (L=3) foi inspecionada no PDF oficial arXiv:2606.22410v1, página impressa 46 (página PDF de índice 45). Essa prancha contém a sequência inteira em três linhas; portanto, a reconstrução não precisa depender de localizar arquivos raster nomeados `omega_1.png) etc. A nomenclatura anterior de arquivos individuais deve ser tratada apenas como referência de tentativa, não como identificação canônica dos estágios.

### Leitura da prancha, em ordem

1. **Superior esquerdo — estado inicial:** dois fios externos verticais orientados para cima, conectados pela região central de twist; (Z=(s,s,s)).
2. **Superior direito — após (2\times R3):** duas regiões circuladas, uma em cada extremidade, mostram o deslocamento local dos crossings extremos através dos fios/ramo do seed. A região central entre as duas zonas permanece desenhada.
3. **Centro esquerdo — entrada da etapa (2\times R1):** a configuração obtida após os R3 é repetida como origem da segunda transformação.
4. **Centro direito — após (2\times R1):** as duas pequenas voltas locais das extremidades foram removidas; a parte central do twist e os fios externos permanecem.
5. **Inferior esquerdo — entrada da etapa R2:** configuração imediatamente anterior à inserção do par cancelável.
6. **Inferior direito — após R2:** o desenho final volta a exibir três crossings no bloco residual, com o estado rotulado (Z=(-s,s,s)).

### O que a figura realmente permite concluir

- A prancha confirma visualmente a ordem global (2R3\to2R1\to R2).
- As duas zonas extremas são tratadas simetricamente nas duas primeiras etapas.
- A transformação final insere um par cancelável e muda a palavra de sinais homogênea ((s,s,s)) para uma palavra com um sinal oposto ((-s,s,s)).
- A legenda e o texto formal da Proposição 5.12 identificam os movimentos e a equivalência relativa à fronteira do disco de plantio.

### O que continua fora do certificado

A prancha é uma ilustração topológica, não um diagrama combinatório codificado. Não fornece IDs persistentes de crossings, lista de semiarcos, rotações cíclicas, Gauss code ou PD code. Assim, não é possível produzir honestamente um certificado mecânico de R3/R1/R2 apenas a partir da figura rasterizada. A próxima formalização deve codificar cada estágio como um tangle planar com fronteira fixa, incluindo a ordem dos pontos de interseção da fronteira e as relações over/under, e só então verificar cada movimento local.

### Correção de rastreabilidade

A referência visual primária agora é a prancha completa do PDF, página impressa 46, e não a suposição de que os arquivos `omega_1.png` e `omega_5.png` tenham sido inspecionados separadamente. Esta revisão substitui a pendência anterior de localizar tais arquivos para fins de compreender a sequência ilustrada; não substitui a transcrição combinatória ainda ausente.


## Artefato de trabalho para transcrição combinatória

Criado `data/g2_L3_tangle_transcription.template.json`. O arquivo fixa quatro estágios abstratos e três blocos de movimentos conforme a prancha, mas deixa vazios os crossings, semiarcos, incidências e discos de suporte. Campos não determinados pela imagem permanecem explicitamente como `UNASSIGNED`/listas vazias. Os campos `verified` permanecem falsos.

O template impede que a sequência textual da fonte seja confundida com um certificado computacional. Para promovê-lo, será necessário transcrever a imersão planar e provar que cada suporte local contém exatamente o padrão de R3, R1 ou R2 correspondente, mantendo a fronteira fixa.


## Validador de consistência e prontidão da transcrição

Foi criado `scripts/verify_g2_L3_transcription_readiness.py`.

Modo padrão:
```bash
python scripts/verify_g2_L3_transcription_readiness.py
```
Confere a sequência de quatro estágios e o livro-caixa (2R3\to2R1\to R2), incluindo comprimentos (3\to3\to1\to3) e a palavra final com exatamente um sinal oposto.

Modo de prontidão geométrica:
```bash
python scripts/verify_g2_L3_transcription_readiness.py --require-complete
```
Deve falhar enquanto os crossing IDs, quatro semiarcos, relações over/under, orientações e discos locais permanecerem sem transcrição. Esse modo evita que o template vazio seja confundido com certificado.

**Limite:** mesmo quando os campos estiverem preenchidos, o programa verifica completude estrutural dos dados, não a validade topológica dos movimentos. Uma revisão matemática independente continua necessária.


## Testes de regressão do validador

Criado `scripts/test_g2_L3_transcription_readiness.py`, com seis testes:
1. template de referência passa na auditoria de bookkeeping;
2. template vazio falha no modo `--require-complete`;
3. multiplicidade incorreta do sinal oposto é rejeitada;
4. comprimento incorreto do estágio intermediário é rejeitado;
5. reordenação dos movimentos é rejeitada;
6. ID duplicado de estágio é rejeitado.

Execução prevista a partir da raiz:
```bash
python -m unittest discover -s scripts -p 'test_g2_L3_transcription_readiness.py' -v
```

Os testes exercitam o validador de estrutura; não certificam movimentos topológicos.


## Auditoria visual direta da figura L=3 (PDF, página impressa 46)

A página 46 do PDF v1 foi reaberta em resolução de página inteira. A figura contém três transições, dispostas em três faixas, com duas vizinhanças locais destacadas em verde em cada etapa:

- **Estado inicial, faixa superior à esquerda:** bloco de três cruzamentos do twist, rotulado (Z=(s,s,s)), com os quatro fios/portos externos verticais e as orientações indicadas por setas.
- **Primeira transição, faixa superior:** rótulo (2\times R3). A figura destaca simultaneamente as duas extremidades do bloco; o estado do twist continua com três sinais (s).
- **Segunda transição, faixa central:** rótulo (2\times R1). As duas vizinhanças extremas são novamente destacadas; o desenho à direita mostra apenas o cruzamento central residual, compatível com (L-2=1).
- **Terceira transição, faixa inferior:** rótulo (R2). O desenho final à direita volta a ter três cruzamentos, agora com palavra (Z=(-s,s,s)), conforme a legenda impressa.

### O que a figura permite registrar sem inferência adicional

1. A ordem das operações é (2R3\to2R1\to R2).
2. O primeiro estágio preserva a contagem 3; o segundo reduz a contagem para 1; o terceiro restaura a contagem para 3.
3. A legenda final identifica exatamente um sinal oposto e dois sinais (s).
4. As marcações verdes indicam as regiões locais relevantes para as operações; elas não fornecem, por si só, uma parametrização dos discos nem a identificação dos pontos de interseção da fronteira.

### Limite da transcrição

A figura é um desenho esquemático de tangle. Mesmo com a leitura visual direta, não é possível atribuir de modo inequívoco IDs a cada crossing, ordenar ciclicamente os quatro semiarcos em cada vértice, nem codificar todos os over/under e portos de fronteira sem uma convenção explícita de coordenadas e uma leitura ampliada dos traços. Por isso, **nenhum Gauss code, PD code ou certificado de Reidemeister foi preenchido**. A contabilidade visual confirma os estados e a sequência anunciada pelo texto, mas não constitui uma verificação computacional da isotopia relativa à fronteira.

Fonte primária: Carmi–Cohen, arXiv:2606.22410v1, figura de conversão para (L=3), página impressa 46 (PDF, página 46).


## Endurecimento do validador e CI dedicada

O validador foi endurecido para tratar entradas malformadas como erros de validação, sem exceções inesperadas: raiz JSON não-objeto, estágios não-objeto, ledger ausente/não-lista, lista de crossings malformada e crossings não-objeto. O modo completo também exige explicitamente listas para incidências e discos.

Foram acrescentados cinco testes adversariais de entrada malformada. Foi criado o workflow dedicado `.github/workflows/test-g2-l3-readiness.yml`, acionado apenas quando arquivos do validador, teste, template ou próprio workflow mudam. Ele executa:
- os testes unittest;
- o modo normal do verificador;
- uma checagem de que o template deliberadamente vazio é rejeitado em `--require-complete`.

**Estado:** arquivos publicados; a execução CI correspondente ainda precisa ser observada. Mesmo se passar, o workflow valida robustez do software e bookkeeping, não a topologia dos diagramas nem a validade geométrica de R3/R1/R2.


## Extensão algorítmica da contabilidade do colapso G2

O verificador `scripts/verify_g2_residual_word_collapse.py` já cobria (L=3,5,7,9) e os dois sinais. Foi acrescentada uma suíte separada `scripts/test_g2_residual_word_collapse.py` para:
- testar ambos os espelhamentos de sinal;
- varrer todos os comprimentos ímpares de 3 a 31;
- conferir as palavras finais explícitas para (L=9);
- rejeitar comprimentos pares, comprimentos menores que 3 e entradas excepcionais não homogêneas.

A CI dedicada foi ampliada para executar também essa suíte e para disparar em PRs que alterem o verificador/testes de palavras.

**Interpretação matemática:** isso testa a consequência combinatória da construção descrita na Proposição 5.12(G2): retirar os dois crossings extremos deixa (L-2); a inserção do par RII restaura (L), com (L-1) sinais (s) e um sinal (-s). Não modela a posição planar, os fios, os over/under ou os discos de suporte; logo, não certifica R3/R1/R2.


## Resultado da CI ampliada — execução #4

A primeira execução da suíte ampliada (#2) detectou um erro no próprio teste de espelhamento: um identificador textual `nine` havia permanecido em uma expressão Python, gerando `NameError`. O erro foi corrigido para o literal numérico `9`; não era uma falha do algoritmo de colapso.

Na execução #4:
- 11 testes de prontidão/transcrição passaram;
- 6 testes de palavras residuais passaram;
- a verificação do bookkeeping do template passou;
- a checagem negativa confirmou que o template vazio continua rejeitado em modo completo.

**CI:** run `50158562734`, job `154674969891`, conclusão `success`.

Total: **17 testes automatizados aprovados**. O resultado cobre validação de dados e contabilidade de sinais; não certifica a geometria dos movimentos de Reidemeister.


## Auditoria da convenção de ordem da palavra residual

Foi identificada e registrada uma diferença aparente de escrita entre duas representações que não deve ser confundida com divergência matemática:

- o bookkeeping do verificador coloca o par RII no fim da palavra: (Z^{ne}_s=(s,\ldots,s,-s));
- a figura final para (L=3) escreve a palavra como ((-s,s,s)).

Para (L=3), as palavras são reversas uma da outra. Isso é compatível com a leitura do mesmo twist a partir de extremidades opostas, mas **não autoriza** afirmar que a ordem linear é intrinsecamente irrelevante: é necessário fixar a orientação do eixo do twist/ordem dos crossings antes de comparar palavras para (L>3).

Foi adicionado um teste de regressão que, para ambos os sinais e todo (L) ímpar de 3 a 31, verifica a relação de reversão entre a convenção algorítmica e a convenção de escrita da figura. O teste verifica a transformação de palavras sob reversão; não prova que as figuras completas sejam isotópicas nem fixa a orientação geométrica do eixo.


### CI da auditoria de ordem

A nova verificação de reversão da palavra passou na CI dedicada:
- run `50158766138`, execução #5;
- job `unit-tests`, conclusão `success`.

A suíte agora contém 18 testes no total: 11 de prontidão/transcrição e 7 de palavras residuais/convenção de ordem. A CI confirma os testes e o bookkeeping automatizado; não confirma a interpretação geométrica da orientação do eixo.


## Correção de escopo do teste de ordem

A auditoria posterior identificou que o teste anterior aplicava a relação visual da figura L=3 a todos os comprimentos ímpares até 31. Isso extrapolava a evidência disponível: a figura diretamente inspecionada é apenas L=3. O teste foi corrigido para comparar as duas convenções somente em L=3 e para ambos os sinais.

A identidade algébrica de reversão para palavras maiores continua verdadeira como operação sobre tuplas, mas não é apresentada como convenção geométrica confirmada pela figura. Para L>3, a orientação e a enumeração dos crossings permanecem pendentes de transcrição da construção geral.


### CI após a correção de escopo

A versão que restringe a comparação visual a L=3 passou na CI dedicada: run `50158950132`, job `unit-tests`, conclusão `success`. A correção não altera a contagem de testes; remove apenas a extrapolação indevida da evidência visual para L>3.


## Endurecimento do validador de completude (auditoria adversarial)

A revisão do verificador encontrou uma fragilidade: antes, uma transcrição podia marcar quatro semiarcos repetidos como “completos”, e o ledger aceitava identificadores vazios de discos de suporte desde que a lista tivesse o comprimento esperado. Isso era apenas uma checagem de preenchimento, não de consistência mínima.

O validador foi endurecido para exigir, em cada crossing:
- quatro identificadores de semiarcos não vazios e distintos;
- igualdade entre os conjuntos de semiarcos cíclicos e orientados;
- identificadores de crossings distintos globalmente;
- semiarcos sem reutilização entre crossings distintos.

Para cada movimento marcado como verificado, agora exige também identificadores de discos de suporte não vazios e distintos, na quantidade declarada. A validação de valores aninhados malformados foi protegida para retornar erro, em vez de lançar exceção.

Foram adicionados quatro testes adversariais: IDs de crossing duplicados, semiarcos repetidos, estruturas aninhadas malformadas e discos de suporte vazios. A fixture positiva de completude usa agora IDs e semiarcos distintos por estágio; um dos testes foi ajustado para introduzir efetivamente uma duplicação, e não repetir o valor já existente.

**Limite importante:** isso continua sendo uma validação de consistência de dados. Não verifica a topologia do grafo planar, as rotações geométricas, a relação over/under em contexto, nem a validade dos movimentos Reidemeister. O status do template oficial permanece `template_untranscribed`; nenhum dado geométrico foi preenchido por suposição.


### CI do endurecimento adversarial

A CI dedicada executou o endurecimento do validador:
- run `50159481996`, execução #11;
- job `unit-tests`, conclusão `success`;
- passos de regressão, bookkeeping do template e rejeição do template incompleto concluídos com sucesso.

A suíte agora contém 22 testes: 15 de prontidão/transcrição e 7 de palavras residuais. A aprovação atesta as regras de validação automatizadas, não uma transcrição topológica real.


## Correção de escopo: identidades persistentes entre estágios

Uma revisão adicional do endurecimento anterior revelou uma condição excessiva: exigir unicidade global de IDs de crossing e semiarcos em todos os estágios impediria a identificação legítima de elementos que persistem de um diagrama ao seguinte. Os estágios S0–S3 são diagramas sucessivos; a mesma identidade pode, portanto, reaparecer entre estágios. A unicidade relevante é local a cada diagrama.

O validador foi corrigido:
- IDs de crossing devem ser únicos dentro de cada estágio;
- identificadores de semiarcos/incidências devem ser consistentes e não duplicados dentro de cada estágio;
- IDs e semiarcos persistentes podem reaparecer em estágios diferentes.

Os testes agora cobrem tanto a rejeição de duplicatas dentro de um mesmo estágio quanto a aceitação de identidades persistentes entre estágios. Essa distinção evita confundir continuidade topológica com duplicação inválida.

A alteração foi enviada ao branch `main`. A execução de CI correspondente ainda não foi confirmada; portanto, não declaro esta correção homologada. A validação continua estrutural e não certifica isotopia nem movimentos Reidemeister.


### CI da correção de identidade entre estágios

A correção de unicidade local por estágio passou na CI dedicada:
- run `50159735554`, execução #13;
- job `unit-tests`, conclusão `success`;
- regressões, bookkeeping e rejeição do template incompleto: todos os passos concluídos com sucesso.

A suíte passa a totalizar **23 testes**: 16 de prontidão/transcrição e 7 de palavras residuais. A mudança foi importante porque evita rejeitar a persistência legítima de crossing IDs e semiarcos entre diagramas sucessivos.


## Livro-caixa de identidade dos crossings entre estágios

Foi criado um verificador separado, `scripts/verify_g2_crossing_lineage.py`, acompanhado por `scripts/test_g2_crossing_lineage.py`. A finalidade é formalizar, sem preencher dados que a figura não fornece, a contabilidade de identidade dos crossings nas transições S0→S1→S2→S3.

O esquema exige que cada transição particione os crossings em três classes disjuntas: `persistent`, `removed` e `introduced`. As regras estruturais são: R3 preserva os crossings; os dois R1 removem dois crossings no total; um R2 introduz um par de crossings. As classes devem reconstruir exatamente os conjuntos de IDs dos estágios de origem e destino.

O template oficial contém agora `crossing_lineage: []`, deliberadamente vazio. Nenhuma identidade foi inferida da prancha L=3.

A suíte contém nove testes, incluindo partição exata, disjunção, contagens R1/R2, preservação em R3 e entradas malformadas. CI dedicada:
- run `50160510978`, execução #17;
- job `unit-tests`, conclusão `success`.

**Escopo:** o livro-caixa verifica apenas consistência de identidades e contagens. Não verifica incidência planar, over/under, sinais, discos de suporte ou isotopia. A transcrição real continua pendente.


## Auditoria adversarial do livro-caixa de crossings — revisão 2

A auditoria encontrou dois falsos positivos potenciais no verificador de linhagem: um conjunto de quatro diagramas vazios poderia satisfazer partições vazias; e uma identidade removida poderia ser reutilizada mais tarde como se fosse um crossing novo. Foram corrigidos:

- cardinalidades obrigatórias do livro-caixa L=3: S0=3, S1=3, S2=1, S3=3;
- conjunto de estágios estritamente limitado a S0, S1, S2 e S3;
- IDs introduzidos devem ser novos em relação aos estágios anteriores;
- IDs removidos não podem reaparecer nos estágios posteriores.

Foram acrescentados três testes adversariais: diagramas vazios, estágio extra e ressurreição de identidade removida. O workflow agora inclui os arquivos do livro-caixa também no filtro de `pull_request`, não apenas em `push`.

CI:
- run `50160803112`, execução #19;
- job `unit-tests`, concluído com `success`;
- etapas de regressão, bookkeeping do template e rejeição do template incompleto: todas `success`.

A suíte combinada executa 35 testes: 16 de prontidão/transcrição, 7 de contabilidade de palavras e 12 de linhagem. Isso valida as regras estruturais codificadas, não a reconstrução geométrica da figura nem a isotopia.


## Auditoria da estrutura planar: endurecimento do validador auxiliar de bigon RII

A revisão do scripts/verify_planar_rii_bigon.py encontrou uma lacuna de robustez: as anotações de tipo das dataclasses não impedem, em tempo de execução, que um certificado contenha pares de arestas, rotações ou listas de semiarcos malformados. Algumas entradas poderiam provocar exceções em vez de produzir um diagnóstico de validação.

O verificador agora exige:
- certificado e crossings dos tipos esperados;
- IDs de vértices, arestas e semiarcos como strings não vazias;
- pares de arestas com exatamente dois semiarcos distintos;
- linhas de rotação bem formadas, vértices únicos e cada dart presente exatamente uma vez;
- quatro semiarcos e quatro rótulos de strands válidos por crossing;
- sinal estritamente inteiro +1 ou -1 (booleanos Python não são aceitos como inteiros).

Foi criada scripts/test_planar_rii_bigon.py com testes para a fixture sintética positiva e casos adversariais: objeto não certificado, par de arestas incompleto, dart duplicado ou ausente na rotação, dart não-hashable, sinal booleano e linha de rotação malformada. Workflow dedicado criado em .github/workflows/test-planar-rii-bigon.yml, incluindo push e pull_request.

**Limite epistemológico:** a fixture continua sintética e auxiliar. O endurecimento valida a consistência de um certificado planar fornecido; não extrai semiarcos da figura G2 de Carmi–Cohen e não prova que os movimentos da construção G2 estejam certificados. A CI dedicada ainda não teve resultado conclusivo observado nesta revisão.


## Nova camada: conectividade e orientação do tangle

Foi implementado `scripts/verify_tangle_connectivity.py`, um validador genérico para a transcrição futura de um tangle. Ele exige que cada semiarco incidente a crossing e cada porto da fronteira apareça exatamente uma vez como extremidade de arco; cada arco tem dois extremos, orientação OUT→IN, e a orientação local no porto deve coincidir com a orientação declarada da fronteira. Em cada crossing, quatro darts distintos são particionados em duas strands opostas, uma das quais é identificada como over-strand; o sinal deve ser inteiro +1 ou -1.

A suíte `scripts/test_tangle_connectivity.py` contém 11 testes, incluindo cobertura ausente/duplicada, autoemparelhamento, orientação incompatível, partição incorreta das strands, sinal booleano e entradas aninhadas malformadas. O workflow `.github/workflows/test-tangle-connectivity.yml` executa essa suíte em push e pull_request.

O verificador não recebe dados G2 ainda: o template oficial permanece sem crossings, darts, portos e arcos. A checagem confirma apenas integridade de conectividade e orientação quando uma transcrição for fornecida; não verifica planarity, alternância over/under ao longo das componentes, nem isotopia de Reidemeister. A execução CI deste workflow não apareceu na consulta de runs para os commits desta rodada, portanto o status permanece pendente de observação.


### CI da conectividade/orientação

A suíte dedicada passou: run `50161600452`, job `connectivity-tests`, conclusão `success`. As 11 regressões do verificador de conectividade/orientação foram executadas com sucesso. Isso homologa a suíte de integridade de dados, não a transcrição G2, planarity ou isotopia.


### CI do validador planar auxiliar

A execução dedicada foi localizada e verificada: run `50161242316`, job `planar-certificate-tests`, conclusão `success`. O passo `Run planar RII verifier regression tests` também concluiu com `success`. Isso cobre a fixture sintética e os oito testes adversariais; não transforma a fixture em transcrição da figura G2.


## Auditoria de colisão de identificadores no verificador de conectividade

Foi encontrada uma ambiguidade na chave interna usada para identificar uma extremidade de crossing: concatenar `crossing_id` e `dart_id` com `:` não é injetivo. Por exemplo, `(crossing_id='X', dart_id='a:b')` e `(crossing_id='X:a', dart_id='b')` produzem a mesma string composta. Em certas transcrições malformadas, isso poderia mascarar a ausência de um semiarco.

A implementação foi corrigida para usar tuplas estruturadas de três campos (`kind`, `crossing_id`, `dart_id`), sem serialização ambígua. Foi acrescentado um teste adversarial que constrói precisamente essa colisão e exige a rejeição do semiarco ausente. Commits: `8616f333ad837c9ba21eeb09aaf997d95d7836c0` (correção) e `c9d039848e7ede45f2165471eaec0c5deba9a25b` (regressão).

**Estado:** correção e teste publicados; CI específica para o commit de teste ainda não apareceu na consulta de runs. A alteração aumenta a segurança do bookkeeping de conectividade, mas não fornece qualquer dado geométrico novo para G2.


## Auditoria adicional: IDs de crossing e de porto malformados

Na revisão adversarial seguinte, identifiquei uma exceção não controlada: o validador calculava `set(crossing_ids)` e `set(port_ids)` mesmo depois de detectar identificadores que não eram strings. Um JSON com `id: []` poderia, portanto, provocar `TypeError` em vez de ser rejeitado como entrada inválida.

A correção faz a verificação de unicidade somente depois de confirmar que todos os IDs são strings não vazias. Foram acrescentados dois testes para IDs de crossing e de porto não-hashable. Commits: `5c6003618b85b015efeffe7e83021b73e9b6628f` (correção) e `90d4dcdc05c48dbe1652ac1691ba49faa75062b6` (testes).

A consulta de execuções associadas ao commit de teste ainda não retornou um workflow; por isso, os dois novos casos permanecem sem confirmação de CI. A mudança é uma proteção de robustez do validador e não altera o estado científico da reconstrução G2.


## CI da auditoria de IDs malformados e regressão de conectividade

A suíte do verificador foi executada com sucesso na CI dedicada:
- commit de teste `90d4dcdc05c48dbe1652ac1691ba49faa75062b6`;
- run `50162423711` (#7), job `connectivity-tests`;
- 14 testes executados, incluindo IDs não-hashable de crossing e boundary port; todos passaram.

Após remover uma linha duplicada inofensiva na coleta dos IDs, a execução do commit `151be32d5bd5ccd33028edc46b7a3bca8b95196a` também passou:
- run `50163029596` (#8), job `connectivity-tests`;
- etapa `Run tangle connectivity regression tests`: `success`.

Essa homologação cobre a integridade estrutural dos dados de conectividade e a robustez contra entradas malformadas. Não certifica planarity, rotação cíclica, transcrição da prancha de G2 ou isotopia por movimentos de Reidemeister.


## Auditoria de robustez: identificador de estágio não-hashable

A inspeção do validador de prontidão revelou que a construção do mapa `by_id` usava diretamente o campo `stage.id` como chave antes de validar seu tipo. Um JSON malformado com `id: ["S1"]` poderia causar `TypeError` em vez de uma mensagem de validação.

A validação agora exige que os quatro IDs de estágio sejam strings não vazias antes de verificar unicidade e construir o mapa. Foi acrescentado teste adversarial específico. Commits: `9a9fd95afd31b2d12a6222217c894d0596055eb2` (correção) e `bad89806b1a1a7209f487c62b36cd00c50cc3fd2` (teste).

A consulta de workflows para o commit de teste ainda não retornou execução. Portanto, esta alteração está publicada, mas a CI permanece pendente. O escopo é robustez do validador de prontidão; não altera a transcrição geométrica nem certifica G2.


## Nova auditoria adversarial — crossing ID não-hashable

Após a correção dos IDs de estágio, a inspeção do mesmo validador encontrou uma segunda ocorrência do padrão: a unicidade dos `crossing.id` era calculada com `set(stage_ids)` antes de validar que os identificadores eram strings. Um JSON com `crossing.id` como lista poderia causar `TypeError`.

A verificação agora só calcula unicidade quando todos os IDs presentes são strings não vazias; caso contrário, marca a estrutura de crossings como incompleta. Foi adicionado teste adversarial `test_unhashable_crossing_id_is_rejected_without_crashing`.

Commits: `634c05c6b0f335dd719bcaf55d2b8c67e5ee6ed5` (correção) e `f695ee13a9d8dcce283ee5a6e410f3ec4f9ee1f0` (teste). A CI do novo commit ainda não foi localizada na consulta de workflows. A correção anterior dos IDs de estágio, em contraste, foi aprovada no run `50163671948`, job `unit-tests`, com os passos de regressão, bookkeeping e rejeição do template incompleto todos em sucesso.


**Resultado posterior da CI:** o teste adversarial de crossing ID não-hashable foi aprovado no run `50163918799`, job `unit-tests`. Os passos `Run G2 L3 readiness regression tests`, `Check template bookkeeping` e `Confirm incomplete template is not certified` concluíram com sucesso. A aprovação cobre o validador de prontidão e o bookkeeping; não certifica movimentos geométricos.


## Auditoria do livro-caixa de movimentos — booleanos aceitos como multiplicidade

A comparação direta do livro-caixa com a sequência esperada usava igualdade Python, na qual `True == 1`. Como a multiplicidade de R2 é 1, um certificado malformado poderia fornecer `multiplicity: true` e passar pela comparação de sequência, apesar de o campo não ser um inteiro JSON semanticamente válido para a contagem.

O validador agora exige `type(multiplicity) is int` para cada movimento e exige que `id`, `type`, `from` e `to` sejam strings não vazias. Foram adicionados testes para a multiplicidade booleana e para ID de movimento não-string.

Commits: `86b8b7a27981868eb5a1c1839bcf57819011d0ae` (correção) e `31065df0dfccdced3ed3e26902b9696ae9ca2274` (testes). CI: run `50164223019` estava em execução na última consulta; não registrar como aprovada até confirmação dos steps.

Esta é uma verificação de tipagem e integridade do livro-caixa. Não valida a geometria dos discos de suporte nem a isotopia dos movimentos.


**Resultado da CI:** o run `50164223019` concluiu com sucesso no job `unit-tests`. Os passos de regressão G2, bookkeeping do template e rejeição do template incompleto passaram. A homologação é restrita à validação estrutural do livro-caixa.



## Auditoria adicional — ordem cíclica do cruzamento versus sistema de rotações

Foi identificada uma lacuna no verificador auxiliar de bigon RII: ele comparava o conjunto de quatro semiarcos de `Crossing.cyclic_darts` com os semiarcos incidentes no sistema de rotações, mas não comparava a ordem cíclica. Assim, um certificado poderia declarar uma ordem local incompatível com a rotação planar efetivamente usada no cálculo das faces. Como a identificação dos pares opostos de cada cruzamento depende dessa ordem, a validação anterior não garantia consistência entre os dois campos.

Correção: `cyclic_darts` agora deve coincidir com a linha de rotação do vértice, admitindo apenas deslocamento cíclico (mesma orientação da superfície). Uma permutação que altera a ordem é rejeitada. Foram adicionados dois testes: rejeição de ordem incompatível e aceitação de deslocamento cíclico.

Commits: correção `04a75e5dcdae803a14f1b4f44cc37bf198a9fac0`; testes `2bd52d2336b6b438ad9d4c63a1d95a2fcda7d2ba`. Na consulta após o commit, não havia workflow run associado e o status combinado não apresentava checks; portanto, **CI pendente/não confirmada**. A fixture continua sintética e não representa a figura G2.

O validador agora garante consistência entre ordem local declarada e rotação usada para faces, mas ainda não certifica que o sistema de rotações fornecido corresponda a uma transcrição correta de uma figura publicada.


### Correção do teste de invariância por deslocamento cíclico

A primeira execução da CI do commit `2bd52d2336b6b438ad9d4c63a1d95a2fcda7d2ba` falhou em `test_cyclic_shift_of_rotation_order_is_accepted`. A causa foi o próprio teste: deslocou `cyclic_darts`, mas não deslocou simultaneamente `strand_by_dart`, quebrando a correspondência posicional entre semiarcos e rótulos de strands. O verificador corretamente rejeitou essa fixture inconsistente.

O teste foi corrigido para deslocar as duas tuplas em conjunto, preservando a associação dart→strand. Commit da correção do teste: `c4ab6310266c137fda73335d2d43d45e8db2dcb9`. A CI do commit corretivo ainda não foi localizada/confirmada. Portanto, a mudança de código não deve ser marcada como homologada até uma execução bem-sucedida.


**Homologação corretiva confirmada:** o commit `c4ab6310266c137fda73335d2d43d45e8db2dcb9` passou na CI run `50164882586`, job `planar-certificate-tests`; o step `Run planar RII verifier regression tests` concluiu com sucesso. O teste de deslocamento cíclico agora preserva simultaneamente a associação dart→strand. A suíte homologada cobre a fixture sintética do verificador, não uma transcrição de G2.


**Homologação dos testes adversariais de ordem cíclica:** commit `55dd07c651cc500123231fbc07c883eb9374ea4f`; CI run `50166218124`, job `planar-certificate-tests`, sucesso. Foram executados 12 testes, incluindo aceitação de deslocamento cíclico consistente, rejeição de rótulos de strands desalinhados e rejeição da reversão da ordem cíclica. Escopo: verificador e fixture sintética; não certifica transcrição ou isotopia de G2.


**Endurecimento da prontidão de transcrição:** a auditoria encontrou que `over_strand` e `local_disk` podiam ser valores não-string ou strings contendo apenas espaços e ainda passar pelo teste de presença. O validador agora exige IDs de crossing, rótulos de over-strand e identificadores de disco como strings não vazias após `strip()`. Foram adicionados testes adversariais para whitespace, listas e inteiros nos três campos. CI run `50166597110`, job `unit-tests`, sucesso: 23 testes de prontidão, 7 de contabilidade de palavras e 12 de linhagem, todos aprovados; também passaram a checagem do template e a rejeição do template incompleto em modo `--require-complete`. Isto valida apenas a qualidade estrutural dos dados de entrada, não a geometria de G2.


**CI canônica de Nielsen:** o workflow disparado pelo commit `8b03e47f723778a0ed25f054d172a1de77a98ef9` concluiu com sucesso na run `50166597084`, job `canonical-nielsen-cycles`. Os verificadores AH.7.411, AH.7.413 e AH.7.416 passaram; a suíte pytest de AH.7.411/AH.7.413 registrou 7 testes aprovados em 52,15 s. Esta homologação é independente do certificado geométrico G2.


**Limite adicional do verificador planar auxiliar:** a auditoria do código confirmou que `verify_planar_rii_bigon.py` recebe os sinais dos cruzamentos como dados declarados e verifica apenas que sejam inteiros ±1 e opostos. O certificado não contém orientação de cada dart/aresta; portanto, o verificador não deriva os sinais a partir das orientações das duas strands, nem certifica fluxo orientado ao longo dos lados do bigon. O docstring foi corrigido para não sugerir essa capacidade. Para um certificado de RII orientado completo, ainda será necessário acrescentar dados de orientação de arestas e uma rotina que recalcule os sinais localmente. A fixture sintética atual continua útil apenas para a estrutura planar e o bookkeeping declarado.


**Correção da suíte legada do certificado planar:** uma segunda suíte em `scripts/tests/test_planar_rii_bigon.py` ainda usava uma fixture cujo cruzamento B declarava ordem cíclica diferente da rotação e associação dart→strand incompatível. A execução inicial do workflow `50167686821` falhou em cinco testes porque o validador corretamente interrompia a validação ao detectar essa inconsistência. A fixture foi reconstruída com ordem cíclica e rótulos de strands coerentes; o caso de face de dois lados não relacionada foi ajustado para continuar sendo um teste negativo válido. Commit `5947dcbd7d0055e68e0bae248fc2d0c3c3eabd70`; CI run `50167953386`, job `test`, **9 testes aprovados**. Isso corrige testes sintéticos legados; não acrescenta uma transcrição de G2 nem dados de orientação por aresta.
