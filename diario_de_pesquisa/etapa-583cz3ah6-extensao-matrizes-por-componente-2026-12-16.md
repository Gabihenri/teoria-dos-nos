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
