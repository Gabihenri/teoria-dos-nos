# Etapa 480 — vizinhança de reescritas locais de tranças — 15/12/2026

## Pergunta

A ausência de melhorias por grafias alternativas na bola de comprimento quatro (Etapa 479) persiste quando ampliamos a busca por reescritas locais equivalentes aplicadas uma vez às representantes shortlex?

## Método

Para cada representante shortlex de cada elemento distinto da bola de palavras de Artin de comprimento até quatro, gerar:
1. comutações distantes adjacentes, com sinais arbitrários;
2. relações de Yang–Baxter positivas e suas inversas negativas;
3. inserção de um par adjacente inverso em qualquer posição.

Cada candidata é mantida apenas se sua ação de Artin em (F_n) coincide exatamente com a da palavra original. Para cada conjugador alternativo, formar (x\beta x^{-1}), verificar a igualdade exata do colchete do fecho e avaliar todos os cortes cíclicos com a mesma função objetivo das etapas anteriores.

## Critério de sucesso

A CI deve contabilizar as reescritas e cortes, verificar a igualdade de elemento pela ação fiel de Artin, confirmar a preservação exata do colchete e comparar o melhor perfil de cada elemento com sua representante shortlex.

## Limitações

A vizinhança contém apenas uma aplicação de cada família local especificada. Não é o fecho transitivo das relações, não enumera todas as palavras equivalentes, não resolve conjugação e não inclui movimentos de Markov. Ausência de melhoria nesta vizinhança não prova otimalidade global.


## Auditoria computacional e execução por largura

A otimização do cache cíclico foi testada antes da busca. Os quatro testes unitários passaram em CI: palavras periódicas são avaliadas apenas nas rotações distintas; palavras aperiódicas mantêm todas as rotações distintas; os perfis armazenados coincidem com avaliações independentes do DP; e uma segunda consulta à mesma classe cíclica não executa DP adicional.

A execução monolítica inicial não produziu certificado observável e foi substituída por três trabalhos independentes (2, 3 e 4 fios), com progresso nos logs e um artefato por largura. Essa separação preserva a mesma vizinhança matemática e permite isolar o custo de cada caso.

### Resultado parcial — 2 fios

A CI do caso de 2 fios concluiu com sucesso. Certificado: `borromean_stage480_one_step_braid_rewrites_n2.json`.

| Medida | Valor |
|---|---:|
| Palavras brutas na bola de comprimento 4 | 31 |
| Elementos distintos | 9 |
| Reescritas equivalentes verificadas | 38 |
| Cortes de reescritas avaliados | 1.568 |
| Avaliações do perfil DP, incluindo a base compartilhada | 1.897 |
| Entradas do cache cíclico | 47 |
| Elementos com melhoria | 0 |

As verificações do certificado registram igualdade exata pela ação de Artin, preservação exata do colchete do fecho e contabilização das palavras. O melhor perfil permaneceu `(11, 10, 1, 2)`, tanto antes quanto depois das reescritas locais.

### Execução pendente

Os trabalhos de 3 e 4 fios continuam sem conclusão observável no momento deste registro. Os logs desses trabalhos ainda não estão acessíveis pelo endpoint de logs consultado; não inferir progresso interno nem resultado a partir disso. A etapa permanece **parcial e não homologada** até os dois certificados restantes serem produzidos e auditados.

A branch experimental contém a instrumentação, o workflow em matriz e este registro parcial. A `main` não foi alterada. Nenhuma conclusão de otimalidade global é autorizada por este experimento finito.

**Status:** parcial — caso de 2 fios aprovado; casos de 3 e 4 fios aguardando CI; não homologada.
