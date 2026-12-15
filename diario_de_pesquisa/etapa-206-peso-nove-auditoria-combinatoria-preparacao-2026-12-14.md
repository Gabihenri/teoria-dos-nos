# Etapa 206 — Peso nove: auditoria combinatória e preparação do completamento — 14/12/2026

## 1. Correção da dimensão de Witt

A fórmula correta para a dimensão da componente homogênea de grau \(n\) da álgebra de Lie livre de posto três é:
\[
\dim L_n(3)=\frac1n\sum_{d\mid n}\mu(d)3^{n/d}.
\]
Para \(n=9\), os divisores são \(1,3,9\), com \(\mu(1)=1\), \(\mu(3)=-1\), \(\mu(9)=0\). Portanto:
\[
\dim L_9(3)=\frac{3^9-3^3}{9}
=\frac{19683-27}{9}
=\boxed{2184}.
\]
A expressão \((3^9-3)/9\), que poderia ser sugerida por uma aplicação incorreta da fórmula de primo, não é válida para \(9\), pois \(9\) é composto. A enumeração direta de palavras de Lyndon confirma 2184.

## 2. Multiplicadores bilaterais

Os relatores \(f_i=E(R_i)-1\) começam no grau três. Para obter a componente de grau nove do ideal bilateral inicial, todos os multiplicadores \(u f_i v\) com \(|u|+|v|\leq6\) são necessários.

Para cada relator, o número de pares de palavras com comprimento total \(d\) é \((d+1)3^d\). Logo:
\[
\sum_{d=0}^{6}(d+1)3^d
=1+6+27+108+405+1458+5103
=\boxed{7108}.
\]
Para os três relatores:
\[
\boxed{3\cdot7108=21324}.
\]

## 3. Dimensões das coordenadas

As palavras de graus zero a oito totalizam:
\[
\sum_{d=0}^{8}3^d
=\boxed{9841}.
\]
A componente associativa homogênea de grau nove possui:
\[
3^9=\boxed{19683}
\]
coordenadas. A componente de Lie livre tem dimensão 2184.

## 4. Verificação computacional

O script \`scripts/borromean_g9_combinatorial_audit.py\`:
- calcula a função de Möbius para os divisores de nove;
- verifica a fórmula de Witt;
- enumera diretamente todas as palavras ternárias de comprimento nove;
- seleciona as palavras de Lyndon e confirma a contagem 2184;
- verifica os 7108 multiplicadores por relator, totalizando 21324;
- confirma as 9841 coordenadas inferiores e as 19683 coordenadas homogêneas.

A enumeração foi executada em Python e os resultados coincidem com as fórmulas exatas.

## 5. Estado da investigação

**Estabelecido nesta etapa:** dimensão de \(L_9(3)\), quantidade completa de multiplicadores bilaterais relevantes e dimensões dos blocos de coordenadas.

**Ainda não calculado:** posto das restrições inferiores, posto da matriz truncada, dimensão do ideal associativo inicial em grau nove, interseção com \(L_9(3)\), levantamentos no fecho normal, forma de Smith e estrutura integral de \(G_9/G_{10}\).

Não se declara nesta etapa qualquer posto para \(G_9/G_{10}\), nem ausência de torção.

## 6. Próxima etapa

Etapa 207 — implementar o completamento esparso exato em peso nove. A matriz terá 21324 colunas e 29524 linhas após empilhar as coordenadas inferiores e homogêneas. A implementação deve usar estruturas esparsas, aritmética exata e verificações independentes antes de qualquer conclusão sobre a camada.
