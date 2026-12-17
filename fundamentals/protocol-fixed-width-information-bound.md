# Protocolo — limite inferior de bits para codificação injetiva finita

## Teorema de cardinalidade
Seja \(S\) um conjunto finito com \(|S|=N\ge1\). Qualquer codificação injetiva de \(S\) em palavras binárias de comprimento fixo \(L\) exige
\[
2^L\ge N,\qquad L\ge\lceil\log_2N\rceil.
\]
A prova é o princípio da casa dos pombos: existem exatamente \(2^L\) palavras binárias de comprimento \(L\).

## Optimalidade para a caixa limitada
Para a caixa \(D=\prod_i\{0,\ldots,M_i\}\), a cardinalidade é \(N=\prod_i(M_i+1)\). A codificação mista da AH.496 assume todos os inteiros de 0 a N−1. Portanto, armazenando o inteiro em largura fixa \(L=\lceil\log_2N\rceil\) bits, ela atinge o limite inferior e é ótima entre códigos binários injetivos de comprimento fixo.

## Distinções necessárias
- O resultado é sobre comprimento fixo e cardinalidade do domínio.
- Não prova que a representação textual JSON/CSV seja menor.
- Não prova optimalidade entre códigos variáveis, códigos prefix-free com distribuição probabilística, ou formatos que exploram estrutura externa.
- Para uma distribuição de probabilidade, limites de entropia e comprimento médio exigem hipóteses adicionais; não são inferidos deste teorema.
- Se o domínio real for subconjunto esparso de uma caixa, a cardinalidade do subconjunto pode dar limite inferior melhor, mas uma enumeração/rank reversível pode exigir tabela ou algoritmo adicional.

## Escopo científico
É um resultado de teoria da informação combinatória aplicado a vetores inteiros finitos. Não constitui invariante topológico de nós ou links e não demonstra que as estatísticas combinatórias do projeto tenham dependências compressíveis.
