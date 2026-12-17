# Etapa 583-CZ.3-AH.7.291 — censo exato 6×6 e obstrução de C4

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo

Estender o censo de AH.7.289–290 de 5×5 para 6×6 e verificar se a obstrução de ciclos de comprimento quatro persiste. A unidade enumerada é uma família não ordenada (multiconjunto) de seis geradores não vazios do universo de seis elementos. Geradores repetidos são permitidos.

A ordem dos geradores não altera o semirreticulado de uniões nem \(\mu\). Portanto, enumerar multiconjuntos não ordenados percorre uma representante de cada classe sob permutações dos geradores, sem perder nenhuma possibilidade de valor máximo.

## 2. Definições e exaustividade

Uma família é admissível quando:
1. a união de todos os geradores cobre os seis elementos;
2. o grafo de sobreposição dos seis geradores é conectado.

A função objetivo é
\[
\mu(B_1,\ldots,B_6)
=\left|\left\{\bigcup_{i\in S}B_i:S\subseteq[6]\right\}\right|,
\]
incluindo a união vazia.

A família é linear se \(|B_i\cap B_j|\le1\) para todo par. O número de \(C_4\) no grafo bipartido de incidência é
\[
c_4(B)=\sum_{i<j}\binom{|B_i\cap B_j|}{2}.
\]
Assim, \(c_4=0\) equivale à linearidade.

O número total de multiconjuntos de seis subconjuntos não vazios de um universo de seis elementos é
\[
\binom{2^6-1+6-1}{6}=\binom{68}{6}=109.453.344.
\]
O programa percorre exatamente esse espaço por máscaras em ordem não decrescente. Para cada família conectada, calcula \(\mu\) por programação dinâmica sobre as \(2^6=64\) subfamílias. A canonização das classes extremizantes percorre as \(6!\) permutações dos elementos e ordena os geradores, preservando a bipartição.

## 3. Resultado exato

| Indicador | Resultado |
|---|---:|
| Multiconjuntos candidatos | 109.453.344 |
| Famílias conectadas | 96.221.835 |
| Famílias conectadas lineares | 430.074 |
| Famílias conectadas com \(C_4\) | 95.791.761 |
| Máximo global \(M(6,6)\) | **33** |
| Multiconjuntos maximizadores | **1.398** |
| Classes de isomorfismo dos maximizadores | **19** |
| Máximo entre famílias com \(C_4\) | **32** |
| Multiconjuntos maximizadores com \(C_4\) | **1.251** |
| Maximizadores globais com \(C_4\) | **0** |

Identidades de controle:
\[
430.074+95.791.761=96.221.835,
\]
e as multiplicidades das 19 classes somam 1.398.

Conclui-se, para 6×6:
\[
\boxed{c_4(B)>0\Longrightarrow\mu(B)\le32<33=M(6,6).}
\]
A ausência de \(C_4\) é necessária para a extremalidade em 6×6, embora não seja suficiente.

## 4. Testemunha simples para o máximo 33

Uma família extremizante particularmente simples é
\[
B_1=\{1\},\ B_2=\{2\},\ B_3=\{3\},\
B_4=\{4\},\ B_5=\{5\},\ B_6=\{1,2,3,4,5,6\}.
\]
Em máscaras de seis bits: \([1,2,4,8,16,63]\).

As uniões que não usam \(B_6\) são exatamente os 32 subconjuntos de \(\{1,2,3,4,5\}\). Toda subfamília que usa \(B_6\) produz o universo inteiro, que já é uma única união adicional. Portanto,
\[
\mu=2^5+1=33.
\]
O grafo de incidência é uma árvore com 12 vértices e 11 arestas; logo não contém \(C_4\).

Mais geralmente, para qualquer \(m\), \(m-1\) geradores unitários distintos e um gerador igual ao universo formam uma família conectada com
\[
\mu\ge2^{m-1}+1.
\]
Isto fornece um limite inferior geral, não uma fórmula para o máximo.

## 5. A conjectura dos ciclos é refutada em 6×6

A fórmula demonstrada anteriormente para ciclos fornece
\[
\mu(C_{12})=29.
\]
Mas a família anterior tem \(\mu=33\). Logo:
\[
\boxed{M(6,6)\ge33>29=\mu(C_{12}).}
\]
Como o censo é exaustivo, \(M(6,6)=33\). Portanto, a conjectura de que o ciclo \(C_{2m}\) é extremizante para todo \(m\) está refutada em \(m=6\). O ciclo é extremizante em 5×5, mas não em 6×6.

## 6. Classificação dos 19 tipos extremizantes

As máscaras abaixo representam os seis geradores; a multiplicidade conta as famílias com elementos rotulados pertencentes à classe, mantendo a ordem dos geradores irrelevante.

