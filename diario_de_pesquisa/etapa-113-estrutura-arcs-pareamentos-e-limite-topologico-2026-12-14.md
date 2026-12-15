# Etapa 113 — Estrutura \`Arcs\`: pareamentos e limite topológico — 14/12/2026

## 1. Objetivo

Investigar se o código kht++ oferece uma estrutura interna que permita passar da lista de cortes/orientações da apresentação de Morse para a conectividade dos extremos. A auditoria foi feita no repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

## 2. Estrutura encontrada

Em \`sources/headers/Cob.h\`, a classe \`Arcs\` armazena:
\[
\texttt{std::vector<TE> arcs}.
\]
O comentário do código especifica que a entrada de índice \(i\) é o extremo conectado ao extremo \(i\). Portanto, a estrutura é um pareamento perfeito codificado por uma involução sem pontos fixos:
\[
\alpha(i)=j,\qquad \alpha(j)=i,\qquad \alpha^2=\mathrm{id},\quad \alpha(i)\ne i.
\]
O método \`pairs()\` converte essa representação em pares \((i,j)\), com \(i<j\), e \`check()\` verifica a condição de involução.

A classe \`CobObj\` é documentada como um tangle crossingless de dois lados (extremos superiores e inferiores), com número de extremos em cada lado e um objeto \`Arcs\`. Isso confirma que o pareamento é uma representação combinatória de objetos sem cruzamentos na categoria de cobordismos.

## 3. Operações de cap e cup

No arquivo \`sources/modules/Cob.cpp\`:

- \`Arcs::addCap(i)\): desloca em duas unidades os parceiros com índice \(\ge i\), insere duas posições e as conecta entre si. A nova conexão local é \((i,i+1)\).
- \`Arcs::addCup(i)\): conecta os parceiros dos extremos \(i\) e \(i+1\), apaga esses dois extremos e renumera os índices restantes.
- \`Arcs::addCupGCC(i)\): verifica se \(i\) e \(i+1\) já eram parceiros; nesse caso, a composição fecha uma componente.
- \`Arcs::components_to(a2)\`: calcula componentes ao compor dois pareamentos crossingless.

Essas operações são precisamente a álgebra combinatória de pareamentos necessária para compor resoluções crossingless.

## 4. O limite: cruzamentos não são pareamentos

A classe \`Arcs\` não armazena o cruzamento \(x_i\) ou \(y_i\) como um pareamento único. Um cruzamento possui duas resoluções possíveis no complexo; a informação do cruzamento e de seus mapas pertence à estrutura de complexo/cobordismos, não a um único objeto \`Arcs\`.

Consequentemente, não é correto aplicar somente \`addCap\` e \`addCup\` à palavra do tangle e declarar que se obteve a conectividade completa do tangle original. Para isso seria necessário:
1. manter a informação de cada cruzamento;
2. especificar a resolução em cada cruzamento;
3. compor os objetos crossingless e os mapas correspondentes;
4. recuperar a identificação geométrica dos extremos externos do diagrama original.

A classe \`Tangle\` guarda a apresentação por slices e os cortes de orientação, enquanto \`Arcs\` pertence à camada de objetos crossingless do cálculo de cobordismos. São estruturas relacionadas, mas não intercambiáveis.

## 5. Consequência para a pergunta sobre a esfera de Conway

O achado fornece uma ferramenta para reconstruir conectividades de resoluções, mas não determina:
- qual par de extremos do diagrama é identificado com cada puncture da esfera de Conway;
- qual puncture é o especial;
- quais são os dois arcos parametrizadores de \(S^2_{4,*}\);
- como a marcação é transportada pela rotação de \(\pi/2\) mencionada em KWZ24, §7.8.

Em particular, a lista de pares produzida por \`Arcs\` não pode ser identificada com os quatro punctures sem uma identificação adicional do diagrama e da sua fronteira.

## 6. Resultado e classificação

- **Confirmado no código:** \`Arcs\` é um pareamento perfeito de extremos de tangles crossingless.
- **Confirmado no código:** cap, cup e composição de pareamentos têm operações explícitas.
- **Limite demonstrado pela arquitetura:** \`Arcs\` isoladamente não codifica um cruzamento não resolvido nem a marcação da Conway sphere.
- **Próximo passo:** examinar como os complexos de Bar-Natan são construídos a partir dos slices \(x_i,y_i\), e como as resoluções e os mapas são conectados aos extremos externos.
- **Não determinado:** matriz efetiva da rotação, classes dos arcos parametrizadores e correspondência dos punctures.
- **Sem alegação de novidade.**

## 7. Referências de código

Repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`:
- \`sources/headers/Cob.h\`: declaração de \`Arcs\` e \`CobObj\`.
- \`sources/modules/Cob.cpp\`: \`Arcs::check\`, \`rotate\`, \`addCap\`, \`addCup\`, \`addCupGCC\`, \`components_to\`.
- \`sources/headers/Tangles.h\` e \`sources/modules/Tangles.cpp\`: apresentação de Morse e cortes de orientação.
