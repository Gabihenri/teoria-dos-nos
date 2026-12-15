# Etapa 112 — Auditoria e correção do rastreador de \(T_b\) — 14/12/2026

## 1. Motivo da auditoria

A tabela de estados intermediários de \(T_b\) na Etapa 111 não era consistente com a atualização de cortes implementada em kht++. Reexecutei as palavras com uma rotina independente que aplica literalmente as regras do construtor \`Tangle\`:
- \(x_i,y_i\): troca as posições \(i\) e \(i+1\);
- \(l_i\): insere orientações \((0,1)\);
- \(r_i\): insere orientações \((1,0)\);
- \(u_i\): remove posições \(i,i+1\) somente se suas orientações forem diferentes.

O identificador simbólico de cada fio acompanha a mesma troca/inserção/remoção.

## 2. Resultado corrigido para \(T_{4_1}\)

Entrada:
\[
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0,
\qquad \text{top}=(1,0).
\]

| Cup | Par removido | Verificação |
|---|---|---|
| \(u_1\) | \(T_0:1,\ R_{0b}:0\) | válida |
| \(u_0\) | \(R_{0a}:1,\ T_1:0\) | válida |

Corte final:
\[
(L_{1a}:0,L_{1b}:1).
\]

## 3. Resultado corrigido para \(T_b\)

Entrada:
\[
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2,
\qquad \text{top}=(1,1).
\]

| Cup | Par removido | Verificação |
|---|---|---|
| \(u_1\) | \(L_{0a}:0,\ T_0:1\) | válida |
| \(u_4\) | \(R_{1b}:0,\ T_1:1\) | válida |
| \(u_2\) | \(L_{2a}:0,\ R_{1a}:1\) | válida |

Corte final:
\[
(L_{0b}:1,L_{2b}:1).
\]

## 4. Auditoria da conclusão

- \(T_{4_1}\) tem dois cups e termina com dois extremos.
- \(T_b\) tem três cups e termina com dois extremos.
- Todos os cups removem fios com orientações opostas.
- A largura final 2, anunciada na Etapa 111, permanece correta.
- Os estados intermediários incorretos da tabela anterior de \(T_b\) ficam formalmente substituídos por esta etapa e pela errata acrescentada ao arquivo da Etapa 111.

## 5. Limite topológico

O rastreamento calcula a evolução dos fios na apresentação de Morse. Ele não determina automaticamente:
- quais dois extremos superiores/inferiores compõem os quatro pontos da esfera de Conway;
- a identificação marcada da fronteira;
- a posição do puncture especial;
- os dois arcos parametrizadores;
- a classe de mapeamento ou a matriz de slopes da rotação de §7.8.

Portanto, esta etapa corrige a base computacional, mas não reivindica ter reconstruído a marcação da fronteira.

## 6. Classificação

- **Confirmado pelo código-fonte:** regras de atualização de orientação e largura dos cortes.
- **Recalculado:** pares removidos nos cups para as palavras de \(T_{4_1}\) e \(T_b\).
- **Corrigido:** tabela intermediária de \(T_b\) da Etapa 111.
- **Não determinado:** correspondência entre fios da apresentação de Morse e punctures/arcos da Conway sphere.
- **Sem alegação de novidade.**

## 7. Referências

- kht++, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`, \`sources/modules/Tangles.cpp\`.
- kht++, mesmo commit, \`sources/headers/Tangles.h\`.
- Etapa 111 e errata incorporada ao seu arquivo.
