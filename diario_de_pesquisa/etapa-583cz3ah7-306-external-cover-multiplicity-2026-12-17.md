# Etapa 583-CZ.3-AH.7.306 — multiplicidade induzida por coberturas externas

**Data:** 17/12/2026  
**Branch:** main

## 1. Ponto de partida

Seja uma fibra dupla:
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}.
\]
Então \(B_i\subseteq Y=\bigcup_{j\in S}B_j\). Defina:
\[
R=[m]\setminus(S\cup\{i\}),\qquad X=Z\setminus Y,
\qquad C_j=B_j\setminus Y\quad(j\in R),
\]
para uma união representada \(Z\supseteq Y\).

Definimos o número de coberturas externas:
\[
c_Y(Z)=\#\left\{J\subseteq R:
\bigcup_{j\in J}C_j=X\right\}.
\]

## 2. Lema provado: multiplicidade pelo menos duas vezes o número de coberturas externas

Para cada J contado por \(c_Y(Z)\), os dois subconjuntos de índices
\[
S\cup J,\qquad S\cup J\cup\{i\}
\]
representam Z. De fato, S cobre Y, J cobre \(Z\setminus Y\), e \(B_i\subseteq Y\).

Se J e J' são distintos, os pares de representações também são disjuntos, pois suas interseções com R são diferentes. Consequentemente:
\[
\boxed{n_Z=|\Phi^{-1}(Z)|\geq2c_Y(Z).}
\]

Corolários:
\[
c_Y(Z)\geq2\Longrightarrow n_Z\geq4,
\]
e, nesse caso, Z contribui positivamente para P:
\[
(n_Z-1)(n_Z-3)\geq3.
\]

Mais geralmente:
\[
(n_Z-1)(n_Z-3)\geq(2c_Y(Z)-1)(2c_Y(Z)-3)
\]
quando \(c_Y(Z)\geq2\).

O lema é válido em qualquer dimensão e não depende de conectividade ou de C4; depende apenas da existência da fibra dupla e da inclusão Y⊆Z.

**Cuidado de contagem:** a capacidade de uma fibra superior Z é compartilhada por todas as fibras duplas Y⊆Z. Não se pode somar a contribuição acima uma vez para cada incidência (Y,Z), pois isso contaria a mesma capacidade repetidamente.

## 3. Censo exato 5×5

Foram examinados todos os 324.632 multiconjuntos de cinco geradores não vazios sobre universo de cinco elementos.

| Quantidade | Resultado |
|---|---:|
| Famílias conectadas, cobridoras e com C4 | 246.239 |
| Famílias com pelo menos uma fibra dupla | 167.065 |
| Incidências Y⊆Z verificadas | 951.920 |
| Violações de \(n_Z\geq2c_Y(Z)\) | **0** |
| Máximo observado de \(c_Y(Z)\) | 7 |
| Incidências com \(c_Y(Z)\geq2\) | 417.630 |

Distribuição das incidências pelo número de coberturas externas:

| c | Incidências |
|---:|---:|
| 1 | 534.290 |
| 2 | 37.080 |
| 3 | 191.160 |
| 4 | 49.020 |
| 5 | 36.960 |
| 6 | 39.120 |
| 7 | 64.290 |

A menor multiplicidade observada para cada c foi exatamente 2c:

| c | Menor n_Z |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |
| 4 | 8 |
| 5 | 10 |
| 6 | 12 |
| 7 | 14 |

A igualdade \(n_Z=2c_Y(Z)\) foi encontrada no censo para todos os valores c=1,…,7. Portanto, o limite do lema é afiado em cada nível observado.

Entre as incidências com c=1, 478.510 tinham multiplicidade superior n_Z igual a 2 ou 3. São precisamente casos em que a contagem externa, por si só, não força uma fibra com capacidade positiva. Outras 55.780 incidências com c=1 tinham n_Z≥4, devido a representações adicionais que não são contabilizadas pelos pares construídos a partir das coberturas externas.

## 4. Interpretação para a conjectura P≥D

A etapa separa duas situações:

1. **Ramificação externa:** c≥2. A fibra superior tem multiplicidade pelo menos quatro e capacidade positiva garantida.
2. **Cobertura externa única:** c=1. A construção garante somente um par; a multiplicidade pode ser 2 ou 3, sem contribuição para P.

Assim, uma rota possível para Hall é estudar as fibras duplas cujas incidências superiores têm c=1 e provar que elas ou se conectam a outras fibras grandes por representações adicionais, ou são poucas o suficiente para serem absorvidas pela capacidade compartilhada.

Não foi provado que a soma das capacidades das fibras grandes cobre todas as fibras duplas. O lema \(n_Z\geq2c_Y(Z)\) é estrutural, mas a condição de Hall e a conjectura P≥D continuam abertas em dimensão arbitrária.

## 5. Artefatos e validação

- scripts/verify_stage583cz3ah7_306_external_cover_multiplicity.py
- scripts/tests/test_stage583cz3ah7_306_external_cover_multiplicity.py
- .github/workflows/verify-stage583cz3ah7-306.yml

O verificador constrói as fibras exatas, extrai o índice único da fibra dupla e conta todas as coberturas externas para cada incidência Y⊆Z. O censo terminou sem violações; os três testes unitários passaram.

CI aprovada: [50022489226](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50022489226).

## 6. Próxima etapa AH.7.307

Investigar as incidências com c=1 e n_Z≥4, nas quais existem representações adicionais além do par produzido pela cobertura externa única:
1. caracterizar essas representações extras;
2. estudar se uma representação extra em Z induz fibras duplas adicionais ou uma estrutura de cobertura menor;
3. agrupar as fibras duplas por vizinhança superior e medir a capacidade sem dupla contagem;
4. formular um lema local de Hall que trate simultaneamente os casos c≥2 e c=1.

A prioridade é obter um mecanismo de alocação de capacidade por fibra superior, não apenas por incidência.
