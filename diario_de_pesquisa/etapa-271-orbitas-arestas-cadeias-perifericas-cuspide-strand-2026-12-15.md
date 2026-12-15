# Etapa 271 — Órbitas orientadas de arestas e cadeias periféricas — 15/12/2026

## 1. Objetivo e delimitação

Esta etapa completa a numeração inequívoca das 36 órbitas de arestas do toro da cúspide *knot strand*, usando a tabela de adjacência da Etapa 261 e os 12 vértices/24 triângulos da Etapa 259. Em seguida, escreve os caminhos \(\mu\) e \(\lambda\) da Etapa 268 como cadeias integrais.

A etapa também revisita a correspondência com os rótulos \(m_1,m_2,m_3\). As fontes publicadas identificam a componente *knot strand* de um lado e rotulam os meridianos do diagrama de Meilhan de outro, mas não fornecem uma isotopia marcada entre esses desenhos. A numeração celular pode avançar sem fingir que essa permutação já foi resolvida.

## 2. Convenções de incidência

Denotamos por \(T_{t,v}\) o triângulo do link associado ao tetraedro \(t\) e ao vértice local \(v\in\{1,2,3\}\) da cúspide strand. O lado indicado por \(w\ne v\) é o lado oposto ao canto correspondente à extremidade local \(w\).

Usamos a notação de ocorrência:
\[
(t/v\mid w),
\]
para o lado \(w\) do triângulo \(T_{t,v}\). Os pareamentos recíprocos da Etapa 261 identificam pares dessas ocorrências. Cada órbita contém exatamente duas ocorrências; há 72 ocorrências de lados e 36 órbitas.

Os vértices globais são \(V_0,\ldots,V_{11}\), com os cantos de cada triângulo exatamente como na tabela corrigida da Etapa 259.

## 3. Regra de numeração e orientação

Para cada órbita, ordenamos suas duas ocorrências lexicograficamente pelo triplo \((t,v,w)\), usando a menor como representante. Ordenamos os 36 representantes e atribuímos IDs \(e_{01},\ldots,e_{36}\).

A orientação de cada aresta é escolhida do menor para o maior índice de vértice global. Portanto, uma aresta com extremos \(V_i,V_j\), \(i<j\), é orientada \(V_i\to V_j\). Não há laços nesta triangulação, embora existam arestas paralelas com os mesmos extremos; elas conservam IDs distintos.

## 4. Tabela completa das 36 órbitas