| Representante canônico | Multiplicidade |
|---|---:|
| [1,2,4,8,16,63] | 6 |
| [1,2,4,8,31,48] | 30 |
| [1,2,4,15,24,40] | 60 |
| [1,2,4,15,24,48] | 120 |
| [1,2,4,24,40,55] | 60 |
| [1,2,7,12,20,36] | 60 |
| [1,2,7,12,24,40] | 180 |
| [1,2,12,20,27,36] | 180 |
| [1,2,12,20,36,59] | 60 |
| [1,3,5,9,17,33] | 6 |
| [1,3,6,10,18,34] | 30 |
| [1,3,6,12,20,36] | 120 |
| [1,6,10,13,18,34] | 180 |
| [1,6,10,18,29,34] | 120 |
| [1,6,10,18,34,61] | 30 |
| [3,5,6,9,17,33] | 60 |
| [3,5,9,14,17,33] | 60 |
| [3,5,9,17,30,33] | 30 |
| [3,5,9,17,33,62] | 6 |

Todas as 19 classes têm \(c_4=0\). Seus postos cíclicos variam de 0 a 4; portanto, os extremizadores não são todos árvores. A tabela de perfis de graus dos geradores e dos elementos é simétrica: os mesmos 15 perfis ocorrem em ambos os lados da bipartição.

## 7. Família com C4 que atinge o máximo restrito 32

Um representante é
\[
[1,2,4,8,48,63],
\]
isto é, quatro singletons, um par \(\{5,6\}\) e o universo completo. Ele tem \(c_4=1\) e \(\mu=32=2^{5}\).

Isso sugere a conjectura mais forte:
\[
\boxed{c_4(B)>0\Longrightarrow\mu(B)\le2^{m-1}}
\]
para famílias conectadas de \(m\) geradores sobre \(m\) elementos. A construção com \(m-2\) singletons, um par dos dois elementos restantes e o universo completo atinge \(2^{m-1}\), se a conjectura for verdadeira. A enumeração de 5×5 e 6×6 é compatível com ela; ainda não há prova para \(m\) geral.

## 8. Limites da conclusão

**Demonstrado por enumeração exaustiva:** \(M(6,6)=33\); nenhum maximizador 6×6 contém \(C_4\); o máximo com \(C_4\) é 32; há 19 classes extremizantes sob isomorfismos que preservam a bipartição.

**Demonstrado por argumento direto:** a família de \(m-1\) singletons mais o universo tem \(2^{m-1}+1\) uniões distintas.

**Conjecturado:** o limite \(2^{m-1}\) para toda família conectada que contém \(C_4\).

**Refutado:** a conjectura de que \(C_{2m}\) maximize \(\mu\) para todo \(m\).

Não se afirma fórmula geral para \(M(m,m)\), nem classificação dos maximizadores para \(m\ge7\).

## 9. Implementação e CI

- Programa: \`scripts/borromean_stage583cz3ah7_291_exact_6x6_census.cpp\`.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-291.yml\`.
- Certificado JSON: \`artifacts/ah7291-exact-6x6-census.json\`.
- O programa retorna código de erro se qualquer total, máximo, número de classes, multiplicidade, contagem de \(C_4\) ou valor de ciclo divergir dos invariantes esperados.
- A CI também valida as somas das classes e a ausência de \(C_4\) em todos os representantes.

A CI valida o programa e o censo finito; não substitui uma prova geral da conjectura \(C_4\).

## 10. Auditoria bibliográfica preliminar

Foram localizados dois trabalhos próximos sobre famílias union-free:

- P. Frankl e Z. Füredi, “Union-free Hypergraphs and Probability Theory”, *European Journal of Combinatorics* 5(2), 1984, 127–131. DOI: https://doi.org/10.1016/S0195-6698(84)80025-6. O problema central proíbe quatro conjuntos distintos \(A,B,C,D\) com \(A\cup B=C\cup D\).
- D. Coppersmith e J. B. Shearer, “New Bounds for Union-free Families of Sets”, *Electronic Journal of Combinatorics* 5(1), 1998, R39. DOI: https://doi.org/10.37236/1377. O trabalho estuda famílias weakly/strongly union-free e limites para o tamanho dessas famílias.

Esses problemas são relacionados ao estudo de uniões, mas não coincidem com a função aqui usada: fixamos \(m\) geradores em um universo de \(m\) elementos, contamos todas as uniões de subfamílias e impomos conectividade do grafo de incidência. A condição \(C_4\) refere-se a dois geradores com interseção de tamanho pelo menos dois. Esta busca é apenas uma auditoria inicial; não autoriza alegação de novidade ou prioridade. A revisão bibliográfica deve continuar antes de qualquer afirmação de originalidade.

## 11. Homologação

A CI [50013900961](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50013900961) concluiu com sucesso:

- compilação C++20 com avisos habilitados;
- enumeração dos 109.453.344 multiconjuntos;
- validação dos totais, máximos, classes, multiplicidades e obstrução \(C_4\);
- publicação do certificado JSON.

Artefato: \`ah7291-exact-6x6-census\`, ID \`17095709638\`. SHA-256 do artefato: \`faa39ef5b56564793ae6bfcf621e61dacba7f9effb8510fa876c28276074127f\`.

A aprovação confirma o resultado computacional finito no escopo codificado. Não demonstra a conjectura \(C_4>0\Rightarrow\mu\le2^{m-1}\) para dimensões gerais.
