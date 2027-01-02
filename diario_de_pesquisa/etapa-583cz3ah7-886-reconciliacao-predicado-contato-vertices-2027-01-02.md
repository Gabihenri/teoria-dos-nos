# AH.7.886 — reconciliação do predicado de contato em vértices (02/01/2027)

## Problema observado

A execução `53243261327` falhou porque o censo exato encontrou quatro classes geométricas de contato em vértices, enquanto a asserção ainda exigia cinco e distribuía os contatos como AC=3, BC=2. A instrumentação comparativa mostrou candidatos em que o predicado legado baseado no produto escalar retornava verdadeiro apesar de os sinais dos produtos coordenados serem (1,-1), isto é, fora do segmento finito.

## Critério geométrico adotado

Para um ponto P e o segmento UV, a condição fechada coordenada é, em cada coordenada k,
`(P_k-U_k)(P_k-V_k) <= 0`.
Em dimensão 2, a conjunção das duas condições caracteriza precisamente o retângulo coordenado limitado por U e V; combinada com a colinearidade já estabelecida pelo polinômio de orientação, caracteriza a pertença ao segmento fechado. O predicado legado de produto escalar não é suficiente para esse fim.

## Correção do censo

A implementação já utiliza o predicado coordenado exato e agrupa incidências adjacentes que representam o mesmo ponto geométrico. Foram atualizadas apenas as asserções de referência do censo:
- total de classes de contato: 4;
- AB=0, AC=2, BC=2.

A alteração não removeu candidatos nem relaxou condições de aprovação. Ela substitui uma contagem esperada incompatível com o predicado geométrico exato pela contagem deduplicada efetivamente calculada. O verificador continua exigindo que cada evento preserve um cruzamento geométrico nos dois intervalos abertos adjacentes e que cada célula aberta tenha AB=AC=BC=1.

## Limites e estado

Esta é uma correção de referência do censo AH.886, não uma homologação automática. A CI nova deve passar e o log completo deve ser auditado antes de homologar. A AH.854 permanece independente e não homologada: os 12 contatos de extremidade e 16 mudanças de estado ainda exigem explicação geométrica e topológica. A correção do censo não resolve a ordem over/under nos instantes de evento, nem prova isotopia ambiente por si só.

## Próxima verificação

Executar a CI do verificador AH.886, conferir as saídas por par e por evento e manter a ressalva até confirmação independente. Não alterar a AH.854 para forçar compatibilidade com o censo.


## Resultado da CI e correção de saída (02/01/2027)

A CI `53243685938` executou o verificador no commit `5d69fd2d28f2b49561a1476825e2b5004d46ea24` e terminou **success**. O log confirmou: 108 tempos algébricos globais distintos; 217 células abertas verificadas; contagem constante AB=AC=BC=1; quatro pontos de evento deduplicados, distribuídos AB=0, AC=2, BC=2; e preservação de um cruzamento em cada par afetado nas células abertas adjacentes. O próprio log delimita que isto certifica a preservação da contagem de cruzamentos projetados para este PL movie, mas não certifica ordem over/under nem isotopia ambiente.

A auditoria do log detectou ainda uma frase de saída obsoleta que dizia “five” apesar de o total calculado ser quatro. Corrigida no commit `b4dcc5320cdfaa7f632885fa4d4902b77f1c8f62` para imprimir o valor efetivamente calculado. A CI desse último commit deve passar antes de fechar a homologação do censo. Portanto, **AH.886: verificação matemática principal aprovada na CI anterior; homologação final aguardando a CI de consistência da saída**. Não ampliar o resultado para isotopia ambiente.


## Fechamento da CI corrigida — 02/01/2027

A execução `53243850860` terminou **success** no verificador atualizado, incluindo a saída dinâmica corrigida. O log final confirma 108 tempos algébricos globais, 217 células abertas, AB=AC=BC=1 em todas as células, quatro pontos de evento deduplicados (AB=0, AC=2, BC=2) e preservação de um cruzamento nos dois intervalos adjacentes de cada evento. A linha final informa corretamente “Each of the 4 distinct vertex-mediated event points”.

**AH.886 homologada no escopo estrito do censo de cruzamentos projetados deste movimento PL.** Permanecem explicitamente fora da conclusão a ordem over/under nos instantes de evento e a prova de isotopia ambiente. Esta homologação não resolve AH.854.

