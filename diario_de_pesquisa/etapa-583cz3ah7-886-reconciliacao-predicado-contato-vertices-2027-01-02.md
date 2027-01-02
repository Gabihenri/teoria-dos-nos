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