| ID | Ocorrências identificadas | Extremos | Orientação |
|---|---|---|---|
| e01 | (0/1\|0), (5/1\|0) | V₁,V₂ | V₁→V₂ |
| e02 | (0/1\|2), (1/1\|3) | V₀,V₂ | V₀→V₂ |
| e03 | (0/1\|3), (3/1\|2) | V₀,V₁ | V₀→V₁ |
| e04 | (0/2\|0), (5/3\|0) | V₃,V₄ | V₃→V₄ |
| e05 | (0/2\|1), (1/1\|2) | V₀,V₄ | V₀→V₄ |
| e06 | (0/2\|3), (3/3\|2) | V₀,V₃ | V₀→V₃ |
| e07 | (0/3\|0), (5/2\|0) | V₆,V₇ | V₆→V₇ |
| e08 | (0/3\|1), (1/3\|2) | V₅,V₇ | V₅→V₇ |
| e09 | (0/3\|2), (1/2\|3) | V₅,V₆ | V₅→V₆ |
| e10 | (1/1\|0), (4/1\|0) | V₂,V₄ | V₂→V₄ |
| e11 | (1/2\|0), (4/3\|0) | V₃,V₆ | V₃→V₆ |
| e12 | (1/2\|1), (2/2\|3) | V₃,V₅ | V₃→V₅ |
| e13 | (1/3\|0), (4/2\|0) | V₁,V₇ | V₁→V₇ |
| e14 | (1/3\|1), (2/1\|3) | V₁,V₅ | V₁→V₅ |
| e15 | (2/1\|0), (6/3\|0) | V₁,V₈ | V₁→V₈ |
| e16 | (2/1\|2), (3/2\|1) | V₅,V₈ | V₅→V₈ |
| e17 | (2/2\|0), (6/2\|0) | V₃,V₇ | V₃→V₇ |
| e18 | (2/2\|1), (3/2\|3) | V₅,V₇ | V₅→V₇ |
| e19 | (2/3\|0), (6/1\|0) | V₄,V₉ | V₄→V₉ |
| e20 | (2/3\|1), (3/1\|3) | V₀,V₄ | V₀→V₄ |
| e21 | (2/3\|2), (3/3\|1) | V₀,V₉ | V₀→V₉ |
| e22 | (3/1\|0), (7/1\|0) | V₁,V₄ | V₁→V₄ |
| e23 | (3/2\|0), (7/3\|0) | V₇,V₈ | V₇→V₈ |
| e24 | (3/3\|0), (7/2\|0) | V₃,V₉ | V₃→V₉ |
| e25 | (4/1\|2), (5/1\|3) | V₂,V₁₀ | V₂→V₁₀ |
| e26 | (4/1\|3), (7/1\|2) | V₄,V₁₀ | V₄→V₁₀ |
| e27 | (4/2\|1), (5/1\|2) | V₁,V₁₀ | V₁→V₁₀ |
| e28 | (4/2\|3), (7/3\|2) | V₇,V₁₀ | V₇→V₁₀ |
| e29 | (4/3\|1), (5/3\|2) | V₃,V₁₁ | V₃→V₁₁ |
| e30 | (4/3\|2), (5/2\|3) | V₆,V₁₁ | V₆→V₁₁ |
| e31 | (5/2\|1), (6/2\|3) | V₇,V₁₁ | V₇→V₁₁ |
| e32 | (5/3\|1), (6/1\|3) | V₄,V₁₁ | V₄→V₁₁ |
| e33 | (6/1\|2), (7/2\|1) | V₉,V₁₁ | V₉→V₁₁ |
| e34 | (6/2\|1), (7/2\|3) | V₃,V₁₁ | V₃→V₁₁ |
| e35 | (6/3\|1), (7/1\|3) | V₁,V₁₀ | V₁→V₁₀ |
| e36 | (6/3\|2), (7/3\|1) | V₈,V₁₀ | V₈→V₁₀ |

**Auditoria:** 72 ocorrências particionadas em 36 pares disjuntos; todos os pareamentos são recíprocos; cada lado tem uma única órbita; extremos concordam nas duas ocorrências de cada órbita. A tabela mantém separadas as arestas paralelas: por exemplo, \(e_{05}\ne e_{20}\), embora ambas tenham extremos \(V_0,V_4\).

## 5. Caminho meridiano como cadeia

A Etapa 268 registra:
\[
\mu_s:V_0\longrightarrow V_4\longrightarrow V_0.
\]
O primeiro segmento é a ocorrência \((3/1\mid3)\), pertencente à órbita \(e_{20}\), e percorre a orientação escolhida \(V_0\to V_4\). O segundo é \((1/1\mid2)\), pertencente a \(e_{05}\), percorrido no sentido contrário à orientação escolhida.

Logo:
\[
\boxed{\mu_s=e_{20}-e_{05}.}
\]
Sua fronteira é:
\[
\partial\mu_s=(V_4-V_0)-(V_4-V_0)=0.
\]

## 6. Caminho longitudinal como cadeia

A Etapa 268 registra:
\[
\lambda_s:V_0\to V_1\to V_5\to V_3\to V_0.
\]
Os quatro segmentos pertencem, respectivamente, às órbitas \(e_{03},e_{14},e_{12},e_{06}\). Comparando o sentido de percurso com a orientação canônica:
- \(V_0\to V_1\): \(+e_{03}\);
- \(V_1\to V_5\): \(+e_{14}\);
- \(V_5\to V_3\): \(-e_{12}\);
- \(V_3\to V_0\): \(-e_{06}\).

