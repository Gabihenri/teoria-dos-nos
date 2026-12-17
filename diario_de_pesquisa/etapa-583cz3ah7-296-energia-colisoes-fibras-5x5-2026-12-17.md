# Etapa 583-CZ.3-AH.7.296 — energia de colisões das fibras em 5×5

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Motivação

A etapa AH.7.295 mostrou que o déficit
\[
\Delta=2^m-\mu
=\sum_{Y\in\operatorname{Im}\Phi}(|\Phi^{-1}(Y)|-1)
\]
pode distribuir-se por perfis muito diferentes. Nesta etapa introduzimos uma estatística que registra pares de subfamílias que produzem a mesma união:
\[
E(\mathcal B)=\sum_{Y\in\operatorname{Im}\Phi}
\binom{|\Phi^{-1}(Y)|}{2}.
\]
Equivalentemente, \(E\) conta pares não ordenados distintos \(S,T\subseteq[m]\) com \(\Phi(S)=\Phi(T)\).

Como \(\binom{n}{2}\) não é linear em \(n-1\), \(E\) retém informação sobre a concentração das fibras que o déficit sozinho não registra.

## 2. Censo exato 5×5

Repetimos a enumeração dos multiconjuntos de cinco geradores não vazios, conectados, cobridores e com \(C_4\): 246.239 famílias.

Para cada família calculamos simultaneamente:
- \(\mu\), número de uniões distintas;
- \(\Delta=32-\mu\), déficit;
- \(E\), número de pares de subfamílias na mesma fibra;
- maior cardinalidade de uma fibra.

Resultado novo, em todas as 246.239 famílias:
\[
\boxed{2E\geq3\Delta.}
\]
Não houve contraexemplo. A igualdade ocorre em exatamente 20 famílias.

O menor valor de \(E\) é 24, atingido em famílias com \(\mu=16\). O maior valor é 465, no caso degenerado em que os cinco geradores são o universo inteiro.

## 3. Faixas exatas de energia por \(\mu\)

A tabela fornece quantidade de famílias, energia mínima e energia máxima em cada classe:

| \(\mu\) | Famílias | \(E_{\min}\) | \(E_{\max}\) |
|---:|---:|---:|---:|
| 2 | 1 | 465 | 465 |
| 3 | 115 | 225 | 435 |
| 4 | 1.740 | 169 | 406 |
| 5 | 9.325 | 105 | 378 |
| 6 | 25.460 | 93 | 351 |
| 7 | 42.351 | 77 | 325 |
| 8 | 47.860 | 61 | 300 |
| 9 | 44.850 | 45 | 276 |
| 10 | 34.125 | 42 | 253 |
| 11 | 21.935 | 39 | 231 |
| 12 | 11.022 | 36 | 210 |
| 13 | 5.160 | 31 | 155 |
| 14 | 1.740 | 46 | 154 |
| 15 | 240 | 59 | 98 |
| 16 | 315 | 24 | 136 |

A energia mínima não é monotônica em \(\mu\), o que reforça que não se deve inferir o perfil de colisões apenas pelo número de uniões distintas.

## 4. Interpretação e limite lógico

A desigualdade observada equivale a
\[
E\geq\frac32(2^m-\mu).
\]
No caso \(m=5\), ela é confirmada por enumeração exata sob as hipóteses de conectividade, cobertura e presença de \(C_4\).

**Importante:** isso ainda não prova \(\Delta\geq16\). A desigualdade relaciona duas estatísticas da mesma partição em fibras, mas não fornece por si só uma cota inferior absoluta para \(\Delta\). Tampouco a verificação em dimensão 5 estabelece a desigualdade para \(m\) geral.

A nova conjectura auxiliar é:
\[
C_4>0\quad\Longrightarrow\quad
E(\mathcal B)\geq\frac32(2^m-\mu(\mathcal B)),
\]
para famílias conectadas e cobridoras de \(m\) geradores não vazios sobre \(m\) elementos. Ela precisa ser testada em dimensões adicionais antes de qualquer tentativa de prova.

## 5. Testemunha de igualdade

A enumeração encontra exatamente 20 famílias com
\[
2E=3\Delta.
\]
O verificador preserva a contagem de igualdade, além dos extremos de \(E\) por classe de \(\mu\), para que futuras dimensões possam ser comparadas.

## 6. Implementação

- \`scripts/verify_stage583cz3ah7_296_m5_collision_energy.py\`
- \`scripts/tests/test_stage583cz3ah7_296_m5_collision_energy.py\`
- \`.github/workflows/verify-stage583cz3ah7-296.yml\`

O script enumera multiconjuntos sem ordená-los artificialmente, constrói as fibras por máscaras de união e calcula \(E\) diretamente como soma de coeficientes binomiais das multiplicidades.

## 7. Estado científico

**Exato por enumeração:** censo 5×5, faixas de energia por \(\mu\), mínimo global \(E=24\), 20 casos de igualdade e ausência de violações de \(2E\geq3\Delta\).

**Conjectura auxiliar:** a desigualdade \(2E\geq3\Delta\) em dimensão arbitrária sob as hipóteses do problema.

**Em aberto:** provar a conjectura auxiliar, determinar se ela pode ser fortalecida para fornecer uma cota inferior absoluta para \(\Delta\), e estabelecer a conjectura principal \(\mu\leq2^{m-1}\).

## 8. CI e homologação

A execução [\`50016205633\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50016205633) terminou com sucesso. O censo exato, a desigualdade observada, os 20 casos de igualdade e os testes unitários foram aprovados. A CI certifica a reprodutibilidade em 5×5, não a conjectura auxiliar para dimensões arbitrárias.

## 9. Correção posterior — AH.7.298

A desigualdade \(2E\geq3\Delta\), inicialmente tratada aqui como conjectura auxiliar, foi provada em geral na AH.7.298. O argumento vale para qualquer aplicação de união: se duas subfamílias distintas \(S,T\) têm a mesma união, então \(S\cup T\) é uma terceira subfamília distinta na mesma fibra. Logo toda fibra tem tamanho 1 ou pelo menos 3, e
\[
2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)\geq0.
\]
Portanto, os dados 5×5 deste diário permanecem como censo exato, mas não são necessários para provar a desigualdade. A conjectura principal sobre \(\mu\leq2^{m-1}\) permanece aberta.

## 10. Retificação da retificação — AH.7.298

A nota corretiva anterior desta etapa continha uma prova inválida: \(S\cup T\) não é distinto de \(S,T\) quando as subfamílias são comparáveis por inclusão. A AH.7.298 foi reaberta e corrigida. A desigualdade \(2E\geq3\Delta\) **não é universal**; o contraexemplo \((B_1,B_2)=(\{1\},\{1,2\})\) tem fibras de tamanhos \(1,1,2\) e \(2E-3\Delta=-1\). A identidade geral correta é \(2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)\). A versão restrita a famílias conectadas, cobridoras e com \(C_4\) permanece conjectural, sustentada pelos censos 4×4, 5×5 e 6×6. Ver diário corrigido AH.7.298.
