# Transcrição auditada do complexo de \(T_a\) — 14/12/2026

**Fonte primária inspecionada em alta resolução:** Lewark–Zibrowius, *J. reine angew. Math.* 816 (2024), p. 270, equação (5.1) e Exemplo 5.1; p. 271, Figura 12 e Exemplo 5.3.

## 1. Graduação da álgebra

A página 270 imprime
\[
q(D_\bullet)=q(D_\circ)=-2,
\qquad
q(S_\bullet)=q(S_\circ)=-1.
\]
A graduação homológica \(h\) é zero nos elementos de \(\mathcal B\). Para cada seta \(x\xrightarrow{a}y\) no diferencial:
\[
q(y)+q(a)-q(x)=0,
\qquad h(y)-h(x)=1.
\]
Os sinais negativos são confirmados visualmente. A afirmação intermediária de que deveriam ser positivos foi equivocada e está retificada.

## 2. Nove geradores do Exemplo 5.1

Na ordem espacial em que aparecem na expressão impressa:

| posição | \((q,h)\) | tipo |
|---:|---:|:---:|
| 1 | \((-2,-2)\) | \(\circ\) |
| 2 | \((-1,-1)\) | \(\circ\) |
| 3 | \((1,0)\) | \(\bullet\) |
| 4 | \((3,1)\) | \(\bullet\) |
| 5 | \((5,2)\) | \(\bullet\) |
| 6 | \((6,3)\) | \(\circ\) |
| 7 | \((4,2)\) | \(\circ\) |
| 8 | \((3,1)\) | \(\bullet\) |
| 9 | \((1,0)\) | \(\bullet\) |

A contagem é, portanto, cinco geradores \(\bullet\) e quatro geradores \(\circ\) **na transcrição da fórmula?** Não: esta contagem não coincide com o Exemplo 5.3, que afirma três interseções no arco esquerdo e seis no arco superior. A inspeção da imagem mostra que os símbolos dos geradores na fórmula devem ser lidos com a figura do quiver e com o texto do Exemplo 5.3; a presente tabela de tipos não é adotada como dado confirmado até conciliação tipográfica. Os nove pares de graduações, contudo, são legíveis.

## 3. Grafo orientado do diferencial

A expressão do Exemplo 5.1 tem oito rótulos, na ordem espacial:
\[
S,\ D,\ S^2,\ D,\ S,\ D,\ S,\ D.
\]
A direção das setas pode ser conferida sem depender da aparência do glifo: impondo simultaneamente
\[
q(y)+q(a)-q(x)=0,\qquad h(y)-h(x)=1,
\]
obtemos a orientação compatível com os graus:

\[
g_1\xrightarrow{S}g_2
\xrightarrow{D}g_3
\xrightarrow{S^2}g_4
\xrightarrow{D}g_5
\xrightarrow{S}g_6,
\qquad
g_9\xrightarrow{D}g_8\xrightarrow{S}g_7\xrightarrow{D}g_6.
\]

Aqui \(g_i\) é o gerador na posição espacial \(i\) da tabela de pares \((q,h)\). A orientação dos últimos quatro diferenciais forma um ramo dirigido para \(g_6\). A verificação usa \(q(S^2)=-2\) e \(q(D)=-2\).

**Atenção:** a tipagem \(\bullet/\circ\) por posição não está certificada nesta versão; ela deve ser lida na figura original em alta resolução e confrontada com o dado textual \(3+6\) do Exemplo 5.3. Não use a tabela de tipos provisória como fato.

## 4. Contagem geométrica e correspondência

O Exemplo 5.3 declara explicitamente que a curva azul \(\mathrm{BN}^{a}(T_a)\) intersecta o arco esquerdo da parametrização três vezes e o arco superior seis vezes. Assim, o complexo geométrico tem três objetos do tipo associado ao arco esquerdo e seis do tipo associado ao arco superior, totalizando nove.

A Figura 12(c) representa a curva azul e a curva vermelha durante a tradução geométrica. A imagem mostra interseções marcadas e a cadeia de objetos/setas em construção, mas a ordem exata dos nove tipos ainda precisa ser transcrita com uma ampliação dedicada, sem inferência por OCR.

## 5. Próximo cálculo

A etapa seguinte é fixar uma convenção de orientação para percorrer a curva azul, numerar os nove encontros com os arcos cinzentos, e associar a cada subarco:
1. ponto inicial e ponto final;
2. tipo dos objetos extremos;
3. caminho no quiver embutido;
4. rótulo \(b_\alpha\);
5. direção, verificada pelas graduações.

Só depois comparar a reconstrução com o complexo algébrico. Não identificar \(D,S\) com meridianos de \(\pi_1\).

## Referência

L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061, pp. 270–271, (5.1), Exemplos 5.1 e 5.3, Figura 12.
