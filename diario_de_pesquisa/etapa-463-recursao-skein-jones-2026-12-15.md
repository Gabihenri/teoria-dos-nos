# Etapa 463 — avaliação recursiva do Jones por suavizações — 15/12/2026

## 1. Escopo e escolha metodológica

A Etapa 462 estabeleceu a relação de skein entre \(L_+\), \(L_-\) e \(L_0\). Para transformar essa identidade em um algoritmo geral de resolução por skein seria necessário representar diagramas planares, realizar suavizações, acompanhar componentes e escolher uma ordem de cruzamentos de forma consistente.

O motor existente representa fechos de tranças. Não contém ainda um tipo de dado para diagramas planares arbitrários. Portanto, nesta etapa implementamos uma versão recursiva rigorosa da expansão do colchete de Kauffman para fechos de tranças. Ela é uma árvore de suavizações de estados, e não deve ser confundida com um resolvedor universal de triplas de skein.

## 2. Recorrência

Para uma palavra de trança com \(m\) cruzamentos, em cada cruzamento \(j\) escolhemos uma das duas suavizações \(I\) ou \(E\). Os pesos são:
\[
c_j(I)=\begin{cases}A&\epsilon_j=+1\\A^{-1}&\epsilon_j=-1,\end{cases}
\qquad
c_j(E)=\begin{cases}A^{-1}&\epsilon_j=+1\\A&\epsilon_j=-1.\end{cases}
\]
A função recursiva satisfaz:
\[
F(j,s_1,\ldots,s_j)=
c_{j+1}(I)F(j+1,s_1,\ldots,s_j,I)
+c_{j+1}(E)F(j+1,s_1,\ldots,s_j,E).
\]
Quando todos os cruzamentos foram processados, fechamos os fios, contamos \(k(s)\) componentes circulares e atribuímos:
\[
F(m,s)=\delta^{k(s)-1},\qquad \delta=-A^2-A^{-2}.
\]
A soma de todos os ramos é exatamente o colchete:
\[
\langle\widehat\beta\rangle=\sum_s
\left(\prod_{j=1}^m c_j(s_j)\right)\delta^{k(s)-1}.
\]

## 3. Terminação e custo

A medida de terminação é o número de cruzamentos ainda não processados:
\[
\mu=m-j.
\]
Cada chamada recursiva consome exatamente um cruzamento, portanto \(\mu\) diminui estritamente até zero. Não há ciclos recursivos.

Para uma palavra com \(m\) cruzamentos:
- folhas: \(2^m\);
- nós internos: \(2^m-1\);
- custo por folha: cálculo das componentes por union-find, polinomial no tamanho do diagrama.

Logo, a expansão direta permanece exponencial. A recursão não melhora o pior caso em relação à enumeração iterativa; sua vantagem aqui é tornar explícita a árvore de resolução e a prova de terminação.

## 4. Comparação exata com a Etapa 460

O novo programa compara, por simplificação simbólica exata, o resultado recursivo com a soma iterativa da Etapa 460 para:
- todas as palavras de duas tranças com até 5 cruzamentos;
- todas as palavras de três tranças com até 3 cruzamentos.

Total: 148 apresentações comparadas, além de quatro exemplos conhecidos:
\[
V_{\bigcirc}=1,
\quad V_{H^+}=-q^{1/2}-q^{5/2},
\]
\[
V_{3_1^+}=q+q^3-q^4,
\quad V_{3_1^-}=q^{-1}+q^{-3}-q^{-4}.
\]
Cada comparação exige que a diferença dos polinômios seja identicamente zero em \(\mathbb Z[A,A^{-1}]\).

## 5. Interpretação e limites

A equivalência entre os algoritmos decorre da mesma soma finita de estados: a versão recursiva apenas percorre a árvore em profundidade, enquanto a versão iterativa percorre o produto cartesiano de escolhas. Assim, os testes são uma validação independente da ordem de enumeração, mas não constituem prova de uma nova fórmula para o Jones.

O algoritmo não escolhe cruzamentos para aplicar diretamente a relação \(L_+,L_-,L_0\) em diagramas arbitrários. Para isso, será necessário implementar:
1. diagramas planares como grafos/quartetos com ordem cíclica;
2. sinais e orientações locais;
3. operações de troca e suavização;
4. detecção/canonicalização de componentes;
5. uma estratégia de redução e cache de subproblemas.

A literatura já contém algoritmos de cálculo por diagramas, tranças, colchete e relações de skein. Esta etapa é uma implementação didática/reprodutível, sem alegação de novidade.

## 6. Referências

- Louis H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Graduate Texts in Mathematics 175, Springer (1997).
- Joan S. Birman, *Braids, Links, and Mapping Class Groups*, Annals of Mathematics Studies 82, Princeton University Press (1974).

## 7. Próxima etapa — 464

Investigar uma representação canônica compacta dos estados suavizados e introduzir memoização/agrupamento por conectividade parcial. Medir se a fusão de estados equivalentes reduz trabalho em exemplos de tranças maiores, sem afirmar redução assintótica antes de evidência e análise.

## Arquivos

- Verificador: \`scripts/borromean_stage463_recursive_jones.py\`
- Certificado: \`certificados/borromean_stage463_recursive_jones.json\`
- Workflow: \`.github/workflows/borromean-stage463.yml\`

**Status:** homologada; 148 comparações exatas recursivo/iterativo, 4 exemplos conhecidos e CI concluído com sucesso (run 49542078096).
