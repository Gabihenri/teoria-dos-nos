# Etapa 583-CZ.3-AH.7.308 — contraexemplo ao emparelhamento interno ingênuo

**Data:** 17/12/2026  
**Branch:** main

## 1. Questão investigada

Na AH.7.307, uma fibra dupla
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}
\]
e uma cobertura externa fixa J induzem uma família de coberturas internas \(K\subseteq I=S\cup\{i\}\).

Para cada \(A\subseteq S\), se A cobre o resíduo interno W, então A∪{i} também cobre W. Defina:
- \(a\): número de A⊆S que cobrem W;
- \(u\): número de A⊆S que não cobrem W, mas A∪{i} cobre W.

A multiplicidade interna satisfaz a identidade exata:
\[
\boxed{q=2a+u.}
\]
Uma estratégia tentadora seria conjecturar \(u\leq a\), isto é, emparelhar cada cobertura que usa i essencialmente com uma cobertura sem i. A etapa constrói um contraexemplo admissível.

## 2. Contraexemplo exato

Universo:
\[
U=\{1,2,3,4,5,6,7,8\}.
\]
Geradores:
\[
\begin{aligned}
B_1&=\{1,2,6\},\\
B_2&=\{2,4,5\},\\
B_3&=\{3\},\\
B_4&=\{1,2,4\},\\
B_5&=\{2,3,5,6,7\},\\
B_6&=B_7=B_8=\{1,8\}.
\end{aligned}
\]

A família é:
- cobradora: a união dos oito geradores é U;
- conectada: o grafo de sobreposição é conexo;
- possui C4: \(B_1\cap B_4=\{1,2\}\).

Considere:
\[
Y=\{1,2,3,4,5,6\},\quad
Z=\{1,2,3,4,5,6,7\}.
\]
A fibra de Y é exatamente:
\[
\boxed{\Phi^{-1}(Y)=\{\{1,2,3\},\{1,2,3,4\}\}.}
\]
Portanto S={1,2,3} e i=4.

Os índices externos são 5,6,7,8. Para atingir \(Z\setminus Y=\{7\}\), a única fatia externa possível é:
\[
\boxed{J=\{5\}.}
\]
Os geradores B6,B7,B8 contêm o elemento 8, que não pertence a Z, e não podem integrar uma representação de Z.

Fixado J={5}, o resíduo interno é:
\[
W=Y\setminus B_5=\{1,4\}.
\]

As coberturas internas K⊆{1,2,3,4} são exatamente:
\[
\begin{aligned}
\mathcal K_J=\{&
\{1,2\},\{1,2,3\},\\
&\{4\},\{1,4\},\{2,4\},\{1,2,4\},\\
&\{3,4\},\{1,3,4\},\{2,3,4\},\{1,2,3,4\}
\}.
\end{aligned}
\]
Logo:
\[
q=|\mathcal K_J|=10.
\]

Sem o índice redundante 4, as coberturas são apenas:
\[
\{1,2\},\quad\{1,2,3\},
\]
portanto a=2.

Com o índice 4, mas sem parceiro obtido removendo 4, temos:
\[
\{4\},\{1,4\},\{2,4\},\{3,4\},\{1,3,4\},\{2,3,4\},
\]
portanto u=6. As duas coberturas com parceiro são {1,2,4} e {1,2,3,4}.

Assim:
\[
\boxed{q=10=2\cdot2+6,\qquad u=6>a=2.}
\]
A fibra de Z tem exatamente dez representações, obtidas adicionando J às dez coberturas internas.

## 3. Conclusão matemática

A identidade \(q=2a+u\) é geral para a decomposição interna: toda cobertura A sem i produz o par A,A∪{i}; coberturas com i cujo parceiro sem i não cobre W são contadas por u.

Mas a desigualdade \(u\leq a\) é falsa, inclusive para uma família conectada, cobradora e com C4, com fibra inferior exatamente dupla e fatia externa única.

Consequências:
1. Não existe uma injeção geral simples das coberturas i-essenciais nas coberturas sem i.
2. O caso \(q\geq4\) não pode ser tratado supondo que toda multiplicidade adicional se organiza em pares independentes.
3. A decomposição AH.7.307 permanece válida; o que falha é apenas a tentativa de controlar u por a.
4. A alocação de capacidade de Hall deve explorar estrutura adicional entre diferentes uniões Z ou entre diferentes fibras duplas, e não apenas a contagem de coberturas internas de uma fatia.

O contraexemplo não refuta \(P\geq D\) nem a conjectura principal.

## 4. Verificação computacional

O script scripts/verify_stage583cz3ah7_308_internal_pairing_counterexample.py verifica por enumeração exata:
- cobertura do universo;
- conectividade;
- presença de C4;
- fibra dupla de Y;
- unicidade da fatia externa J;
- lista completa das dez coberturas internas;
- identidade q=2a+u e desigualdade u>a;
- multiplicidade dez da fibra de Z.

Testes: scripts/tests/test_stage583cz3ah7_308_internal_pairing_counterexample.py.

Workflow: .github/workflows/verify-stage583cz3ah7-308.yml.

## 5. Próxima etapa AH.7.309

Investigar o que distingue as seis coberturas i-essenciais do exemplo:
1. construir o grafo de trocas por diferença de um índice entre as dez coberturas;
2. registrar as interseções e diferenças de cada par adjacente;
3. procurar subuniões intermediárias cuja fibra global seja dupla ou tenha multiplicidade controlada;
4. testar se a compensação global depende de cadeias de trocas, em vez de emparelhamento interno direto.

A conjectura P≥D, Hall em dimensão arbitrária e a conjectura principal permanecem abertas.
