# Etapa 583-CZ.3-AH.7.320 — limite de cardinalidade dos rótulos residuais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base auditada:** AH.7.319; HEAD inicial `8b20d347441a912f6654ac82e582ff3f6d7488cc`.

## 1. Pergunta

Quantos rótulos residuais distintos podem ocorrer numa componente do grafo essencial? A AH.7.319 exibiu três rótulos num único caminho (P_3), mas não forneceu um limite em função do gerador redundante (B_i).

Nesta etapa isolamos um limite combinatório geral, sem afirmar que seja atingível.

## 2. Definição

Para uma cobertura interna essencial (K), com índice redundante (i), fatia externa (J) e união superior (Z), seja
\[
M(K)=Z\setminus\left(\bigcup_{j\in K\setminus\{i\}}B_j\;\cup\bigcup_{j\in J}B_j\right).
\]

Como (K\) cobre (Z), mas (K\setminus\{i\}) não cobre (Z), temos:
\[
\varnothing\ne M(K)\subseteq B_i.
\]

A segunda inclusão é imediata: todo elemento de (Z) não coberto pelos outros geradores da cobertura só pode ser coberto por (B_i).

## 3. Teorema — limite de cardinalidade

Seja (\mathcal C) uma componente conexa não vazia do grafo essencial e
\[
\mathscr M(\mathcal C)=\{M(K):K\in\mathcal C\}
\]
o conjunto dos rótulos residuais distintos realizados nela. Então:
\[
1\le |\mathscr M(\mathcal C)|\le 2^{|B_i|}-1.
\]

**Prova.** Cada rótulo é um subconjunto não vazio de (B_i). Um conjunto com (b=|B_i|) elementos possui exatamente (2^b-1) subconjuntos não vazios. Logo o número de rótulos distintos não pode exceder esse total. QED.

Como consequência, se uma componente realiza (r) rótulos distintos, então:
\[
|B_i|\ge \left\lceil\log_2(r+1)\right\rceil.
\]

Em particular:
- quatro rótulos exigem (|B_i|\ge3);
- sete rótulos exigem (|B_i|\ge3);
- oito rótulos exigem (|B_i|\ge4).

O limite é apenas uma contagem do espaço de possibilidades; não demonstra que todos esses subconjuntos possam ser realizados por coberturas essenciais de uma mesma componente.

## 4. Estrutura de comparabilidade herdada do grafo

Pelo lema local da AH.7.317, se (K,K') são adjacentes, então (M(K)) e (M(K')) são comparáveis por inclusão. Portanto, ao percorrer qualquer caminho em (mathcal C), a sequência de rótulos consecutivos forma um passeio no grafo de comparabilidade dos subconjuntos não vazios realizados.

Consequentemente, o grafo de comparabilidade induzido pelo conjunto de rótulos distintos de uma componente é conexo. Atenção: isso não significa que todos os pares de rótulos sejam comparáveis; a testemunha AH.7.319 já contém duas folhas incomparáveis ligadas, no poset, por um rótulo central.

## 5. Aplicação à testemunha AH.7.319

Na testemunha anterior, a diferença entre as máscaras 6 e 14 é 8, isto é, o quarto gerador no índice matemático de 1 a 10: \\(B_i=B_4=\\{1,6,8,9,10\\}\\). Assim, \\(|B_i|=5\\), e o limite geral é:CZ.3-AH.7.320 — limite de cardinalidade dos rótulos residuais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base auditada:** AH.7.319; HEAD inicial `8b20d347441a912f6654ac82e582ff3f6d7488cc`.

## 1. Pergunta

Quantos rótulos residuais distintos podem ocorrer numa componente do grafo essencial? A AH.7.319 exibiu três rótulos num único caminho (P_3), mas não forneceu um limite em função do gerador redundante (B_i).

Nesta etapa isolamos um limite combinatório geral, sem afirmar que seja atingível.

## 2. Definição