## Revalidação com a fórmula de orientação corrigida — 02/01/2027

A correção da função `polynomial_orientation` altera a partição algébrica; por isso, os valores anteriores 108/217/4 não são a referência atual. A nova CI AH.886 run 15 (`53268918706`) passou com 221 instantes globais, 443 células abertas, um cruzamento geométrico AB=AC=BC=1 em todas as células, e 11 pontos de evento deduplicados (AC=5, BC=6). Todos os 11 preservam um cruzamento do par correspondente nas células adjacentes.

O verificador mantém as condições de censo em células abertas e de preservação adjacente; somente a expectativa de referência 4 foi corrigida para 11 (AC=5, BC=6), após o registro formal de correção. **AH.886 revalidada no escopo de cruzamentos projetados.** AH.854 continua sem homologação, pois o seu critério original de zero contatos e zero transições não é satisfeito pelo filme corrigido.

## Auditoria da construção de células — pendente de nova homologação AH.886

Uma revisão posterior identificou que a implementação anterior de AH.886 construía a lista de amostras acrescentando os extremos inferior e superior de cada isolador de raiz e tomando o ponto médio de **todos** os subintervalos. Isso inclui pontos médios dentro dos isoladores, que não são células livres de eventos. Além disso, o mapeamento dos índices usados para escolher as células adjacentes a cada raiz não correspondia à sequência real de amostras. Portanto, a CI AH.886 run 15 (`53268918706`) não basta para certificar a preservação nas células adjacentes, apesar de ter passado as asserções então implementadas.

Correção no commit `890f04cb`: AH.886 agora usa `base.event_cells(roots)`, que exclui integralmente os intervalos isoladores, e amostra somente os intervalos abertos entre eles. Com 221 raízes globais, são 222 células abertas certificadas. A indexação de células adjacentes a cada raiz passa a ser consistente com essa lista. A nova CI AH.886 run 16 (`53269530183`) está pendente; até sua conclusão, a certificação anterior de preservação adjacente fica **sob revisão**.

A AH.888 run 4 (`53269302894`) também usa `event_cells` e passou em 222 células, 666 observações e ordem A>B>C. Esse resultado é independente da construção defeituosa de AH.886, mas a verificação final de AH.886 ainda precisa passar para confirmar a preservação do cruzamento nas duas células adjacentes a cada um dos 11 pontos.

A identidade algébrica dos 11 pontos e as 22 transições do ledger global permanecem resultados do ledger corrigido (run 13), mas a afirmação de preservação do cruzamento em células adjacentes aguarda AH.886 run 16. AH.854 continua NÃO HOMOLOGADA.

### CI AH.886 run 16 e correção de execução

O run 16 (`53269530183`) falhou por erro de implementação no próprio patch de auditoria: foi chamada a função `base.event_cells`, mas o módulo AH.886 não define o alias `base`. A fórmula matemática e as asserções não foram executadas até o fim. O erro foi corrigido no commit `0f021595` implementando localmente a construção dos intervalos entre isoladores, com exclusão completa de cada isolador. O run 17 (`53269676555`) está em execução. Até o resultado do run 17, AH.886 permanece sem revalidação final após a correção de amostragem.

## Resultado final da reauditoria AH.886 — run 17 (02/01/2027)

CI AH.886 run 17 (`53269676555`), commit `0f021595091e337b064faac81813e7890fcd0575`: **success**. Com a construção corrigida que exclui integralmente os intervalos isoladores, foram verificados:
- 221 instantes algébricos globais distintos;
- 222 células abertas livres de eventos, amostradas exatamente;
- contagem de cruzamentos constante em todas as células: AB=1, AC=1, BC=1;
- 11 pontos de evento mediados por vértices;
- distribuição dos pontos: AB=0, AC=5, BC=6;
- asserções de preservação do cruzamento nas células adjacentes aos eventos passaram.

A auditoria AH.886 está, portanto, revalidada para o filme PL corrigido e para o predicado de cruzamento geométrico próprio usado pelo verificador. O resultado não elimina os 24 contatos extremo-segmento nem as 22 mudanças de estado de pares de segmentos no ledger global. A CI AH.854 run 10 (`53269676577`) voltou a falhar na condição original de aceitação, com esses mesmos valores. **AH.854 continua NÃO HOMOLOGADA**; AH.886 é homologada apenas no escopo de preservação da contagem de cruzamentos nas células abertas e adjacentes.
