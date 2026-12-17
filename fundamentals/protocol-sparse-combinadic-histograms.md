# Protocolo — ranking combinádico de histogramas esparsos

## Modelo
Considere um universo ordenado conhecido de \(K\) posições. Um histograma esparso é um conjunto de \(s\) posições distintas, cada uma com multiplicidade inteira positiva, e multiplicidade total conhecida \(T\ge s\).

O esquema pressupõe que \(K\), \(s\), \(T\), a ordem do universo e a convenção de ordenação sejam metadados compartilhados ou contabilizados separadamente.

## Codificação do suporte
Ordene as posições ocupadas como \(0\le a_1<\cdots<a_s<K\). Use o ranking combinádico colexicográfico
\[
R_S=\sum_{i=1}^{s}\binom{a_i}{i}.
\]
Esse ranking é uma bijeção entre subconjuntos de tamanho \(s\) de \(\{0,\ldots,K-1\}\) e os inteiros de \(0\) a \(\binom Ks-1\).

## Codificação das multiplicidades
Sejam \(m_1,\ldots,m_s\ge1\) e \(\sum_i m_i=T\). Defina separadores
\[
b_j=(m_1+\cdots+m_j)-1,\quad j=1,\ldots,s-1.
\]
Então \(0\le b_1<\cdots<b_{s-1}<T-1\). O ranking combinádico desses separadores é uma bijeção entre composições positivas de \(T\) em \(s\) partes e os inteiros de \(0\) a \(\binom{T-1}{s-1}-1\).

## Teorema de reversibilidade e limite
O par \((R_S,R_M)\) recupera exatamente o suporte e a sequência ordenada de multiplicidades. Com \(K,s,T\) conhecidos, o número de histogramas possíveis é
\[
\binom Ks\binom{T-1}{s-1}.
\]
Logo, a representação em dois inteiros de largura fixa requer
\[
L=\lceil\log_2\binom Ks\rceil+
\lceil\log_2\binom{T-1}{s-1}\rceil
\]
bits e atinge o limite de largura fixa por componente. Uma representação conjunta em um inteiro pode atingir o teto do logaritmo do produto, mas isso não é necessário para a decodificação em duas partes.

## Condições e limites
- O universo, sua ordenação, \(K\), \(s\) e \(T\) precisam ser conhecidos pelo decodificador ou incluídos no custo total.
- A codificação não é automaticamente menor que JSON, CSV, gzip ou radix; isso depende dos valores, metadados e overhead do formato.
- A demonstração é combinatória geral. A aplicação ao censo de trocas da pesquisa requer extrair e auditar os histogramas reais por classe.
- Não é invariante topológico de nós ou links: codifica histogramas auxiliares de dados discretos.