Para uma cobertura interna essencial (K), com índice redundante (i), fatia externa (J) e união superior (Z), seja
\[
M(K)=Z\setminus\left(\bigcup_{j\in K\setminus\{i\}}B_j\;\cup\bigcup_{j\in J}B_j\right).
\]

Como (K\) cobre (Z), mas (K\setminus\{i\}) não cobre (Z), temos:
\[
\varnothing\ne M(K)\subseteq B_i.
\]

A segunda inclusão é imediata: todo elemento de (Z) não coberto pelos outros geradores da cobertura só pode ser coberto por (B_i).

## 3. Teorema — limite de cardinalidade

Seja (\mathcal C) uma componente conexa não vazia do grafo essencial e
\[
\mathscr M(\mathcal C)=\{M(K):K\in\mathcal C\}
\]
o conjunto dos rótulos residuais distintos realizados nela. Então:
\[
1\le |\mathscr M(\mathcal C)|\le 2^{|B_i|}-1.
\]

**Prova.** Cada rótulo é um subconjunto não vazio de (B_i). Um conjunto com (b=|B_i|) elementos possui exatamente (2^b-1) subconjuntos não vazios. Logo o número de rótulos distintos não pode exceder esse total. QED.

Como consequência, se uma componente realiza (r) rótulos distintos, então:
\[
|B_i|\ge \left\lceil\log_2(r+1)\right\rceil.
\]

Em particular:
- quatro rótulos exigem (|B_i|\ge3);
- sete rótulos exigem (|B_i|\ge3);
- oito rótulos exigem (|B_i|\ge4).

O limite é apenas uma contagem do espaço de possibilidades; não demonstra que todos esses subconjuntos possam ser realizados por coberturas essenciais de uma mesma componente.

## 4. Estrutura de comparabilidade herdada do grafo

Pelo lema local da AH.7.317, se (K,K') são adjacentes, então (M(K)) e (M(K')) são comparáveis por inclusão. Portanto, ao percorrer qualquer caminho em (mathcal C), a sequência de rótulos consecutivos forma um passeio no grafo de comparabilidade dos subconjuntos não vazios realizados.

Consequentemente, o grafo de comparabilidade induzido pelo conjunto de rótulos distintos de uma componente é conexo. Atenção: isso não significa que todos os pares de rótulos sejam comparáveis; a testemunha AH.7.319 já contém duas folhas incomparáveis ligadas, no poset, por um rótulo central.

## 5. Aplicação à testemunha AH.7.319

Na testemunha anterior, (B_i=B_4) no índice matemático de 1 a 10? Não: a troca inferior da AH.7.319 ocorre no índice zero-based 4, isto é, no quinto gerador (B_5=\{1,3,6,7,10\}). Assim, (|B_i|=5), e o limite geral é:
\[
|\mathscr M(\mathcal C)|\le 2^5-1=31.
\]
A componente (P_3) realiza três rótulos:
\[
\{6,8,10\},\quad\{10\},\quad\{8\}.
\]
O exemplo satisfaz o limite, mas está longe de testar sua sharpness.

## 6. Estado lógico

**Demonstrado:** limite universal (2^{|B_i|}-1) para o número de rótulos residuais distintos em qualquer componente; limite inferior logarítmico para o tamanho do gerador redundante; conectividade do grafo de comparabilidade dos rótulos realizados.

**Não demonstrado:** atingibilidade do limite; existência de quatro ou mais rótulos numa componente admissível; realização de posets arbitrários; limite mais forte que a contagem de todos os subconjuntos não vazios.

**Próxima investigação:** procurar testemunhas exatas com pelo menos quatro rótulos numa componente, começando por (|B_i|=3), onde o limite combinatório é sete. Em seguida, testar se a estrutura de comparabilidade impõe limites adicionais. Toda busca aleatória deve ser reportada como exploratória; qualquer testemunha deverá receber certificado exato independente.

A conjectura principal e a desigualdade (P\ge D) permanecem abertas.
