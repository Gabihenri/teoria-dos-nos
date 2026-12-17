# Diário — módulo de Alexander e independência da superfície

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Decisão metodológica
Em vez de tentar concluir imediatamente a prova geométrica de equivalência-S, foi aberta uma segunda rota: identificar (V-tV^T) como matriz de apresentação do módulo de Alexander (H_1(\widetilde X;\mathbb Z)), em que (widetilde X) é o recobrimento cíclico infinito do exterior do nó.

## Ideia central
O módulo é intrínseco ao complemento. Cortar o exterior ao longo de uma superfície de Seifert e colar cópias bi-infinitas conduz, via Mayer–Vietoris, a mapas de inclusão cujas matrizes são dadas pelos enlaces positivos/negativos dos ciclos. A diferença ponderada pela transformação de deck resulta em (V-tV^T), conforme a convenção adotada.

Uma vez provada essa apresentação, a ordem do módulo (ideal de Fitting no caso adequado) independe da apresentação e fornece o determinante a menos de unidade (pm t^n).

## Limite desta etapa
A sequência de Mayer–Vietoris não foi ainda escrita integralmente; tampouco foram fixadas todas as convenções de sinal e o termo de (H_0). Portanto, o argumento foi registrado como roteiro, não como prova fechada.

## Arquivo
- `fundamentals/alexander-module-presentation-invariance.md`

## Próxima etapa
Desenvolver a sequência exata da decomposição do recobrimento, calcular os mapas em homologia e conferir a apresentação matricial em uma convenção explícita. Em paralelo, manter a equivalência-S como rota geométrica clássica.
