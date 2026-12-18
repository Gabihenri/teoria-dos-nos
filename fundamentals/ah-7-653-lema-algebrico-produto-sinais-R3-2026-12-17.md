# AH.7.653 — lema algébrico para o produto dos sinais em três strands

**Data:** 17/12/2026  
**Escopo:** identidade algébrica para o grafo de crossings K3; distinção entre prova combinatória e realização topológica.

## 1. Convenção e hipóteses

Considere três strands orientadas, rotuladas A, B e C, com exatamente um crossing entre cada par. O conjunto de crossings é, portanto, identificado às arestas de
\[
K_3=\{AB,AC,BC\}.
\]

Fixe uma orientação-base para cada strand e uma ordem-base A<B<C. Seja
\(\kappa_{uv}\in\{\pm1\}\) o sinal orientado do crossing do par \(u,v\), calculado na convenção em que a primeira tangente é a da strand que passa por cima e a segunda é a da strand que passa por baixo.

Adotamos as duas leis locais da convenção determinantal:
1. inverter a ordem over/under em um crossing troca o sinal;
2. inverter a orientação de uma das duas strands incidentes troca o sinal.

Essas leis decorrem da antissimetria do determinante em duas dimensões e da linearidade em cada vetor:
\[
\det(v,u)=-\det(u,v),\qquad
\det(-u,v)=-\det(u,v).
\]

Não se pressupõe aqui uma isotopia entre diagramas: o resultado abaixo é uma identidade dos sinais sob as transformações descritas.

## 2. Lema

Seja \(\pi\) uma permutação da ordem de altura das três strands. Sejam \(r_A,r_B,r_C\in\{\pm1\}\) os fatores de orientação (−1 significa reverter a strand). Então os sinais transformados satisfazem
\[
\varepsilon_{uv}
=\kappa_{uv}\,h_{uv}(\pi)\,r_u r_v,
\]
onde \(h_{uv}(\pi)=-1\) quando a ordem relativa de \(u,v\) foi invertida em relação à ordem-base, e +1 caso contrário.

Consequentemente,
\[
\boxed{
\varepsilon_{AB}\varepsilon_{AC}\varepsilon_{BC}
=(\kappa_{AB}\kappa_{AC}\kappa_{BC})
\operatorname{sgn}(\pi).
}
\]

Em particular, o produto é independente das orientações individuais das três strands. Se o produto-base for +1, recupera-se a identidade registrada nas AH.7.651–652.

## 3. Demonstração

Multiplicando as três expressões locais:
\[
\begin{aligned}
\prod_{uv\in E(K_3)}\varepsilon_{uv}
&=\left(\prod_{uv}\kappa_{uv}\right)
  \left(\prod_{uv}h_{uv}(\pi)\right)
  (r_A r_B)(r_A r_C)(r_B r_C)\\
&=\left(\prod_{uv}\kappa_{uv}\right)
  \left(\prod_{uv}h_{uv}(\pi)\right)
  r_A^2r_B^2r_C^2.
\end{aligned}
\]
Como \(r_A^2=r_B^2=r_C^2=1\), o fator de orientação desaparece. Cada uma das três trocas relativas de altura corresponde a uma inversão da permutação. Logo
\[
\prod_{uv}h_{uv}(\pi)=(-1)^{\operatorname{inv}(\pi)}
=\operatorname{sgn}(\pi),
\]
o que conclui a demonstração.

## 4. Generalização útil: grafo de crossings

Para um grafo finito de strands com conjunto de crossings representado por arestas \(E(G)\), a mesma multiplicação dá
\[
\prod_{e\in E(G)}\varepsilon_e
=\left(\prod_e\kappa_e h_e\right)
\prod_{v\in V(G)}r_v^{\deg(v)}.
\]

Assim, a invariância sob reversão independente de qualquer strand ocorre se todos os vértices relevantes tiverem grau par. Em \(K_3\), cada vértice tem grau 2. Para grafos com vértices de grau ímpar, a reversão de uma strand incidente pode inverter o produto global. Essa condição é suficiente e, para invariância sob todas as reversões independentes, necessária.

A parcela \(\prod_e h_e\) é a paridade do número de arestas cujas ordens relativas foram trocadas. Ela coincide com o sinal de uma permutação completa quando o grafo é completo; para um grafo geral, não deve ser chamada automaticamente de sinal da permutação.

## 5. Verificação computacional independente da fixture

Foi acrescentado o teste `test_abstract_k3_sign_product_identity_exhaustively`, que não utiliza os dados geométricos da fixture. Enumera:
- os 8 vetores possíveis de sinais-base \((\kappa_{AB},\kappa_{AC},\kappa_{BC})\);
- as 6 ordens totais de altura;
- as 8 escolhas de orientação \((r_A,r_B,r_C)\).

Total: 384 combinações. Em todas, compara o produto calculado pela lei local com o produto-base multiplicado pela paridade da permutação.

Arquivo de teste: `tests/test_verify_r3_planar_embedding.py`.  
Commit do teste: `d43547ef64321c21ef690191bfcff130a9940f77`.

## 6. Limites científicos

O lema é uma demonstração algébrica sob as duas leis locais explicitadas. Ele não prova, por si só:
- que uma configuração arbitrária de três strands seja um diagrama planar admissível;
- que duas configurações sejam relacionadas por um movimento de Reidemeister III;
- que os seis portos de fronteira tenham a mesma ordem cíclica;
- que a transcrição geométrica G2 esteja correta;
- que toda convenção bibliográfica de sinal use a mesma ordenação de tangentes.

Para aplicar o lema a uma convenção externa, é necessário traduzir explicitamente a definição de sinal e conferir as duas leis locais. A validação topológica do movimento R3 continua sendo uma etapa distinta.

**Homologação CI:** workflow R3 #35, execução `50204713359`; compilação aprovada e 40 testes concluídos com `OK`, incluindo o teste abstrato de 384 combinações. O resultado computacional verifica a identidade codificada; a demonstração acima é algébrica e condicionada às hipóteses locais. Não constitui homologação de G2.
