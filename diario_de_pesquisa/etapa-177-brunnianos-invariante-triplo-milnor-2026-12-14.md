# Etapa 177 — Enlaces Brunnianos e invariante triplo de Milnor — 14/12/2026

## 1. Objetivo

Estudar a ligação coletiva que não é detectada pelos números de enlace par a par. Introduzimos enlaces Brunnianos e o invariante triplo de Milnor para enlaces orientados e ordenados de três componentes, com ênfase nos anéis borromeanos.

## 2. Enlaces Brunnianos

Um enlace é Brunniano se é não trivial, mas todo subenlace próprio é trivial. Os anéis borromeanos são o exemplo clássico de três componentes: removendo qualquer componente, as duas restantes formam um unlink.

Para \(B=K_1\cup K_2\cup K_3\), temos:
\[
\operatorname{lk}(K_1,K_2)=
\operatorname{lk}(K_1,K_3)=
\operatorname{lk}(K_2,K_3)=0.
\]
Assim, a matriz de enlace é nula, igual à matriz do unlink de três componentes. Mesmo assim, os borromeanos não são isotópicos ao unlink.

## 3. Invariante triplo de Milnor

Para um enlace orientado e ordenado de três componentes, o invariante triplo de Milnor é usualmente denotado por \(\bar\mu(123)\). Em geral, ele é definido como uma classe residual módulo o máximo divisor comum dos três números de enlace par a par. Quando todos esses números são zero, a indeterminação desaparece e \(\bar\mu(123)\) é um inteiro.

Para os anéis borromeanos:
\[
\bar\mu(123)=\pm1,
\]
com sinal dependente das orientações e da ordenação das componentes. Para o unlink de três componentes, o valor é zero.

Portanto, o invariante distingue os borromeanos do unlink, embora ambos tenham matriz de enlace nula.

## 4. Interpretação geométrica por superfícies de Seifert

Suponha que os três números de enlace par a par sejam zero. Para cada componente \(K_i\), podemos escolher uma superfície de Seifert orientada \(F_i\) com \(\partial F_i=K_i\), que não intersecta as outras componentes do enlace. Colocamos as três superfícies em posição geral.

As interseções de duas superfícies são, genericamente, curvas; a interseção das três superfícies é um conjunto finito de pontos. A contagem algébrica desses pontos — com sinais determinados pelas orientações das três superfícies e do espaço ambiente — representa o invariante triplo:
\[
\bar\mu(123)=\#_{\mathrm{alg}}(F_1\cap F_2\cap F_3).
\]

A expressão é entendida sob as hipóteses e escolhas admissíveis acima; a independência do resultado em relação às escolhas de superfícies é um teorema, não uma consequência de contar pontos sem sinais. Para os borromeanos, uma escolha adequada de superfícies apresenta um único ponto triplo, com sinal \(+1\) ou \(-1\). Para o unlink, podemos escolher superfícies disjuntas e obter zero.

Essa interpretação geométrica é devida ao desenvolvimento de Milnor e às formulações em termos de superfícies de Seifert, incluindo o trabalho de Mellor e Melvin.

## 5. Isotopia ambiente e homotopia de enlace

É necessário distinguir:

- **Isotopia ambiente:** as componentes não podem atravessar umas às outras.
- **Homotopia de enlace:** permite autointerseções de uma componente, mas componentes distintas permanecem disjuntas.

Os invariantes de Milnor são especialmente adequados à classificação por homotopia de enlace. Para enlaces de três componentes, os três números de enlace par a par e o invariante triplo, considerado módulo o máximo divisor comum dos números de enlace, formam um sistema completo de invariantes para essa classificação por homotopia.

Quando os três números de enlace são zero, o invariante triplo é inteiro. Não se deve confundir essa classificação por homotopia de enlace com classificação por isotopia ambiente: o invariante triplo não é um classificador completo de enlaces em geral.

## 6. O que foi demonstrado e o que permanece

- **Resultado anterior reutilizado:** a matriz de enlace dos borromeanos e do unlink de três componentes é nula.
- **Resultado clássico introduzido:** \(\bar\mu(123)=\pm1\) para os borromeanos e zero para o unlink.
- **Interpretação geométrica:** contagem algébrica dos pontos de interseção tripla de superfícies de Seifert, no caso em que os números de enlace par a par são zero.
- **Distinção conceitual:** homotopia de enlace não é isotopia ambiente.
- **Limite:** o invariante triplo não classifica todos os enlaces por isotopia ambiente.
- **Cálculo independente:** não reconstruímos nesta etapa a definição algébrica via grupo fundamental e expansão de Magnus; isso fica para uma etapa posterior.
- **Originalidade/prioridade:** nenhuma reivindicação. São resultados clássicos.
- **Bibliografia:** preliminar e não exaustiva.

## 7. Referências

- D. DeTurck, H. Gluck, R. Komendarczyk, P. Melvin, H. Nuchi, C. Shonkwiler e D. S. Vela-Vick, “Generalized Gauss maps and integrals for three-component links: Toward higher helicities for magnetic fields and fluid flows, part II”, *Algebraic & Geometric Topology* 13 (2013), 2897–2923. DOI: https://doi.org/10.2140/agt.2013.13.2897. Texto: https://msp.org/agt/2013/13-5/agt-v13-n5-p10-s.pdf
- D. DeTurck, H. Gluck, R. Komendarczyk, P. Melvin, C. Shonkwiler e D. S. Vela-Vick, “Triple Linking Numbers, Ambiguous Hopf Invariants and Integral Formulas for Three-Component Links”. https://vela-vick.com/wp-content/uploads/2015/05/MilnorAnn.pdf
- T. Moriyama, “Milnor’s Triple Linking Number”, *Journal of Mathematical Sciences, the University of Tokyo*, seção 9.1. https://www.ms.u-tokyo.ac.jp/journal/pdf/jms180204.pdf
- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. DOI: https://doi.org/10.2140/agt.2003.3.557. https://arxiv.org/abs/math/0110001
- C. W. Davis, M. Nagel, P. Orson e M. Powell, “Surface Systems and Triple Linking Numbers”. https://www.maths.gla.ac.uk/~mpowell/Milnor-invariants-pub.pdf

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 178 — Definição algébrica dos invariantes de Milnor: grupo fundamental do complemento, meridianos, longitude e série de Magnus. O objetivo será construir a definição a partir de palavras de grupo, sem ocultar as hipóteses e indeterminações.
