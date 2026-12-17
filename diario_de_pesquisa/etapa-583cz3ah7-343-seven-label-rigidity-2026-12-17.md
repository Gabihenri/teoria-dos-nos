# Etapa 583-CZ.3-AH.7.343 — rigidez da configuração de sete rótulos no cubo tridimensional

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.327, AH.7.331–333 e AH.7.342.

## 1. Pergunta

A realização dos sete rótulos não vazios impõe uma estrutura única ao modelo de incidência por três geradores bloqueadores?

## 2. Modelo formal

Considere os oito vértices \(K\in Q_3=\{0,1\}^3\). Um conjunto de sete vértices essenciais é \(E=Q_3\setminus\{m\}\), para algum vértice omitido \(m\).

Para cada um dos três elementos residuais \(x_1,x_2,x_3\), seja \(D_r\subseteq\{1,2,3\}\) seu conjunto bloqueador, não vazio. Codificamos \(D_r\) por máscara \(d_r\in\{1,\ldots,7\}\). O rótulo no vértice K é:
\[
R(K)=\{x_r:K\cap D_r=\varnothing\}.
\]
Em máscaras:
\[
\operatorname{label}(K;d_1,d_2,d_3)
=\sum_{r=1}^{3}2^{r-1}\,\mathbf1[K\mathbin{\&}d_r=0].
\]

## 3. Teorema de rigidez (escopo do modelo)

Se E contém sete dos oito vértices e os sete rótulos associados são distintos e não vazios, então, a menos de permutação das três coordenadas:

1. o vértice omitido é \(111\);
2. os três bloqueadores são unitários e distintos:
   \[
   D_1=\{1\},\quad D_2=\{2\},\quad D_3=\{3\};
   \]
3. a aplicação de rótulos é a complementaridade:
   \[
   R(K)=\{x_r:r\notin K\};
   \]
4. o grafo essencial é o cubo \(Q_3\) privado do vértice \(111\), com sete vértices e nove arestas.

## 4. Demonstração por classificação exaustiva finita

Há oito escolhas para o vértice omitido e \(7^3=343\) famílias ordenadas de bloqueadores não vazios. Logo são 2744 configurações.

A enumeração exata encontrou somente seis configurações com sete rótulos distintos e todos não vazios. São as seis permutações de:
\[
(D_1,D_2,D_3)=(\{1\},\{2\},\{3\}),
\]
e todas omitem \(m=111\).

No caso canônico, \(R(K)=\{x_r:r\notin K\}\). Como \(K\neq111\), cada rótulo é não vazio; e a complementaridade é bijetiva entre os sete vértices restantes e os sete subconjuntos não vazios.

A classificação foi obtida por enumeração integral das 2744 configurações e está reproduzida no verificador. Isso constitui uma prova finita verificável do enunciado dentro do modelo formalizado, não uma prova por CI de uma afirmação geométrica mais ampla.

## 5. Estrutura do grafo essencial

O grafo induzido em \(Q_3\setminus\{111\}\) tem nove arestas e sequência de graus:
\[
(2,2,2,3,3,3,3).
\]
Ele é conexo. A testemunha AH.7.335 realiza exatamente essa estrutura após identificação dos vértices essenciais com os sete subconjuntos não vazios.

## 6. Consequência para a pesquisa

Sete rótulos não aparecem por uma incidência arbitrária: no modelo tridimensional, exigem três bloqueadores independentes, um para cada coordenada, e a exclusão do vértice superior \(111\). Isso explica a rigidez observada na AH.7.333 e a estrutura da testemunha AH.7.335.

A hipótese de sete rótulos, portanto, força uma estrutura combinatória altamente específica. Uma eventual obstrução geométrica deverá impedir essa estrutura de cubo perfurado ou impedir que seus bloqueadores unitários sejam realizados por geradores admissíveis.

## 7. Limites

- A classificação assume três coordenadas, três elementos residuais, bloqueadores não vazios e exatamente sete dos oito vértices do cubo.
- Não classifica famílias com mais coordenadas, múltiplos elementos com mesmo padrão, nem grafos de coberturas que não sejam subgrafos do cubo booleano.
- Não prova que a estrutura seja impossível em geometria; AH.7.335 mostra que a realização combinatória é possível.

## 8. Arquivos

- \`scripts/verify_stage583cz3ah7_343_seven_label_rigidity.py\`
- \`scripts/tests/test_stage583cz3ah7_343_seven_label_rigidity.py\`
- \`.github/workflows/verify-stage583cz3ah7-343.yml\`


## 9. Auditoria da primeira execução CI e correção

A primeira execução [50039727874](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50039727874) falhou no verificador, antes dos testes. A classificação das 2744 configurações e a rigidez dos bloqueadores passaram; o erro estava apenas na sequência de graus registrada para \(Q_3\setminus\{111\}\). A sequência correta é:
\[
(2,2,2,3,3,3,3),
\]
não \((2,2,2,2,2,3,3)\). O grafo tem nove arestas: quatro vértices de grau 3 e três de grau 2. O script, os testes e este diário foram corrigidos; a CI seguinte deverá validar a versão corrigida.


## 10. Segunda auditoria CI: ajuste do teste

Na execução corrigida [50039809371](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50039809371), o verificador matemático passou. O teste falhou por comparar uma lista de tuplas retornada pelo classificador com uma lista de listas no valor esperado. A expectativa foi corrigida para preservar o tipo retornado; não houve alteração no teorema nem no algoritmo de classificação. A CI seguinte deve confirmar a homologação.
