# Etapa 241 — Auditoria dos rótulos triangulares da cúspide da strand — 15/12/2026

## 1. Fonte e objetivo

Foi reexaminada diretamente a Figura 2.3(b) de Ibarra, Mathews e Purcell, em conjunto com a Tabela 2.2 da mesma publicação. O objetivo é determinar que informação a figura fornece para comparar o toro desenhado com o link semissimplicial reconstruído nas Etapas 239–240.

Fonte primária: D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, seção 2.1, Figura 2.3 e Tabela 2.2, https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf.

## 2. Informação visual efetivamente fornecida

A Figura 2.3(b) apresenta o toro da cúspide da strand como uma faixa retangular com identificações de borda, subdividida em triângulos. As faces triangulares recebem rótulos do tipo Δ_i^j, que identificam o tetraedro de origem na notação da Tabela 2.2. A figura também marca as direções meridiana μ e longitudinal λ e os vértices geométricos r, r′, x, y e p.

Cada tetraedro ideal possui três vértices locais pertencentes à cúspide da strand (índices locais 1,2,3, conforme a identificação de cúspide da Etapa 236). Por isso, cada tetraedro contribui com três triângulos no link da strand. O rótulo Δ_i^j identifica o tetraedro, mas não distingue, por si só, qual dos três índices locais produziu cada ocorrência.

## 3. Comparação com a reconstrução combinatória

A reconstrução da Etapa 239 fornece os 24 triângulos como ocorrências distintas (t,v), com t=0,…,7 e v=1,2,3, além das identificações de seus lados induzidas pela Tabela 2.2. A Figura 2.3(b) fornece a disposição geométrica e o tetraedro de origem de cada triângulo. A comparação completa deve, portanto, ser um isomorfismo de triangulações coloridas por tetraedro, preservando as identificações de borda e a orientação do toro.

Não é correto reduzir o problema a um simples emparelhamento de nomes: para cada tetraedro há três ocorrências com o mesmo rótulo de tetraedro, e a bijeção entre essas ocorrências e v=1,2,3 precisa ser compatível simultaneamente com os três lados de cada triângulo e com todos os face-pairings.

## 4. Limite desta etapa

Foi confirmada a estrutura de dados necessária para a próxima comparação, mas não foi transcrita uma tabela completa e inequívoca das 24 faces desenhadas com seus três vértices ordenados e suas identificações de lado. Sem essa transcrição, não se executou uma busca exaustiva de isomorfismos coloridos, nem se pode afirmar que as 96 atribuições candidatas da Etapa 240 tenham sido reduzidas.

Também não foram extraídos edge-paths para μ ou λ, nem calculadas suas classes em H1 do toro. A orientação das setas μ e λ no desenho fixa direções geométricas, mas não substitui a cadeia combinatória explícita.

## 5. Consequência metodológica

A etapa seguinte deve codificar a Figura 2.3(b) como um complexo triangular finito com:

1. 24 faces triangulares, cada uma colorida pelo tetraedro Δ_i^j;
2. os oito vértices geométricos do toro, com os rótulos r,r′,x,x,y,y,p,p após as identificações;
3. 36 arestas com seus emparelhamentos e orientações;
4. os ciclos orientados μ e λ como sequências de arestas;
5. as identificações de borda do retângulo fundamental.

Em seguida, enumerar os isomorfismos que preservam cores dos triângulos, incidências, identificações e orientação. A saída deve listar todas as soluções, ou provar que não há nenhuma para a transcrição adotada. Só uma solução única — ou uma ambiguidade residual explicitamente classificada — permitirá transportar μ e λ ao modelo semissimplicial.

## 6. Estado

- Confirmado: a figura fornece rótulos de tetraedro para os triângulos, vértices geométricos e direções μ,λ.
- Confirmado: cada tetraedro fornece três ocorrências de triângulos na cúspide da strand.
- Pendente: correspondência de cada ocorrência com o índice local v=1,2,3.
- Pendente: transcrição verificável dos 24 triângulos e dos 36 lados desenhados.
- Pendente: caminhos periféricos μ,λ como edge-paths e suas classes homológicas.

Não há resultado de novidade matemática nesta etapa; trata-se de uma auditoria e preparação de uma identificação combinatória marcada.