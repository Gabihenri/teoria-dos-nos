# Etapa 165 — Permutação dos endpoints pela meia-volta vertical e teste dos emparelhamentos — 14/12/2026

## 1. Objetivo

Calcular a ação de \(g\), meia-volta vertical do tangle racional \(2/5\), nos quatro endpoints do chart quadrado, e testar quais emparelhamentos de dois arcos podem ser preservados por uma extensão ao tangle complementar.

## 2. Convenção de marcação

Fixamos o chart quadrado usual:
\[
E=\{NW,NE,SW,SE\},
\]
com \(NW\) e \(NE\) no lado superior e \(SW\) e \(SE\) no inferior. O eixo vertical passa pelo centro do quadrado e separa os lados esquerdo e direito.

Uma rotação de \(\pi\) em torno desse eixo troca os endpoints esquerdo e direito, mantendo a posição superior/inferior. Logo:
\[
\boxed{\sigma_g=(NW\ NE)(SW\ SE).}
\]

Essa permutação é a ação na fronteira no chart quadrado escolhido. A identificação desse chart com os rótulos da fronteira usados em m004 ou no pillowcase KWZ não foi construída nesta etapa.

## 3. Os três emparelhamentos

Há exatamente três emparelhamentos perfeitos de quatro pontos:
\[
P_h=\{\{NW,NE\},\{SW,SE\}\},
\]
\[
P_v=\{\{NW,SW\},\{NE,SE\}\},
\]
\[
P_d=\{\{NW,SE\},\{NE,SW\}\}.
\]

Aplicando \(\sigma_g\):

- Para \(P_h\), cada par é preservado individualmente:
  \[
  \{NW,NE\}\mapsto\{NW,NE\},\quad
  \{SW,SE\}\mapsto\{SW,SE\}.
  \]
- Para \(P_v\), os dois pares são trocados:
  \[
  \{NW,SW\}\mapsto\{NE,SE\},\quad
  \{NE,SE\}\mapsto\{NW,SW\}.
  \]
- Para \(P_d\), os dois pares também são trocados:
  \[
  \{NW,SE\}\mapsto\{NE,SW\},\quad
  \{NE,SW\}\mapsto\{NW,SE\}.
  \]

Portanto:
\[
\boxed{\sigma_g(P_h)=P_h,\quad
\sigma_g(P_v)=P_v,\quad
\sigma_g(P_d)=P_d.}
\]

Os três emparelhamentos são invariantes como conjuntos. A ação nos endpoints, isoladamente, não seleciona o tangle trivial complementar.

## 4. Comportamento das componentes do tangle complementar

A invariância do emparelhamento não significa que a involução aja da mesma maneira nos arcos.

- No tipo \(P_h\), cada arco liga dois endpoints trocados entre si. Em um modelo simétrico com eixo vertical, cada arco é preservado individualmente e intercepta o eixo em um ponto.
- Nos tipos \(P_v\) e \(P_d\), os dois arcos são trocados entre si. É possível posicioná-los simetricamente fora do eixo, de modo que o eixo não intercepte o tangle complementar.

Consequentemente, se a intenção é prolongar a strong inversion de modo que o eixo não ganhe novas interseções com o tangle complementar, \(P_h\) deve ser excluído. Restam \(P_v\) e \(P_d\).

Esse argumento é geométrico no modelo simétrico padrão dos arcos triviais. A isotopia relativa à fronteira que identifica cada modelo com o tangle complementar específico do fechamento \(S(5,2)\) ainda precisa ser escrita.

## 5. O que ainda separa \(P_v\) de \(P_d\)

Os emparelhamentos \(P_v\) e \(P_d\) são ambos preservados por \(\sigma_g\) e ambos permitem, em modelos simétricos, que o eixo evite os dois arcos complementares. Portanto, ambos passam pelo teste local de extensão.

Para selecionar o correto, precisamos da colagem marcada:
\[
\phi:\partial B\longrightarrow\partial B',
\]
incluindo:
- a identificação dos quatro endpoints;
- a identificação dos três arcos de separação da esfera de quatro furos;
- a convenção de inclinação/meridiano-longitude;
- a verificação de que o fechamento resultante é \(S(5,2)\), e não outro 2-bridge link.

Não é legítimo escolher \(P_v\) apenas por chamá-lo “fechamento vertical”, nem escolher \(P_d\) por uma convenção de desenho sem transportar o chart de fronteira da fonte.

## 6. Relação com a Etapa 164

A Etapa 164 isolou a condição de extensão ao tangle trivial complementar. A presente etapa calcula a permutação que faltava e reduz a ambiguidade de três emparelhamentos para dois candidatos compatíveis com eixo disjunto do tangle complementar.

O resultado ainda não identifica a involução \(g\) com \(H\) ou \(G=F^2H\) da triangulação m004. Também não determina qual dos pontos \(Q_0,Q_2,m_4,m_{11}\) corresponde a cada extremo global, nem o puncture especial \(*\) de KWZ.

## 7. Estado dos resultados

- **Calculado no chart quadrado:** \(\sigma_g=(NW\ NE)(SW\ SE)\).
- **Verificado:** os três emparelhamentos \(P_h,P_v,P_d\) são invariantes como conjuntos.
- **Excluído para eixo disjunto:** \(P_h\), pois seus arcos são preservados individualmente e cruzam o eixo no modelo simétrico.
- **Candidatos restantes:** \(P_v\) e \(P_d\), cujos arcos são trocados pela involução e podem ficar disjuntos do eixo.
- **Não determinado:** qual candidato produz, sob a colagem marcada de MSY, o fechamento \(S(5,2)\).
- **Não demonstrado:** a equivalência marcada com \(I_1(2;1)\), \(I_1(-2;-1)\), \(H\) ou \(G\).
- **Não calculado:** mapa de fronteira em coordenadas pillowcase, projeção completa de \(\theta\) e dados diagramáticos para \(\eta\).

## 8. Próxima etapa

A Etapa 166 deve recuperar a convenção exata de fechamento do tangle \(2/5\) na construção 2-bridge \(S(5,2)\) e escrever a colagem marcada nos quatro endpoints. O teste decisivo é determinar se o tangle complementar é \(P_v\) ou \(P_d\), mantendo o eixo disjunto dos seus fios. Em seguida, deve-se comparar a involução resultante com \(H\) e \(G\) em m004.

## 9. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, §2, Figura 2.1(b), Lema 2.4 e Figuras 2.4–2.5. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- P. R. Cromwell, *Knots and Links*, capítulo 8, “Rational Tangles”, para tangles marcados e convenções de endpoints.
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, 2018, §1.2.2, para \(4_1=S(5,2)\) e os modelos \(I_1\).
- Diário de pesquisa, Etapas 162–164.
