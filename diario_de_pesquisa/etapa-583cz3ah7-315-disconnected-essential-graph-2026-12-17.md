# Etapa 583-CZ.3-AH.7.315 — contraexemplo à conectividade do grafo essencial

**Data:** 17/12/2026  
**Branch:** main  
**Base confirmada:** HEAD e4e4141e97d369233db30623ceb3637c58308879 (AH.314); CI anterior 50027037621 concluída com sucesso.

## 1. Objetivo

A AH.314 exibiu grafos essenciais ramificados e com ciclo-rank 2, mas ambos eram conexos. Esta etapa investiga se a conectividade do grafo essencial é uma propriedade estrutural ou apenas um padrão observado nas buscas anteriores.

Encontramos uma família admissível 9×9 cuja família de coberturas essenciais contém exatamente dois vértices sem aresta entre eles. O grafo essencial tem, portanto, duas componentes conexas.

## 2. Testemunha exata 9×9

Máscaras dos nove geradores no universo U={1,...,9}:
\[
(B_1,\ldots,B_9)=(281,12,35,480,386,213,105,249,233).
\]
Em conjuntos:
\[
\begin{aligned}
B_1&=\{1,4,5,9\},&
B_2&=\{3,4\},&
B_3&=\{1,2,6\},\\
B_4&=\{6,7,8,9\},&
B_5&=\{2,8,9\},&
B_6&=\{1,3,5,7,8\},\\
B_7&=\{1,4,6,7\},&
B_8&=\{1,4,5,6,7,8\},&
B_9&=\{1,4,6,7,8\}.
\end{aligned}
\]

A família é cobradora e o grafo de sobreposição dos nove geradores é conexo. Há C4, por exemplo:
\[
B_4\cap B_5=\{8,9\}.
\]

## 3. Fibra inferior e fatia externa única

A união inferior é:
\[
Y=\{1,2,6,7,8,9\},\qquad
\Phi^{-1}(Y)=\{12,28\}.
\]
Em índices:
\[
\Phi^{-1}(Y)=\big\{\{3,4\},\{3,4,5\}\big\}.
\]
A fibra é exatamente dupla; os representantes diferem pelo índice redundante i=5. Logo:
\[
I=\{3,4,5\}.
\]

A união superior selecionada é:
\[
Z=\{1,2,3,5,6,7,8,9\}.
\]
Temos Z\Y={3,5}. Entre todos os subconjuntos dos índices externos {1,2,6,7,8,9}, existe uma única fatia que cobre exatamente Z\Y:
\[
J=\{6\}.
\]
De fato, B6\Y={3,5}.

## 4. Coberturas internas e grafo essencial

As coberturas internas K⊆I que, combinadas com J, produzem Z são exatamente:
\[
\mathcal K_J=\{12,20,24,28\}.
\]
Em índices:
\[
\mathcal K_J=
\big\{
\{3,4\},\{3,5\},\{4,5\},\{3,4,5\}
\big\}.
\]

Com i=5, uma cobertura é essencial se contém i, mas deixa de cobrir Z quando i é retirado. Assim:
\[
\mathcal E_J=\{20,24\}
=\big\{\{3,5\},\{4,5\}\big\}.
\]

A distância de Hamming entre os dois vértices é:
\[
|20\triangle24|=2.
\]
Não existe aresta de troca, pois arestas ligam apenas pares cuja diferença simétrica tem cardinalidade 1. Portanto:
\[
G_J^{\mathrm{ess}}=2K_1,
\qquad c(G_J^{\mathrm{ess}})=2,
\qquad \beta_1=0.
\]
O grafo essencial é desconexo: são dois vértices isolados.

A fibra superior é:
\[
\Phi^{-1}(Z)=\{44,52,56,60\},
\qquad n_Z=4.
\]

## 5. Perfil global de fibras

A enumeração exata dos 2^9=512 subconjuntos de índices produz 53 uniões distintas:
\[
\mu(\mathcal B)=53,\qquad \Delta=512-53=459.
\]
Histograma de multiplicidades:
\[
\begin{array}{c|rrrrrrrrrrrrr}
n_Y&1&2&3&4&15&17&18&19&32&48&63&64&232\\
\hline
\#Y&33&6&3&3&1&1&2&1&1&2&1&1&1
\end{array}
\]
A energia/deficiência da família:
\[
D=6,\qquad P=61661,\qquad P-D=61655.
\]
A testemunha não contradiz P≥D; ela contradiz somente a conjectura de conectividade do grafo essencial.

## 6. Censo pseudoaleatório determinístico 9×9

Foi realizada amostragem de 10.000 famílias ordenadas, com repetição, escolhendo cada máscara uniformemente em {1,...,511}, usando random.Random(9315).

Critérios de admissibilidade: cobertura de U, conectividade do grafo de sobreposição e existência de C4. Para cada família admissível, foram analisadas as incidências (Y,Z) com fibra inferior exatamente dupla, representantes diferindo por um índice, fatia externa única e conjunto essencial não vazio.

Resultados:
- 10.000 famílias amostradas;
- 9.832 admissíveis;
- 23.434 incidências essenciais não vazias;
- 23.223 grafos essenciais conexos;
- 211 grafos essenciais com duas componentes;
- nenhum grafo com mais de duas componentes na amostra;
- máximo de seis vértices essenciais;
- grau máximo observado 3;
- ciclo-rank máximo observado 2.

O primeiro contraexemplo desconexo aparece na posição 79 da sequência (índice de iteração 78, começando em zero), e é a testemunha explícita acima.

A amostragem é evidência computacional finita, não uma enumeração exaustiva de famílias 9×9. Não se conclui que duas componentes sejam o máximo geral.

## 7. Conclusões e estado lógico

**Demonstrado por certificado exato:** há uma família conectada, cobradora e com C4 cujo grafo essencial tem dois vértices isolados. Logo, conectividade do grafo de sobreposição dos geradores não implica conectividade do grafo essencial.

**Verificado por amostragem determinística 9×9:** 211 incidências desconexas em 23.434 incidências essenciais analisadas; máximo de duas componentes nessa amostra.

**Ainda aberto:** limite geral para número de componentes, vértices, grau ou ciclo-rank; caracterização dos grafos essenciais realizáveis; prova de Hall/P≥D e conjectura principal.

A AH.315 invalida a hipótese de que todo grafo essencial não vazio seja conexo. A estratégia futura deve permitir componentes independentes e não pode depender de uma árvore/caminho de trocas conectando todas as coberturas essenciais.

## 8. Artefatos reproduzíveis

- Verificador: scripts/verify_stage583cz3ah7_315_disconnected_essential_graph.py
- Testes: scripts/tests/test_stage583cz3ah7_315_disconnected_essential_graph.py
- Workflow: .github/workflows/verify-stage583cz3ah7-315.yml

O verificador recalcula exatamente as 512 uniões da testemunha, todas as fibras, a conectividade e C4, a fibra inferior dupla, a fatia externa única, as coberturas internas, as componentes do grafo essencial, a fibra superior, D,P e o censo pseudoaleatório com semente fixa.

## 9. Próxima etapa AH.7.316

Investigar:
1. se existem grafos essenciais com três ou mais componentes;
2. se componentes isoladas podem coexistir com componentes cíclicas;
3. limites inferiores para multiplicidade n_Z em função do número de componentes;
4. se a decomposição por componentes fornece uma alocação global para Hall/P≥D;
5. reduzir a testemunha 9×9 por simetrias e procurar uma realização de menor dimensão.
