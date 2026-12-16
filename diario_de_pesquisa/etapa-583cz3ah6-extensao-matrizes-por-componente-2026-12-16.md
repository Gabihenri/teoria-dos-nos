# Extensão experimental AH.6 — matrizes conjuntas por componente

**Estado:** implementação experimental; não homologada e ainda não executada sobre o censo integral.

## Motivação

O artefato global AH.6 originalmente preserva somente a matriz agregada 30×2. Isso permite calcular a informação mútua global entre classe D8 da palavra e classe quadrática da holonomia, mas não permite medir heterogeneidade entre componentes nem executar leave-one-component-out.

## Implementação nesta branch

- Acumula uma matriz 30×2 independente para cada componente durante a mesma enumeração dos joins.
- Normaliza cada célula por quatro apenas se a divisibilidade local for satisfeita; caso contrário, encerra com código 38 e identifica componente/célula.
- Serializa matrizes não vazias em `joint_by_component_cycles`, mantendo `component_root` e matriz densa 30×2.
- O analisador AH.7 já aceita esse campo opcional, exige reconciliação exata com a matriz global e calcula MI por componente e leave-one-component-out.
- Workflow de compilação/testes sintéticos, sem executar a enumeração de seis horas.

## Critérios de validação

1. Compilação C++ aprovada.
2. Testes sintéticos AH.7 aprovados.
3. Na futura execução integral: cada célula por componente divisível por quatro.
4. Soma das matrizes por componente idêntica, célula a célula, à matriz global.
5. Matriz global e marginais idênticas ao baseline AG homologado.
6. Somente após esses critérios, calcular e interpretar heterogeneidade e robustez.

## Limites

Esta branch não altera `main`, não modifica a execução AH.6 já em andamento e não produz resultados empíricos. A divisão por quatro por célula e componente é uma condição a testar, não uma conclusão assumida. A associação permanece descritiva da matriz rotulada e da apresentação adotada.
## Verificação de compilação

Workflow: `49789757328` — compilação C++20 da serialização por componente e testes sintéticos AH.7 concluídos com sucesso. Isso valida compilação e controles sintéticos, mas não executa o censo integral nem verifica ainda a divisibilidade local por quatro ou a reconciliação empírica das matrizes.
## Execução integral experimental iniciada

Workflow `49789936134` iniciou o censo integral component-resolved usando as mesmas entradas canônicas e hashes do baseline AH.6. Na primeira inspeção, a entrada CC foi restaurada e verificada, e a reconstrução da proveniência estava em andamento. O passo de enumeração integral ainda não começou. A execução antiga AH.6 em `main` (`49788331941`) permanecia `in_progress` sem alteração de `updated_at` desde `11:41:50Z` e sem artefato; ela não foi cancelada.

O código foi inspecionado: a matriz `joint_component` é inicializada por componente e recebe as contribuições de cada join real, enquanto `joint_global` mantém o agregado. A checagem por componente exige divisibilidade por quatro em cada uma das 60 células antes de serializar ciclos. Esta inspeção é estrutural; a confirmação empírica depende da execução e das reconciliações finais.
## Reforço de reconciliação interna

Foi acrescentada uma verificação C++ antes da serialização: a soma de cada uma das 60 células sobre todos os componentes com C8 deve coincidir exatamente com a respectiva célula da matriz global normalizada. Divergência encerra com código 39. A mudança está no commit `d89c7ca2ae56358103bca3a963faac9abac6be76`; workflows associados `49790097614` e `49790097564` foram enfileirados para validar a nova revisão. A execução anterior `49789936134` permanece na revisão anterior e não substitui a validação desta checagem adicional.
## Estado atualizado das validações da revisão com reconciliação

Na revisão `d89c7ca2ae56358103bca3a963faac9abac6be76`, o workflow `49790097564` concluiu com sucesso: compilação C++20 do censo global com serialização por componente e controles sintéticos. O workflow integral `49790097614` continua em andamento; na última consulta havia concluído restauração/verificação da entrada CC e estava reconstruindo a proveniência. Portanto, a nova checagem de reconciliação já passou pela compilação, mas ainda não pela execução integral.

O workflow integral anterior `49789936134` também continua em andamento, na etapa de enumeração completa, porém usa revisão anterior sem a reconciliação interna código 39. Nenhum dos dois workflows integrais apresentou artefato na última consulta. A extensão continua experimental e não homologada.
## Endurecimento do pós-processador AH.7

O analisador agora valida também a identidade dos componentes serializados: `component_root` deve ser inteiro, pertencer ao intervalo de IDs dos vértices da matriz (0 a 2.420.831) e ser único no artefato. A validação foi extraída para função testável e recebeu controle sintético de IDs duplicados e fora do intervalo. Commits: `028c17dc1a6e4f9249e83d8be7b473bc9e63a0d6`, `9bed59431ee29bc5d843b457f7e750ac83630dad`, `6eadceeb6f92d7ff62712a9e68c76647912ce2ca`. A CI disparada pelo push ainda precisa ser consultada; isto não substitui a execução do censo integral.
## CI do endurecimento AH.7