Portanto:
\[
\boxed{\lambda_s=e_{03}+e_{14}-e_{12}-e_{06}.}
\]
E:
\[
\begin{aligned}
\partial\lambda_s
&=(V_1-V_0)+(V_5-V_1)-(V_5-V_3)-(V_3-V_0)\\
&=0.
\end{aligned}
\]

As duas cadeias são ciclos integrais explícitos no complexo de cadeias da triangulação do toro.

## 7. O que esta etapa resolve — e o que não resolve

**Resolvido:**
1. IDs inequívocos para as 36 órbitas de arestas.
2. Orientação canônica para todas as arestas.
3. Cadeias integrais exatas para os edge-paths periféricos \(\mu_s\) e \(\lambda_s\).
4. Verificação explícita de \(\partial\mu_s=\partial\lambda_s=0\).
5. Distinção entre as duas arestas paralelas de extremos \(V_0,V_4\).

**Ainda não resolvido:**
1. Correspondência marcada entre a componente *knot strand* de Ibarra–Mathews–Purcell e um índice específico \(m_i\) no diagrama de Meilhan.
2. Aplicação de comparação de cadeias entre o complexo do toro triangulado e a espinha de Wirtinger/Fox.
3. Valores de cochains \(u_a,u_b,u_c\) em cada uma das 36 arestas.
4. Produtos cup e cochains primitivas de Massey no modelo semissimplicial.

A construção desta etapa é inteiramente interna à triangulação publicada e não depende da permutação ainda ausente entre os dois diagramas.

## 8. Auditoria da correspondência de componentes

Ibarra–Mathews–Purcell descrevem dois *crossing circles* e uma *knot strand* e identificam a Figura 2.3(b) como a cúspide da *knot strand*. Meilhan, por sua vez, rotula os componentes do seu diagrama por 1, 2, 3 e escolhe meridianos \(m_1,m_2,m_3\). Nenhuma das passagens examinadas fornece uma isotopia marcada entre os desenhos ou uma tabela de transporte de rótulos.

Assim, o dado documental fixa a componente geométrica da triangulação, mas não fixa a qual coordenada \(m_i\) ela deve ser enviada. No nível dos rótulos, permanecem três possibilidades para o índice da *knot strand*; a troca dos outros dois rótulos também não está determinada. Não escolhemos uma delas por inspeção visual não certificada.

## 9. Próximo passo

Construir uma comparação de cadeias que não dependa de atribuir prematuramente \(m_1,m_2,m_3\): primeiro calcular a homologia periférica marcada da triangulação e obter os cociclos integrais duais aos ciclos \(\mu_s,\lambda_s\); depois comparar esse par com o sistema periférico de Fox, permitindo explicitamente uma permutação de componentes e registrando-a como dado a determinar. Uma identificação geométrica marcada posterior poderá fixar a permutação.

## 10. Referências

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, Seção 2.1, Figura 2.1, Tabela 2.2 e Figura 2.3(b), pp. 3–5. https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf
- J.-B. Meilhan, “Linking number and Milnor invariants”, Exemplo 3.6, p. 4 do PDF, com a convenção de meridianos na nota 2. https://arxiv.org/abs/1812.03319
- Etapas 259, 261, 268, 269 e 270 deste diário.

**Classificação:** reconstrução combinatória e cálculo exato de cadeias periféricas. Não é um resultado novo sobre o enlace; não há alegação de prioridade.

## 11. Reprodutibilidade computacional

O script `scripts/borromean_strand_cusp_edge_orbits.py` foi adicionado para reconstruir as 72 ocorrências, calcular as 36 órbitas, atribuir os IDs e conferir os ciclos e suas fronteiras. Uma execução independente da mesma reconstrução em Python produziu `72 side occurrences -> 36 edge orbits`, `mu_s = e20 - e05` e `lambda_s = e03 + e14 - e12 - e06`, com ambas as fronteiras nulas. O script foi registrado no repositório; não há execução de CI reportada para este commit.
