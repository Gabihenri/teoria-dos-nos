# Diário — sequência de Mayer–Vietoris do módulo de Alexander

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Avanço
Foi explicitado o trecho relevante da sequência de Mayer–Vietoris para o recobrimento cíclico infinito construído por cópias do espaço obtido ao cortar o exterior do nó ao longo de uma superfície de Seifert:
[
H_1(F)\otimes\Lambda\xrightarrow{i_+-ti_-}H_1(Y)\otimes\Lambda
\to H_1(\widetilde X)\to H_0(F)\otimes\Lambda
\xrightarrow{i_+-ti_-}H_0(Y)\otimes\Lambda.
]

Como (F,Y) são conexos, a última aplicação é multiplicação por (1-t), injetiva em (Lambda=\mathbb Z[t,t^{-1}]). Portanto,
[
H_1(\widetilde X)\cong\operatorname{coker}(i_+-ti_-).
]

Foram indicados os postos (2g) dos grupos de primeira homologia e fixada uma convenção de matriz de Seifert que identifica a matriz da aplicação com (V-tV^T). A convenção alternativa pode produzir transposta ou (t^{-1}).

## Consequência
A apresentação quadrada fornece
[
\operatorname{Fitt}_0(A_K)=(\det(V-tV^T)).
]
A invariância do ideal de Fitting dá a independência da apresentação, portanto do determinante a menos de unidade (\pm t^n).

## Limites e auditoria pendente
A sequência e a conclusão algébrica foram organizadas explicitamente. Permanecem como dependências topológicas a construção precisa do recobrimento, a dualidade que dá (H_1(Y)\cong\mathbb Z^{2g}) e a identificação dos mapas de inclusão com os enlaces. A convenção de índices precisa ser conferida contra referência padrão antes de declarar a prova inteiramente fechada.

## Arquivos
- `fundamentals/alexander-module-mayer-vietoris.md`
- `diario_de_pesquisa/estudo-mayer-vietoris-modulo-alexander-2026-12-17.md`