Os testes sintéticos da validação de identidade dos componentes passaram nas execuções `49790584317` e `49790598495` (sucesso). Foram testados IDs válidos, duplicados e fora do intervalo. A compilação C++ correspondente está sendo verificada nas execuções `49790584349` e `49790598602`; na última consulta, a primeira já havia concluído compilação e controles sintéticos, restando a finalização do job, e a segunda estava compilando. Isso valida o pós-processador sintético e a revisão de compilação, não o censo integral.

O censo integral com reconciliação (`49790097614`) continua na etapa de enumeração, sem artefato e sem atualização observável do run desde `11:52:01Z`. O run anterior (`49789936134`) também permanece sem conclusão. Não inferir sucesso, falha ou travamento apenas pela ausência de atualização; manter ambas como execuções pendentes até status terminal.

## Auditoria de cobertura dos joins — correção documental no código

Na inspeção integral do laço de enumeração, confirmei que a acumulação AH.6 ocorre em todos os joins reais; não existe limitador de 1.000 joins. O comentário herdado de AH.5 dizia incorretamente “first 1,000 real AG joins”. Corrigi-o para explicitar a cobertura integral no commit `6222c20b2a0c8a7441496b2a92b202a60fbda80e`. Trata-se de correção de comentário, sem alteração da lógica executável. Como o workflow integral é disparado por mudanças nesse fonte, esta revisão pode iniciar nova execução completa; ela não deve ser confundida com os runs anteriores.

## Reconsulta de CI e auditoria estrutural — 16/12/2026

- O workflow de compilação disparado pela correção documental, 49790889677, concluiu com sucesso na revisão 6222c20b2a0c8a7441496b2a92b202a60fbda80e.
- O workflow integral correspondente, 49790889684, continua em andamento; na consulta estava reconstruindo a proveniência. Não há artefato.
- As execuções integrais anteriores 49789936134 e 49790097614 continuam sem estado terminal e sem artefatos; a execução AH.6 agregada em main, 49788331941, também segue sem estado terminal. Os timestamps de atualização permanecem antigos; isso é evidência de ausência de progresso observável, não prova suficiente de travamento ou falha. Os endpoints de logs retornaram 404 BlobNotFound, portanto não foi possível inspecionar progresso interno.
- Reauditei o trecho final do C++: as 60 células globais são verificadas quanto à divisibilidade por quatro; o total bruto precisa ser 629743355272; as marginais D8 e holonomia são reconciliadas com os respectivos totais AG; a soma por componente é comparada célula a célula com a matriz global normalizada (código 39). O JSON preserva matrizes por componente e matriz global em contagens de ciclos.
- A execução AH.6 component-resolved ainda precisa produzir o artefato para que essas verificações internas sejam observadas em execução real e para que o AH.7 calcule MI, entropias e leave-one-component-out. Nenhuma inferência estatística IID é prevista.
- Os testes AH.7 de validação de identidade e a compilação C++ permanecem aprovados (49790598495, 49790584349, 49790598602); a compilação mais recente também passou (49790889677).

**Decisão:** manter a branch experimental isolada. Não promover para main enquanto não houver execução integral concluída, artefato íntegro e reconciliação empírica completa.

## Auditoria de etapas de execução — atualização posterior

A consulta detalhada dos jobs confirmou que as três execuções component-resolved (49789936134, 49790097614 e 49790889684) completaram com sucesso: checkout, setup Python, restauração e SHA-256 do input CC, reconstrução da proveniência, descompressão, download do arquivo canônico de equações, verificação SHA-256, descompressão e compilação C++20. Todas permanecem na etapa 10, execução do censo integral; etapa 11 (upload do artefato) ainda pendente. Nenhum artefato foi publicado.

A execução 49790889677 de compilação está concluída com sucesso. A execução 49788331941 em main também permanece na etapa de enumeração integral, sem artefato. Os estados e timestamps das execuções integrais não avançaram desde os horários registrados pelo GitHub; os logs de job não puderam ser obtidos (404 BlobNotFound). O workflow component-resolved define timeout de 360 minutos. Como a API continua retornando in_progress sem logs ou atualização de etapa, o estado deve ser tratado como anômalo/sem progresso observável, mas não há evidência de resultado ou falha do cálculo. Não foi possível cancelar os jobs pelo conjunto de ações GitHub disponível nesta sessão.

**Ação técnica:** não iniciar mais cópias concorrentes do censo e não alterar parâmetros matemáticos para tentar acelerar sem perfil de desempenho. A próxima decisão operacional deve ser interromper manualmente, pela interface GitHub Actions, as execuções que excederam o timeout e iniciar uma única execução controlada, ou recuperar um artefato se algum job concluir. A homologação continua bloqueada até a saída integral e as reconciliações.
