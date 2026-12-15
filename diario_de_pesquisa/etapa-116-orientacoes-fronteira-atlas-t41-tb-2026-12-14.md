# Etapa 116 — Auditoria das orientações na fronteira de T41 e Tb — 14/12/2026

## 1. Objetivo

Recuperar as orientações dos quatro extremos do retângulo de apresentação de Morse para as duas palavras do atlas kht++, sem confundir essas setas com a marcação do puncture especial da Conway sphere.

Código auditado: repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

## 2. Regras efetivas do construtor

Em \`sources/modules/Tangles.cpp\`, o construtor \`Tangle(input, top_orient, auto_correct)\` propaga o vetor de orientações ao longo das slices:
- \`x_i\` e \`y_i\): trocam as duas entradas de orientação adjacentes;
- \`u_i\): só remove as duas entradas se forem opostas; caso contrário, lança erro ou tenta correção automática;
- \`l_i\): insere o par \((0,1)\);
- \`r_i\): insere o par \((1,0)\).

O método \`top_orient()\` devolve o primeiro corte; \`bot_orient()\`, o último. A convenção documentada em \`docs/Input.md\` é \(1=\) seta para cima e \(0=\) seta para baixo.

## 3. Entradas reproduzidas

### \(T_{4_1}\)

Palavra:
\[
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
\]
Orientação superior fornecida ao atlas: \((1,0)\).

Propagação final:
\[
(1,0)\xrightarrow{r1}(1,1,0,0)
\xrightarrow{l4}(1,1,0,0,0,1)
\xrightarrow{u1}(1,0,0,1)
\xrightarrow{u0}(0,1).
\]
Os cruzamentos \(x/y\) permutam entradas adjacentes; os cups efetivamente encontrados removem pares opostos.

Resultado:
\[
\operatorname{top}(T_{4_1})=(1,0),\qquad
\operatorname{bot}(T_{4_1})=(0,1).
\]

### \(T_b\)

Palavra:
\[
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
\]
Orientação superior fornecida ao atlas: \((1,1)\).

A propagação completa produz:
\[
\operatorname{top}(T_b)=(1,1),\qquad
\operatorname{bot}(T_b)=(1,1).
\]
Os três cups da palavra removem, respectivamente, pares opostos:
- \(u_1\): \((1,0)\);
- \(u_4\): \((0,1)\);
- \(u_2\): \((0,1)\).

## 4. Comparação

| Dado | \(T_{4_1}\) | \(T_b\) |
|---|---|---|
| orientação superior | \((1,0)\) | \((1,1)\) |
| orientação inferior | \((0,1)\) | \((1,1)\) |
| cups explícitos | 2 | 3 |
| validade de todos os cups | sim | sim |

As orientações superiores e inferiores não coincidem entre as duas apresentações.

## 5. Consequências e limites

1. A orientação do atlas é parte dos dados combinatórios da apresentação, não um adorno gráfico.
2. Uma comparação de fronteiras que use apenas os quatro rótulos de posição e ignore as setas perde informação.
3. A diferença entre os vetores não identifica automaticamente uma rotação, reflexão, strong inversion ou troca do extremo distinguido.
4. As entradas \(0,1\) são orientações de fios no retângulo do código. Ainda não há uma identificação demonstrada entre esses fios e os quatro punctures da Conway sphere.
5. Para reconstruir a aplicação de fronteira da soma de §7.8, será necessário especificar uma bijeção dos quatro extremos, sua orientação e o transporte do puncture especial e dos arcos parametrizadores.

## 6. Classificação

- **Verificado no código:** regras de propagação, convenções \(0/1\), vetores superior e inferior.
- **Reproduzido independentemente:** orientações finais das duas palavras.
- **Não determinado:** identificação com punctures, rotação espacial de \(\pi/2\), classe em \(\operatorname{Mod}(S^2_{4,*})\) e matriz de slopes.
- **Sem alegação de novidade.**

## 7. Referências

- \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.
- \`docs/Input.md\`: convenção de orientação.
- \`sources/modules/Tangles.cpp\`: construtor \`Tangle\`, \`top_orient()\`, \`bot_orient()\` e validação de cups.
- KWZ24, §7.8: decomposição de \(T_b\) como soma de dois tangles \(T_{4_1}\), um rotacionado por \(\pi/2\). O texto não fornece a identificação detalhada de fronteira que esta investigação busca reconstruir.
