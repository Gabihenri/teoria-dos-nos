# Etapa 460 — soma de estados do colchete para fechos de tranças — 15/12/2026

## 1. Objetivo e escopo

A etapa anterior calculou o Jones do trevo em Temperley–Lieb. Agora construímos uma implementação de soma de estados para uma classe explícita de diagramas: fechos de tranças orientadas.

A entrada é uma trança de \(n\) fios dada por uma palavra
\[
\beta=\sigma_{i_1}^{\epsilon_1}\sigma_{i_2}^{\epsilon_2}\cdots
\sigma_{i_m}^{\epsilon_m},\qquad \epsilon_j\in\{+1,-1\},
\]
com fecho padrão. O índice \(i_j\) é zero-based no programa.

Não afirmamos ainda suportar diagramas planares arbitrários. A representação por tranças é útil para muitos exemplos, mas a conversão de um diagrama geral para uma trança envolve o teorema de Alexander e escolhas de orientação.

## 2. Soma sobre estados

Em cada cruzamento há duas resoluções. Para um cruzamento positivo, os coeficientes são \(A\) e \(A^{-1}\); para um negativo, \(A^{-1}\) e \(A\), segundo a convenção da Etapa 459.

Um estado \(s\) escolhe uma resolução em cada um dos \(m\) cruzamentos. Denotando por \(a(s)\) o expoente líquido de \(A\) e por \(|s|\) o número de círculos após fechar a trança:
\[
\boxed{\langle\widehat\beta\rangle
=\sum_{s\in\{0,1\}^m} A^{a(s)}\delta^{|s|-1}},
\qquad \delta=-A^2-A^{-2}.
\]
O fator \(\delta^{|s|-1}\) decorre de \(\langle\bigcirc\rangle=1\) e da regra para adicionar círculos separados.

## 3. Contagem das componentes por union-find

O programa cria uma camada de \(n\) vértices antes e depois de cada cruzamento. Em cada etapa:
- fios que não participam do cruzamento são ligados verticalmente;
- resolução identidade liga cada posição superior à posição inferior correspondente;
- resolução \(e_i\) liga os dois pontos superiores entre si e os dois inferiores entre si.

No fim, o fecho da trança identifica os pontos inferiores aos superiores de mesma posição. Cada componente conexa do grafo resultante corresponde a um círculo do estado.

O algoritmo usa union-find com compressão de caminho e união por rank. Para \(m\) cruzamentos enumera \(2^m\) estados. O custo é exponencial, como esperado para uma implementação direta da soma de estados.

## 4. Normalização e exemplos

O writhe da palavra orientada é
\[
w(\beta)=\sum_{j=1}^{m}\epsilon_j.
\]
O Jones é obtido por
\[
V_{\widehat\beta}(q)
=(-A^3)^{-w(\beta)}
\langle\widehat\beta\rangle\big|_{q=A^{-4}}.
\]

Exemplos incluídos no verificador:
- Nó trivial: fecho da trança identidade de um fio, \(V(q)=1\).
- Hopf positivo: fecho de \(\sigma_1^2\).
- Trevo positivo: fecho de \(\sigma_1^3\), reproduzindo \(q+q^3-q^4\).
- Trevo espelhado: fecho de \(\sigma_1^{-3}\), reproduzindo \(q^{-1}+q^{-3}-q^{-4}\).

## 5. Verificação

O script executa sete testes exatos:
1. colchete do nó trivial;
2. Jones do nó trivial;
3. colchete do Hopf positivo;
4. reprodução do colchete do trevo;
5. Jones do trevo positivo;
6. Jones do trevo espelhado;
7. relação de espelhamento \(V_{\bar K}(q)=V_K(q^{-1})\).

A implementação permite comparar duas rotas: cálculo algébrico em Temperley–Lieb e soma explícita de estados.

## 6. Auditoria conceitual e referências

A soma de estados do colchete de Kauffman e a normalização pelo writhe são construções clássicas:
- Louis H. Kauffman, *State Models and the Jones Polynomial*, Topology 26 (1987), 395–407.
- Louis H. Kauffman, *An invariant of regular isotopy*, Transactions of the American Mathematical Society 318 (1990), 417–471.
- Joan S. Birman, *Braids, Links, and Mapping Class Groups*, Annals of Mathematics Studies 82, Princeton University Press (1974).

A etapa implementa uma forma finita e verificável da soma de estados para fechos de tranças. Não é um novo invariante, não prova o teorema de Alexander e não substitui a demonstração matemática da invariância de Jones.

## 7. Limitações e próxima etapa

- Entrada limitada a fechos de tranças, não diagramas planares arbitrários.
- Complexidade exponencial \(O(2^m\operatorname{poly}(n,m))\).
- Não há minimização de trança nem busca de apresentação.
- O writhe depende da palavra orientada fornecida.

Etapa 461 — auditar invariância de fechos de tranças sob comutação de geradores distantes, relação de Yang–Baxter, conjugação cíclica e estabilização de Markov, incluindo a compensação pela normalização.

## Arquivos

- Verificador: \`scripts/borromean_stage460_jones_state_sum.py\`
- Certificado: \`certificados/borromean_stage460_jones_state_sum.json\`
- Workflow: \`.github/workflows/borromean-stage460.yml\`

**Status:** aguardando CI.
