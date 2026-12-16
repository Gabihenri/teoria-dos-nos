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
