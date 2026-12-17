# Etapa 583-CZ.3-AH.7.297 — energia de colisões das fibras em 6×6

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Testar em dimensão \(m=6\) a conjectura auxiliar introduzida na AH.7.296:
\[
C_4>0\Longrightarrow
E(\mathcal B)\geq\frac32(2^m-\mu(\mathcal B)),
\]
onde
\[
E(\mathcal B)=
\sum_{Y\in\operatorname{Im}\Phi}
\binom{|\Phi^{-1}(Y)|}{2}
\]
conta pares não ordenados de subfamílias com a mesma união.

A enumeração considera multiconjuntos não vazios de seis geradores sobre universo de seis elementos, permitindo repetições, e retém as famílias conectadas, cobridoras e com pelo menos um par \(C_4\).

## 2. Censo exato

O espaço bruto tem
\[
\binom{64+6-1}{6}=\binom{69}{6}=109.453.344
\]
multiconjuntos.

| Quantidade | Resultado |
|---|---:|
| Multiconjuntos candidatos | 109.453.344 |
| Conectados e cobridores | 96.221.835 |
| Conectados, cobridores e com \(C_4\) | 95.791.761 |
| Violações de \(2E\geq3(64-\mu)\) | **0** |
| Casos de igualdade | **30** |

Assim, a conjectura auxiliar sobrevive ao censo completo 6×6.

## 3. Extremos da energia

O mínimo é
\[
E_{\min}=48,\qquad \mu=32,
\]
com testemunha de máscaras
\[
(3,3,5,9,17,33).
\]
Como \(\Delta=64-32=32\), temos \(2E=96=3\Delta\): a igualdade é atingida.

O máximo é
\[
E_{\max}=1953,\qquad \mu=2,
\]
na família degenerada em que os seis geradores são o universo inteiro, máscaras \((63,63,63,63,63,63)\).

## 4. Histograma exato de \(\mu\)

A distribuição das 95.791.761 famílias com \(C_4\) é:

| \(\mu\) | Famílias |
|---:|---:|
| 2 | 1 |
| 3 | 304 |
| 4 | 9.760 |
| 5 | 106.420 |
| 6 | 590.040 |
| 7 | 1.982.436 |
| 8 | 4.519.738 |
| 9 | 7.781.155 |
| 10 | 10.858.440 |
| 11 | 12.814.580 |
| 12 | 13.120.577 |
| 13 | 11.898.006 |
| 14 | 9.838.450 |
| 15 | 7.222.960 |
| 16 | 5.303.535 |
| 17 | 3.582.237 |
| 18 | 2.508.846 |
| 19 | 1.505.745 |
| 20 | 1.006.965 |
| 21 | 557.040 |
| 22 | 317.730 |
| 23 | 117.675 |
| 24 | 84.660 |
| 25 | 42.690 |
| 26 | 14.040 |
| 27 | 2.880 |
| 28 | 2.880 |
| 29 | 720 |
| 32 | 1.251 |
| **Total** | **95.791.761** |

Não aparecem famílias com \(\mu=30\) ou \(\mu=31\). O máximo entre as famílias com \(C_4\) é 32, consistente com a etapa AH.7.291.

## 5. Consequências e limites

A desigualdade auxiliar
\[
2E\geq3(2^m-\mu)
\]
foi verificada em todos os multiconjuntos admissíveis 6×6 com \(C_4\), sem exceções. Combinada com o censo anterior, temos em \(m=6\):
\[
\mu\leq32=2^{6-1}
\]
para todas as famílias conectadas, cobridoras e com \(C_4\).

**Não é uma demonstração em dimensão arbitrária.** Os dados de 5×5 e 6×6 sustentam a conjectura auxiliar, mas não estabelecem a desigualdade para todo \(m\). Além disso, a desigualdade auxiliar sozinha não fornece uma cota absoluta para o déficit \(\Delta\), sem controle adicional da energia.

A etapa seguinte deve procurar uma prova combinatória para \(2E\geq3\Delta\), ou uma versão refinada que incorpore a estrutura de incidência do \(C_4\) e produza uma cota direta para \(\Delta\).

## 6. Implementação e reprodutibilidade

- \`scripts/borromean_stage583cz3ah7_297_exact_6x6_collision_energy.cpp\`
- \`scripts/tests/test_stage583cz3ah7_297_collision_energy.py\`
- \`.github/workflows/verify-stage583cz3ah7-297.yml\`

O programa C++ enumera cada multiconjunto exatamente uma vez por máscaras não decrescentes. Para cada família admissível, calcula as 64 uniões por programação dinâmica, obtém as multiplicidades das fibras e soma \(\binom{n_Y}{2}\). Verifica internamente os totais, o histograma, os extremos, as testemunhas e a ausência de violações.

## 7. Estado científico

**Exato por enumeração:** censo completo 6×6 de famílias com \(C_4\); histograma de \(\mu\); energia mínima e máxima; 30 igualdades; zero violações da desigualdade auxiliar.

**Conjectura auxiliar reforçada:** \(C_4>0\Rightarrow 2E\geq3(2^m-\mu)\), agora testada integralmente para \(m=5,6\).

**Em aberto:** prova geral da desigualdade auxiliar e demonstração da conjectura principal em dimensão arbitrária.

## 8. CI e homologação

A execução [\`50016695497\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50016695497) terminou com sucesso. A compilação C++20, a enumeração exaustiva completa, as verificações internas de totais/histograma/testemunhas e os testes Python foram aprovados. A homologação confirma o censo computacional 6×6; não prova a conjectura auxiliar para todo \(m\).

## 9. Correção posterior — AH.7.298

A desigualdade \(2E\geq3(2^m-\mu)\), registrada acima como conjectura auxiliar testada em 6×6, foi provada universalmente na AH.7.298. Para quaisquer \(S\ne T\) na mesma fibra, \(S\cup T\) é uma terceira subfamília na mesma fibra; portanto nenhuma fibra tem tamanho 2. A identidade
\[
2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)
\]
fornece a prova. O censo 6×6 continua válido e homologado como resultado computacional, mas não é necessário para essa desigualdade. A conjectura principal sobre \(\mu\leq2^{m-1}\) permanece aberta.

## 10. Retificação da retificação — AH.7.298

A nota corretiva anterior desta etapa continha uma prova inválida: \(S\cup T\) não é distinto de \(S,T\) quando as subfamílias são comparáveis por inclusão. A AH.7.298 foi reaberta e corrigida. A desigualdade \(2E\geq3\Delta\) **não é universal**; o contraexemplo \((B_1,B_2)=(\{1\},\{1,2\})\) tem fibras de tamanhos \(1,1,2\) e \(2E-3\Delta=-1\). A identidade geral correta é \(2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)\). A versão restrita a famílias conectadas, cobridoras e com \(C_4\) permanece conjectural, sustentada pelos censos 4×4, 5×5 e 6×6. Ver diário corrigido AH.7.298.
