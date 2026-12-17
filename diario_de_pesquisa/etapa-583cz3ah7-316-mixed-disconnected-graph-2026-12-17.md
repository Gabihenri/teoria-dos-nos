# Etapa 583-CZ.3-AH.7.316 — coexistência de componente cíclica e componente acíclica

**Data:** 17/12/2026  
**Branch:** main  
**Base confirmada:** HEAD 0d385fad129573864b67fe22368425d4c10fdee1 (AH.315), com CI 50028553431 concluída com sucesso.

## 1. Objetivo

A AH.315 construiu um grafo essencial desconexo formado por dois vértices isolados. A AH.316 procura estruturas desconexas não triviais: em particular, uma componente cíclica coexistindo com uma componente acíclica.

Uma busca pseudoaleatória dirigida em famílias ordenadas 10×10 encontrou uma testemunha na semente 10316, iteração 13778 (contagem iniciada em zero). A testemunha foi então submetida a verificação exata dos 2^10 subconjuntos.

## 2. Família 10×10

Máscaras dos geradores no universo U={1,...,10}:
\[
(B_1,\ldots,B_{10})=(539,340,762,742,257,26,322,429,448,921).
\]
Em conjuntos:
\[
\begin{aligned}
B_1&=\{1,2,4,5,10\},&
B_2&=\{3,5,7,9\},\\
B_3&=\{2,4,5,6,7,8,10\},&
B_4&=\{2,3,6,7,8,10\},\\
B_5&=\{1,9\},&
B_6&=\{2,4,5\},\\
B_7&=\{2,7,9\},&
B_8&=\{1,3,4,6,8,9\},\\
B_9&=\{7,8,9\},&
B_{10}&=\{1,4,5,8,9,10\}.
\end{aligned}
\]

A família cobre U. Seu grafo de sobreposição é conexo. Há vários pares C4; por exemplo:
\[
B_8\cap B_9=\{8,9\}.
\]
Logo, a família é admissível.

## 3. Fibra inferior dupla e fatia externa

A união inferior:
\[
Y=479=\{1,2,3,4,5,7,8,9\}.
\]
Sua fibra é exatamente:
\[
\Phi^{-1}(Y)=\{306,370\}
=\big\{\{2,5,6,9\},\{2,5,6,7,9\}\big\}.
\]
Os representantes diferem pelo índice redundante i=7, e:
\[
I=\{2,5,6,7,9\}.
\]

A união superior escolhida é o universo total:
\[
Z=511=U.
\]
O resíduo é:
\[
Z\setminus Y=\{6\}.
\]
Entre todos os subconjuntos dos índices externos {1,3,4,8,10}, há exatamente uma fatia que cobre esse resíduo:
\[
J=\{8\}.
\]
Com efeito, \(B_8\setminus Y=\{6\}\).

## 4. Coberturas internas e grafo essencial

As coberturas internas K⊆I que, combinadas com J, produzem Z são:
\[
\begin{aligned}
\mathcal K_J=\{&
34,50,66,82,96,98,112,114,\\
&288,290,304,306,322,338,352,354,368,370\}.
\end{aligned}
\]

As coberturas essenciais — as que contêm i=7, mas deixam de cobrir Z quando i é retirado — são:
\[
\mathcal E_J=\{66,82,96,112,322,338\}.
\]

As arestas de troca unitária são:
\[
(66,82),(66,322),(82,338),(322,338),(96,112).
\]

A decomposição em componentes é:
\[
\boxed{\{66,82,322,338\}\ \sqcup\ \{96,112\}.}
\]
A primeira componente é um ciclo C4; a segunda é uma aresta K2. Assim:
\[
G_J^{\rm ess}=C_4\sqcup K_2.
\]
Há seis vértices, cinco arestas e duas componentes. O ciclo-rank é:
\[
\beta_1=|E|-|V|+c=5-6+2=\boxed{1}.
\]

Esta é uma testemunha exata de coexistência entre componente cíclica e componente acíclica. A conectividade do grafo de sobreposição dos geradores não impede essa decomposição.

A fibra superior:
\[
\Phi^{-1}(Z)=
\{162,178,194,210,224,226,240,242,416,418,432,434,450,466,480,482,496,498\},
\]
portanto:
\[
\boxed{n_Z=18.}
\]

## 5. Perfil global de fibras

A enumeração exata dos 1024 subconjuntos de índices dá:
\[
\mu(\mathcal B)=59,\qquad \Delta=1024-59=965.
\]

Histograma das multiplicidades:
\[
\begin{array}{c|rrrrrrrrrrrrr}
n_Y&1&2&3&4&6&8&10&18&29&30&36&54&722\\
\hline
\#Y&21&16&2&8&3&2&1&1&1&1&1&1&1
\end{array}
\]

Para a decomposição de energia:
\[
D=16,\qquad P=524225,\qquad P-D=524209.
\]
A testemunha é compatível com P≥D; ela não demonstra nem refuta essa desigualdade.

## 6. Conclusões e estado lógico

**Demonstrado por certificado exato:** existe uma família conectada, cobradora e com C4 cujo grafo essencial é \(C_4\sqcup K_2\). Portanto:
- grafos essenciais desconexos podem conter uma componente cíclica não trivial;
- componentes isoladas não são a única forma de desconexão;
- a desconexão não implica ciclo-rank zero;
- o número de componentes não pode ser estudado apenas contando vértices isolados.

**Descoberta computacional:** a testemunha apareceu em busca pseudoaleatória de 10×10 com semente 10316, iteração 13778. A busca foi usada apenas para encontrar o exemplo; o certificado não depende da amostragem.

**Ainda aberto:** grafos com três ou mais componentes; coexistência de várias componentes cíclicas; limites gerais para componentes, vértices, grau e ciclo-rank; alocação global para Hall/P≥D; conjectura principal.

## 7. Artefatos reproduzíveis

- Verificador: scripts/verify_stage583cz3ah7_316_mixed_disconnected_graph.py
- Testes: scripts/tests/test_stage583cz3ah7_316_mixed_disconnected_graph.py
- Workflow: .github/workflows/verify-stage583cz3ah7-316.yml

O verificador enumera as 1024 representações, refaz todas as fibras, verifica cobertura/conectividade/C4, a fibra inferior, a fatia externa única, as coberturas internas, o grafo essencial e o perfil global.

## 8. Próxima etapa AH.7.317

1. Buscar três ou mais componentes essenciais.
2. Buscar duas ou mais componentes cíclicas.
3. Procurar um limite estrutural para o número de componentes em função de |I| e da multiplicidade n_Z.
4. Investigar se cada componente essencial exige um subconjunto independente de representações da fibra superior.
5. Procurar redução da testemunha 10×10 por simetrias e remoção de geradores/elementos.

A conjectura de Hall/P≥D e a conjectura principal permanecem abertas.


## 9. Auditoria da CI e correção

A primeira execução do workflow encontrou uma falha no verificador: a lista esperada de arestas estava correta como conjunto, mas não estava na mesma ordem lexicográfica produzida pelo enumerador. Não era uma falha matemática da testemunha. A constante foi corrigida para:
\[
(66,82),(66,322),(82,338),(96,112),(322,338).
\]
O verificador foi executado novamente no commit 637d4ddb4a45afe8cb03479aa007de952e4132aa.

**CI corrigida:** execução 50029427551, sucesso. Tanto a etapa de certificado exato quanto os testes unitários terminaram com sucesso.

Workflow de rechecagem: .github/workflows/verify-stage583cz3ah7-316-corrected.yml.
