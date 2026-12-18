# AH.7.633 — auditoria exaustiva da regra cíclica do sinal orientado

**Data:** 17/12/2026  
**Base:** AH.7.629–632.

## 1. Questão

Verificar se a regra combinatória usada para calcular
\[
\operatorname{sgn}\det(t_{\rm over},t_{\rm under})
\]
é compatível com o determinante em coordenadas, sob as hipóteses de um crossing transversal: os quatro raios são distintos, os dois raios de cada strand são opostos e os pares de raios alternam na ordem cíclica.

## 2. Lema

Seja \((r_0,r_1,r_2,r_3)\) a ordem anti-horária dos quatro raios de um crossing, com os raios de cada strand em posições opostas. Se \(r_i\) é o raio orientado de avanço da strand over e \(r_j\) o raio orientado de avanço da strand under, então
\[
\operatorname{sgn}\det(t_{\rm over},t_{\rm under})=
\begin{cases}
+1,&j-i\equiv 1\pmod 4,\\
-1,&j-i\equiv 3\pmod 4.
\end{cases}
\]

**Demonstração.** Escolha coordenadas ortonormais positivas e represente os quatro raios, preservando a ordem cíclica, por ângulos \(\theta,\theta+\pi/2,\theta+\pi,\theta+3\pi/2\). Como os raios orientados escolhidos pertencem a strands distintas, a diferença angular é \(+\pi/2\) ou \(-\pi/2\) módulo \(2\pi\). Logo
\[
\det(t_{\rm over},t_{\rm under})
=\|t_{\rm over}\|\,\|t_{\rm under}\|\sin(\theta_{\rm under}-\theta_{\rm over}),
\]
cujo sinal é positivo no primeiro caso e negativo no segundo. A escala e a rotação comum não alteram o sinal. \(\square\)

A representação por ângulos igualmente espaçados é uma normalização da ordem cíclica, não uma afirmação de que os ângulos geométricos reais sejam retos.

## 3. Implementação

No arquivo `scripts/verify_r3_planar_embedding.py`:
- isolada a função `_determinant_sign_from_cyclic_order`;
- removida a condição tautológica que comparava um índice com a própria expressão que o define;
- a função agora exige quatro raios distintos, raios orientados presentes na rotação e diferença cíclica adjacente (1 ou 3);
- `_oriented_crossing_sign` deriva os raios orientados pelas trajetórias port-to-port e delega o sinal à regra isolada.

A função isolada documenta como pré-condições que os raios de cada strand sejam opostos e que as strands alternem. A verificação dessas propriedades estruturais pertence ao validador do certificado, não é inferida apenas dos dois raios orientados.

## 4. Verificação computacional

Foram adicionados dois testes:
1. enumeração das oito representações ordenadas admissíveis dos quatro raios, combinadas com as quatro escolhas possíveis dos raios orientados over/under;
2. rejeição de escolha de raios orientados pertencentes à mesma strand (raios opostos).

Total: **32 comparações** entre o sinal da regra cíclica e o sinal de \(\sin(\theta_{under}-\theta_{over})\) em coordenadas explícitas, além do teste de pré-condição inválida.

GitHub Actions:
- execução: **50201335678**, workflow **Verify oriented R3 embedding**, run number 3;
- compilação: success;
- suíte orientada R3: success;
- job `verify-r3`: **success**.

A suíte passou com os dois novos métodos de teste e os 12 testes anteriores.

## 5. Limites

A prova é condicional à interpretação de `rotation` como ordem anti-horária de raios locais e às propriedades geométricas de transversalidade/suavidade codificadas combinatoriamente. Ela não reconstrói essas propriedades a partir de pixels, não determina a ordem de alturas a partir da sombra e não prova isotopia relativa à fronteira.

A enumeração é exaustiva para as ordens e escolhas de raios representadas pelo modelo de quatro raios alternados. Não constitui classificação de todos os diagramas R3, nem transcrição independente dos painéis G2.

## 6. Veredito

**Lema matemático demonstrado sob as hipóteses declaradas; implementação testada e CI aprovada.** A regra do sinal é correta para um crossing transversal orientado com rotação anti-horária e raios opostos alternados. A etapa seguinte deve testar a robustez da extração dos raios orientados dos caminhos, incluindo casos com orientações e identificadores permutados, sem ampliar a conclusão para G2.

G2 permanece **não homologada nem refutada**.
