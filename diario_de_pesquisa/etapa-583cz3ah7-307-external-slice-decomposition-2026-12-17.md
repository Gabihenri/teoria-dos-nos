# Etapa 583-CZ.3-AH.7.307 — decomposição da multiplicidade por fatias externas

**Data:** 17/12/2026  
**Branch:** main

## 1. Definições

Considere uma fibra dupla:
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}.
\]
Escreva \(I=S\cup\{i\}\) e \(R=[m]\setminus I\). Para uma união \(Z\supseteq Y\), uma fatia externa é um subconjunto \(J\subseteq R\) tal que
\[
\bigcup_{j\in J}(B_j\setminus Y)=Z\setminus Y.
\]
Denote por \(\mathcal C_Y(Z)\) a família de todas essas coberturas externas e \(c_Y(Z)=|\mathcal C_Y(Z)|\).

Para cada \(J\in\mathcal C_Y(Z)\), defina:
\[
q_Y(Z;J)=
\#\left\{K\subseteq I:
\bigcup_{k\in K\cup J}B_k=Z\right\}.
\]

## 2. Lema provado: decomposição exata

Toda representação \(T\subseteq[m]\) de Z determina unicamente:
\[
J=T\cap R,\qquad K=T\cap I.
\]
Como a parte externa precisa cobrir \(Z\setminus Y\), J pertence a \(\mathcal C_Y(Z)\); e K é uma das coberturas internas contadas por q. Reciprocamente, cada par (J,K) contado por q fornece uma representação de Z. Como a partição dos índices em I e R é disjunta, a correspondência é bijetiva.

Logo:
\[
\boxed{
n_Z=\sum_{J\in\mathcal C_Y(Z)}q_Y(Z;J).
}
\]

Além disso, para cada J contado, \(K=S\) e \(K=S\cup\{i\}\) são duas coberturas internas distintas, pois S cobre Y e \(B_i\subseteq Y\). Portanto:
\[
\boxed{q_Y(Z;J)\geq2.}
\]

A desigualdade AH.7.306 segue imediatamente:
\[
n_Z\geq2c_Y(Z).
\]

### Caso de cobertura externa única

Se \(c_Y(Z)=1\), existe um único J e a identidade se reduz a:
\[
\boxed{n_Z=q_Y(Z;J).}
\]
Assim, as representações adicionais são coberturas internas alternativas de Y, depois de descontada a contribuição de J.

Em particular:
- \(n_Z=2\): exatamente as duas coberturas internas S e S∪{i};
- \(n_Z=3\): uma cobertura interna adicional;
- \(n_Z\geq4\): pelo menos duas coberturas internas adicionais.

O lema e a decomposição são gerais, sem hipótese de conectividade, cobertura ou C4 além da existência da fibra dupla.

## 3. Censo exato 5×5

O verificador enumerou todos os 324.632 multiconjuntos de cinco geradores não vazios sobre universo de cinco elementos.

| Quantidade | Resultado |
|---|---:|
| Famílias conectadas, cobridoras e com C4 | 246.239 |
| Famílias com fibras duplas | 167.065 |
| Incidências de cone superior Y⊆Z | 951.920 |
| Falhas da identidade \(n_Z=\sum_Jq_Y(Z;J)\) | **0** |
| Maior multiplicidade interna q observada | 16 |

Distribuição de q por incidência de cobertura externa (cada J conta uma vez):

| q | Incidências |
|---:|---:|
| 2 | 1.072.850 |
| 3 | 397.060 |
| 4 | 682.260 |
| 5 | 3.060 |
| 6 | 31.920 |
| 7 | 11.550 |
| 8 | 48.720 |
| 16 | 140 |

A distribuição das incidências com cobertura externa única (c=1) foi:

| q = n_Z | Incidências |
|---:|---:|
| 2 | 428.050 |
| 3 | 50.460 |
| 4 | 49.280 |
| 6 | 1.140 |
| 7 | 630 |
| 8 | 4.590 |
| 16 | 140 |

Portanto, entre as 534.290 incidências com c=1, 55.780 já têm n_Z≥4 e, consequentemente, capacidade positiva em P. As outras 478.510 têm n_Z=2 ou 3. Não foi observado q=5, 9–15 neste censo.

Para c≥2, cada fatia ainda tem q≥2; a multiplicidade total é a soma dessas contribuições. Não se deve somar capacidades por incidência (Y,Z): a mesma fibra Z pode estar acima de várias fibras duplas, e a sua capacidade só pode ser alocada uma vez.

## 4. Consequência conceitual

A decomposição distingue precisamente duas fontes de multiplicidade:
1. **Escolha externa J:** diferentes coberturas de \(Z\setminus Y\);
2. **Escolha interna K:** diferentes coberturas do restante de Y, uma vez fixado J.

O caso c=1,n_Z≥4, foco desta etapa, equivale a uma única escolha externa com pelo menos quatro coberturas internas. É uma descrição exata das representações extras, não ainda um mecanismo de alocação global.

Uma possível rota para Hall é estudar o sistema de coberturas internas \(K\subseteq S\cup\{i\}\), associando suas alternativas às fibras duplas que aparecem em subuniões de Y. Ainda não foi provado que essas alternativas geram fibras duplas distintas nem que fornecem capacidade suficiente para todas as fibras duplas.

## 5. Artefatos e validação

- scripts/verify_stage583cz3ah7_307_external_slice_decomposition.py
- scripts/tests/test_stage583cz3ah7_307_external_slice_decomposition.py
- .github/workflows/verify-stage583cz3ah7-307.yml

O verificador foi otimizado para enumerar as fatias externas e internas diretamente, evitando uma varredura redundante de todos os pares de subconjuntos. Censo exato concluído; três testes unitários passaram.

CI aprovada: [50023039161](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50023039161).

## 6. Próxima etapa AH.7.308

Estudar as coberturas internas alternativas:
1. para cada fatia externa J, definir a família de coberturas internas K⊆S∪{i};
2. analisar se duas coberturas internas distintas geram uma subunião comum com fibra dupla;
3. construir um grafo de trocas entre coberturas internas (remoção/adição de índices) e caracterizar suas componentes;
4. procurar uma injeção das fibras duplas em fibras grandes usando essas componentes, com capacidade contada uma única vez por união Z.

A conjectura P≥D, a condição de Hall em dimensão arbitrária e a conjectura principal permanecem abertas.
