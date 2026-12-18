# AH.7.629 — especificação canônica do Reidemeister III orientado

**Data:** 17/12/2026  
**Base geométrica:** família analítica de AH.7.603.  
**Objetivo:** fixar um contrato matemático independente de implementação para reconhecer um R3 orientado com três strands, seis portos e dados de cruzamento.

## 1. Convenções

Trabalhamos em um disco orientado (D\subset\mathbb R^2), com orientação positiva (dx\wedge dy), e em três arcos simples orientados (A,B,C). Cada arco entra por um porto e sai por outro. Denotamos os portos por
\[
A_-,A_+;\quad B_-,B_+;\quad C_-,C_+,
\]
onde o sinal indica, respectivamente, entrada e saída segundo a orientação escolhida para a strand.

Um crossing é transversal e envolve exatamente duas strands distintas. Seu identificador é o par não ordenado: (AB), (AC) ou (BC). Não se renomeiam crossings entre os estados antes/depois.

Fixamos uma ordem de altura
\[
A>B>C,
\]
interpretada como A sobre B, A sobre C e B sobre C. Essa ordem é um dado de realização tridimensional; não pode ser deduzida apenas da sombra plana.

Para tornar o sinal inequívoco, adotamos neste documento a convenção
\[
\operatorname{sgn}(X,Y)
=\operatorname{sign}\det(t_{\rm over},t_{\rm under}),
\]
onde os vetores tangentes são tomados segundo as orientações das strands e a base do plano é a orientação positiva escolhida. Outra convenção editorial pode inverter simultaneamente todos os sinais.

## 2. Dados combinatórios de um estado

Um estado local deve conter, no mínimo:

1. os seis portos identificados e sua ordem cíclica na fronteira;
2. a atribuição de cada porto à strand (A,B,C);
3. a orientação de cada strand, do porto (-) ao porto (+);
4. os três crossings (AB,AC,BC), cada qual transversal;
5. a ordem dos dois crossings incidentes ao longo de cada strand;
6. a rotação cíclica dos quatro darts em cada crossing;
7. a informação over/under em cada crossing;
8. o sinal orientado de cada crossing, calculado pela convenção acima;
9. a afirmação verificável de que não há outros crossings nem componentes dentro do disco.

A lista de portos e a ordem de cruzamentos não substituem o sistema de rotação: ambos devem ser compatíveis com uma única imersão planar marcada.

## 3. Modelo canônico antes/depois

A família de AH.7.603 fornece um representante explícito. Para as três strands orientadas da esquerda para a direita, a ordem dos crossings ao longo de cada strand é:

| Strand | Estado antes (λ>0) | Estado depois (λ<0) |
|---|---|---|
| A | AB, AC | AC, AB |
| B | AB, BC | BC, AB |
| C | AC, BC | BC, AC |

Assim, a transição canônica inverte a ordem dos dois crossings em cada uma das três strands, mantendo a identidade de cada crossing e os seis portos.

A ordem cíclica de fronteira do representante retangular de AH.7.603, percorrendo a borda no sentido anti-horário e iniciando em (A_-), é
\[
(A_-,B_-,C_-,C_+,B_+,A_+).
\]
A mesma ordem cíclica, até rotação do ponto inicial, deve ocorrer nos dois estados. A ordem pode ser invertida se a orientação de percurso da fronteira for invertida, mas não pode mudar entre antes/depois.

**Importante:** a tabela de ordens é uma condição necessária do modelo canônico, não um substituto universal para a rotação planar. O certificado completo deve também demonstrar que os dois sistemas de rotação e os emparelhamentos de arestas são os dois lados do mesmo movimento local, com o exterior do disco fixo.

## 4. Over/under e sinais

Com (A>B>C), os dados over/under são:
- (AB): A sobre B;
- (AC): A sobre C;
- (BC): B sobre C.

Na família de AH.7.603, as três tangentes são orientadas no sentido crescente de (x), com inclinações (0), (1) e (2+2\lambda x). Portanto,
\[
\det(t_A,t_B)>0,\quad
\det(t_A,t_C)>0,\quad
\det(t_B,t_C)>0,
\]
e os três sinais são (+1) sob a convenção adotada. Durante o R3, nenhum crossing desaparece ou se torna tangencial; cada crossing mantém o mesmo par de strands, a mesma relação over/under e o mesmo sinal.

Para um R3 orientado geral, os sinais não devem ser fixados todos como positivos. Eles são calculados individualmente a partir das orientações locais, da orientação do plano e do over/under. A condição de conservação é:
\[
\operatorname{sgn}_{\rm antes}(XY)
=
\operatorname{sgn}_{\rm depois}(XY),
\qquad XY\in\{AB,AC,BC\},
\]
quando as identidades das strands, a orientação do plano e a convenção de sinal são preservadas.

## 5. Transformações de controle para testes

