# Etapa 115 — Pareamentos finais das resoluções de \(T_{4_1}\) e \(T_b\) — 14/12/2026

## 1. Objetivo

Propagar os pareamentos dos extremos em todas as escolhas de resolução dos cruzamentos nas palavras do atlas kht++, usando as regras confirmadas nas Etapas 113–114. Esta é uma reprodução combinatória independente da camada de objetos crossingless, não uma execução integral do complexo com cancelamentos.

Commit de referência do kht++: \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

## 2. Convenção

O objeto inicial de \(n=2\) fios é \`CobObj(2)\), com pareamento:
\[
(0,3),\quad(1,2).
\]
Pela documentação de \`TE\`, a ordem é:
\[
0=\text{superior esquerdo},\quad
1=\text{superior direito},\quad
2=\text{inferior esquerdo},\quad
3=\text{inferior direito}.
\]
A ordem cíclica na borda do retângulo é, portanto, \(0,1,3,2\), se percorrida pelo topo da esquerda para a direita e depois pela borda inferior da direita para a esquerda.

Para cada cruzamento, propaguei os dois objetos: o pareamento original e o obtido por \`AddCup(i)\) seguido de \`AddCap(i)\). Caps e cups explícitos da palavra foram aplicados diretamente. O índice global é \(i+\mathrm{top}\), com \(\mathrm{top}=2\), como em \`Tangle::CobComplex\`.

## 3. Palavras e número de escolhas

### \(T_{4_1}\)

\[
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
\]
- 9 cruzamentos;
- \(2^9=512\) caminhos brutos de escolha de resolução;
- dois pareamentos finais distintos.

### \(T_b\)

\[
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
\]
- 18 cruzamentos;
- \(2^{18}=262\,144\) caminhos brutos de escolha de resolução;
- dois pareamentos finais distintos.

Os números \(2^9\) e \(2^{18}\) contam caminhos de escolhas de resolução antes de identificar estados que produzem o mesmo pareamento. Não são números de geradores do complexo reduzido: o kht++ também aplica delooping de componentes fechadas, mapas de cobordismo e cancelamentos.

## 4. Pareamentos finais

Em ambos os tangles, o conjunto de pareamentos finais encontrados é:
\[
P_0=\{(0,1),(2,3)\},
\qquad
P_\infty=\{(0,3),(1,2)\}.
\]

Interpretação no retângulo:
- \(P_0\): conecta os dois extremos superiores entre si e os dois inferiores entre si;
- \(P_\infty\): conecta cada extremo superior ao extremo inferior oposto na ordenação esquerda-direita, isto é, os fios verticais do pareamento identidade.

Não apareceu o terceiro pareamento abstrato \(\{(0,2),(1,3)\}\), que cruzaria no disco com a ordem cíclica \(0,1,3,2\). Isso é consistente com a planaridade das resoluções crossingless.

## 5. O que o resultado permite concluir

1. As palavras do atlas, sob a convenção de objetos bilaterais do kht++, levam a dois tipos de conectividade crossingless nos quatro extremos externos.
2. Os dois tipos são os mesmos para \(T_{4_1}\) e \(T_b\).
3. O resultado é uma informação de conectividade das resoluções, não a conectividade do tangle original com seus cruzamentos.
4. A igualdade dos conjuntos de pareamentos finais não identifica uma equivalência entre os tangles e não determina a soma de tangles de §7.8.

## 6. Limites e cautelas

- Os índices \(0,1,2,3\) são os extremos do retângulo de apresentação de Morse. A correspondência com os quatro punctures da Conway sphere ainda requer uma identificação topológica explícita.
- O puncture especial e os dois arcos parametrizadores de \(S^2_{4,*}\) não são codificados por esses pareamentos.
- A contagem de caminhos brutos não é a dimensão do complexo após delooping e cancelamento.
- A enumeração não identifica a rotação espacial de \(\pi/2\), nem sua classe em \(\operatorname{Mod}(S^2_{4,*})\).
- Não se infere matriz de slopes a partir do fato de os pareamentos coincidirem.

## 7. Classificação

- **Reproduzido combinatoriamente:** os dois pareamentos finais distintos para cada palavra.
- **Confirmado pelo código:** convenção dos extremos, pareamento inicial e operação cup-cap por cruzamento.
- **Compatível com planaridade:** ausência do pareamento que cruza no disco.
- **Não determinado:** marcação da Conway sphere, puncture especial, arcos parametrizadores e matriz da rotação.
- **Sem alegação de novidade.**

## 8. Referências de código

Repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`:
- \`sources/headers/Cob.h\`: enumeração dos extremos e \`Arcs\`.
- \`sources/modules/Cob.cpp\`: construtor \`Arcs(TE size)\`, \`addCap\), \`addCup\), \`CobObj::arcs()\`.
- \`sources/modules/Complex.cpp\`: \`AddCrossing\), que combina o objeto original e o objeto cup-cap.
- \`sources/modules/Tangles.cpp\`: \`Tangle::CobComplex\), índices \(i+\mathrm{top}\) e sequência dos slices.
