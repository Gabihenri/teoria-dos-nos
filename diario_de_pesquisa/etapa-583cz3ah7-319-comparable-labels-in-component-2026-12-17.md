# Etapa 583-CZ.3-AH.7.319 — rótulos residuais distintos numa mesma componente

**Data:** 17/12/2026  
**Branch:** main  
**Base auditada:** AH.7.318, com CI corrigida aprovada.

## 1. Pergunta e motivação

A AH.7.317 demonstrou que rótulos residuais em extremos de uma aresta são comparáveis por inclusão. A AH.7.318 mostrou uma instância em que cada componente tinha um único rótulo.

A pergunta desta etapa é mais forte: uma componente conexa pode conter vários rótulos residuais distintos? A resposta é **sim**, e há uma testemunha exata 10×10.

## 2. Família testemunha

Considere \(U=\{1,\ldots,10\}\) e:
\[
\begin{aligned}
B_1&=\{1,3,4,5,9\},\\
B_2&=\{1,4,6,8\},\\
B_3&=\{1,3,6,9,10\},\\
B_4&=\{1,6,8,9,10\},\\
B_5&=\{1,3,6,7,10\},\\
B_6&=\{1,2,3,6,8\},\\
B_7&=\{1,2,3,5,7,8\},\\
B_8&=\{2,4,5,6,7,10\},\\
B_9&=\{2,4,8,9,10\},\\
B_{10}&=\{2,6,7,10\}.
\end{aligned}
\]
A união de todos os geradores é U. O grafo de sobreposição é conexo e há interseções de cardinalidade pelo menos dois, logo a família é admissível e contém C4.

## 3. Fibra inferior, troca e fatia externa

A união inferior é:
\[
Y=\{1,3,4,5,7,8,9,10\},
\]
com fibra exata:
\[
\Phi^{-1}(Y)=\{6,14\}.
\]
Os representantes diferem apenas pelo índice \(i=4\), e:
\[
I=6\lor14=14.
\]
A união superior escolhida é:
\[
Z=\{1,3,4,5,6,7,8,9,10\},
\]
e sua fibra exata é:
\[
\Phi^{-1}(Z)=\{7,9,11,13,15\}.
\]
A fatia externa única é \(J=1\), correspondente ao primeiro gerador. A enumeração de todos os subconjuntos dos índices externos confirma que não há outra fatia com resíduo \(Z\setminus Y=\{6\}\).

## 4. Coberturas internas e vértices essenciais

A enumeração exata de \(K\subseteq I\) com:
\[
\bigcup_{j\in K\cup J}B_j=Z
\]
fornece:
\[
\mathcal K_J=\{6,8,10,12,14\}.
\]
Os vértices essenciais, isto é, coberturas contendo o índice 4 cuja retirada destrói a cobertura, são:
\[
\mathcal E_J=\{8,10,12\}.
\]
A adjacência por diferença de um índice dá:
\[
E=\{(8,10),(8,12)\}.
\]
Portanto:
\[
G_J^{\mathrm{ess}}\cong P_3,
\]
um único caminho com três vértices.

## 5. Três obstruções residuais na mesma componente

Usando:
\[
M(K)=Z\setminus\left(
\bigcup_{j\in K\setminus\{4\}}B_j
\cup\bigcup_{j\in J}B_j
\right),
\]
obtemos:
\[
\begin{array}{c|c|c}
K&M(K)&\text{relação}\\\hline
8&\{6,8,10\}&\text{rótulo central}\\
10&\{10\}&\{10\}\subsetneq\{6,8,10\}\\
12&\{8\}&\{8\}\subsetneq\{6,8,10\}
\end{array}
\]
Assim, uma única componente conexa contém **três rótulos residuais distintos**.

As duas arestas ligam rótulos comparáveis, como exige o lema da AH.7.317. Os rótulos das folhas, \(\{10\}\) e \(\{8\}\), são incomparáveis entre si. A estrutura é um V no poset de inclusão:
\[
\{10\}\subsetneq\{6,8,10\}\supsetneq\{8\}.
\]

## 6. Consequência lógica

Este exemplo refuta a hipótese de que a obstrução residual seja constante em toda componente sem a hipótese adicional de antichain global dos rótulos realizados.

Permanece válido o lema local:
\[
K\sim K'\Longrightarrow
M(K)\subseteq M(K')\ \text{ou}\ M(K')\subseteq M(K).
\]
A hipótese de antichain usada na AH.317 continua suficiente para constância por componente, mas não é automática.

O exemplo também mostra que:
- número de rótulos realizados pode exceder o número de componentes;
- a componente pode conter uma ordem parcial ramificada, não apenas uma cadeia;
- rótulos incomparáveis podem coexistir numa mesma componente se conectados por um rótulo intermediário comparável a ambos.

Não se conclui ainda qualquer limite geral para o número de componentes ou para o número de rótulos realizados.

## 7. Origem e verificação

A família foi encontrada por busca pseudoaleatória determinística, semente 7319, com limite de 5.000 famílias ordenadas 10×10. A busca parou na primeira testemunha e não deve ser interpretada como censo exaustivo.

O certificado independente recalcula:
1. cobertura de U, conectividade e presença de C4;
2. fibras exatas de Y e Z;
3. unicidade da fatia externa;
4. lista completa de coberturas internas e essenciais;
5. arestas, componente e rótulos residuais.

Artefatos:
- Busca: scripts/verify_stage583cz3ah7_319_comparable_labels_in_component.py
- Certificado exato: scripts/verify_stage583cz3ah7_319_exact_witness.py
- Testes: scripts/tests/test_stage583cz3ah7_319_comparable_labels_in_component.py e scripts/tests/test_stage583cz3ah7_319_exact_witness.py
- CI: .github/workflows/verify-stage583cz3ah7-319.yml

## 8. Estado científico e próxima etapa

**Demonstrado por certificado exato:** existe uma família admissível 10×10 cuja componente essencial é \(P_3\) e contém três rótulos residuais distintos, com poset induzido em forma de V.

**Ainda aberto:**
- se uma mesma componente pode realizar uma ordem residual com largura ou altura arbitrariamente grandes;
- se existem quatro ou mais rótulos distintos numa componente com \(|B_i|\) pequeno;
- se uma antichain de rótulos realizados pode ser separada em componentes após contração de níveis intermediários;
- existência de três ou mais componentes no mesmo grafo essencial.

A próxima etapa AH.7.320 deve estudar limites e construções para o número de rótulos numa componente em função de \(|B_i|\), começando pela busca de um poset residual de quatro ou mais elementos.

A conjectura principal e \(P\ge D\) permanecem abertas.


## 9. Homologação CI

A execução **50031669941** concluiu com sucesso no commit do diário: busca determinística, recálculo do certificado exato e testes unitários aprovados. A execução anterior **50031627483** também passou após a inclusão do verificador independente e dos testes. O certificado da testemunha, portanto, foi validado por execução reproduzível no GitHub Actions.