Sob a convenção determinantal:

- **Inverter a orientação de uma strand:** inverte o sinal nos dois crossings incidentes a ela; o terceiro sinal permanece.
- **Inverter as orientações de duas strands:** o crossing entre essas duas permanece com o mesmo sinal; os crossings de cada uma com a terceira strand invertem.
- **Inverter as três orientações:** cada crossing tem ambos os vetores tangentes invertidos; os três sinais permanecem.
- **Espelhar o plano** (inverter a orientação do plano): todos os três sinais invertem, mantendo-se as identidades das strands e a relação física over/under se a reflexão for apenas planar.
- **Trocar over/under em um crossing:** o sinal desse crossing inverte pela troca da ordem dos vetores na convenção; isso não é permitido como parte do R3.
- **Trocar a ordem de altura global:** não é uma transformação inocente; pode mudar quais strands passam por cima. A nova ordem precisa ser especificada e aplicada coerentemente aos três crossings.

Essas regras são invariantes de controle para testes adversariais, não evidência sobre a figura G2.

## 6. Condições de aceitação de um certificado R3

Um certificado só pode ser classificado como **R3 combinatoriamente certificado** se todas as condições abaixo forem satisfeitas:

1. Cada estado tem exatamente três strands simples, cada uma conectando seu par de portos, e exatamente três crossings transversais, um por par (AB,AC,BC).
2. Cada strand contém exatamente os dois crossings que lhe correspondem, em ordem explicitamente registrada.
3. As ordens antes/depois são relacionadas pela transformação R3 canônica apropriada; para o representante AH.7.603, são as seis palavras da tabela da Seção 3.
4. Os seis portos são preservados individualmente e sua ordem cíclica de fronteira é a mesma.
5. As rotações locais e os emparelhamentos de arestas definem embeddings planares marcadas compatíveis com os caminhos orientados.
6. A informação over/under é consistente com a realização tridimensional declarada e é preservada crossing a crossing.
7. Os sinais são recalculados, não apenas declarados, e coincidem antes/depois para cada crossing identificado.
8. Não existem crossings, arcos ou componentes adicionais no disco.
9. O exterior do disco é idêntico nos dois estados; a isotopia é relativa à fronteira conforme a definição formal adotada.

Mesmo a aprovação desses itens certifica a transcrição fornecida. A correspondência entre transcrição e pixels/figura da fonte é uma camada de evidência separada e deve ser auditada independentemente.

## 7. Separação dos níveis de conclusão

| Nível | O que pode ser afirmado |
|---|---|
| Estrutural | Os dados formam embeddings planares com portos e strands consistentes. |
| R3 combinatório | A transição é exatamente o movimento R3 marcado, com ordens, rotações e portos preservados. |
| R3 orientado | Over/under e sinais são coerentes e conservados segundo a convenção declarada. |
| Geométrico relativo à fronteira | Existe isotopia no disco, fixa na fronteira, que realiza a transição. |
| Correspondência com a fonte | A transcrição foi ligada de modo auditável ao desenho ou aos dados originais dos autores. |

Nenhum nível implica automaticamente o seguinte sem as hipóteses correspondentes.

## 8. Relação com AH.7.601–603 e implementação futura

- AH.7.601 fornece um verificador de sistema de rotação e conectividade para uma fixture sintética.
- AH.7.602 reforça a condição de que cada strand seja um caminho conectado único.
- AH.7.603 fornece uma realização geométrica explícita que atravessa um evento triplo projetado, com seis extremos fixos e sinais constantes.
- AH.7.628 identificou que o verificador atual ainda não compara a ordem de crossings ao longo de cada strand com o padrão canônico e não recalcula os sinais.

A próxima alteração de código deve acrescentar campos explícitos de sequência de crossings por strand e orientação local suficiente para recalcular os sinais. Deve também incluir testes negativos que preservem planaridade e conectividade, mas violem a ordem canônica, e testes de transformação de sinais da Seção 5. A implementação deve ser feita somente após revisar se a codificação dos darts permite recuperar, sem ambiguidade, a direção tangente local.

## 9. Limites em relação a G2

Esta especificação é um contrato para a auditoria futura; não é uma transcrição dos painéis de Carmi–Cohen. A família AH.7.603 demonstra que um R3 orientado pode ser realizado com os dados acima, mas não prova que o primeiro R3 de G2 use essa realização ou que seus portos, incidências, alturas e sinais coincidam com ela.

Os dados não observáveis nos painéis G2 continuam desconhecidos. Não preencher o template G2 com os valores desta fixture sintética.

**Veredito:** modelo canônico orientado especificado para a família representativa de R3 e suas transformações de controle. A generalização para todas as orientações e rotações de R3 ainda requer parametrização formal das variantes; a implementação no verificador fica para a etapa seguinte. G2 permanece não homologada e não refutada.
