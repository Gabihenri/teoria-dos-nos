# Órbita de Dehn twists e limite de detecção — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** proposição formal demonstrada; exemplo topológico não construído.

Naturalidade: \(\mathcal I(gT)=g\mathcal I(T)\). Se \(g\) estabiliza a multicurva completa, então \(\mathcal I(gT)=\mathcal I(T)\). Logo o invariante não distingue os dois tangles na órbita.

Isso não prova \(gT\not\sim T\), nem prova \(gT\sim T\). A invariância publicada de uma componente \(\mathbf r_n(0)\) sob um Dehn twist não garante invariância das demais componentes do invariante completo.

Para construir o exemplo solicitado, precisamos verificar a igualdade da multicurva completa, incluindo tipo, inclinação, comprimento, bigraduação e sistemas locais, e depois provar não isotopia relativa usando complemento com estrutura periférica, cobertura ramificada com involução ou outro invariante forte.

A questão de existência permanece aberta neste projeto. Não registrar como exemplo realizado.


## Auditoria adicional — 14/12/2026

Foi provado o lema: um elemento parabólico não trivial de \(PSL(2,\mathbb Z)\) só pode estabilizar um conjunto finito de inclinações racionais se todas elas forem seu único ponto fixo. Portanto, a multicurva completa estabilizada por parabolismo tem uma única inclinação.

Se todas as componentes forem racionais, o Teorema 3.1 de Kotelskiy et al. implica splitness. Isso exclui contraexemplo nessa subclasse. A possibilidade residual é uma multicurva com componentes especiais \(s_{2n}\) na mesma inclinação (e, para tangles sem componentes fechadas, componentes racionais também podem aparecer).

Auditoria dos exemplos de “Thin links and Conway spheres” (Kotelskiy–Watson–Zibrowius, Compositio Math. 160 (2024), Tabelas 1 e 2):
- \(P_{2,-3}\): inclinações \(\infty\) e \(-2\);
- \(P_{2,-2}\): \(2\) e \(-2\);
- \(T_{4_1}\): \(\infty\) e \(4\);
- \(T_a\): especiais em \(2,1,0\), racional em \(1/2\);
- \(T_b\): especiais em \(\infty,4\), racional em \(15/4\).

Nenhum é candidato. A busca deve se concentrar em multicurvas de uma única inclinação que contenham componentes especiais. A hipótese de que o Dehn twist fixe essas componentes especiais não foi assumida: a Figura 5 só declara explicitamente a invariância das componentes \(r_n(0)\).
