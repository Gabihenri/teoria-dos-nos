# Etapa 583-CZ.3-AH.7.335 — testemunha 10×10 com os sete rótulos residuais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Motivação:** AH.7.333–AH.7.334; procurar uma família distinta da testemunha AH.7.322.

## 1. Resultado principal

Foi construída uma nova família de dez geradores sobre um universo de dez elementos que realiza **todos os sete subconjuntos não vazios do gerador redundante de tamanho três**, em uma única componente conexa do grafo essencial.

A família satisfaz os filtros verificados nas testemunhas AH.7.321–AH.7.322:
- união total igual ao universo;
- grafo de sobreposição dos dez geradores conexo;
- pelo menos um par de geradores com interseção de cardinalidade pelo menos dois;
- fibra inferior exata com dois representantes que diferem somente pelo gerador redundante;
- fatia externa única;
- componente essencial conexa;
- rótulos residuais comparáveis nas extremidades de cada aresta essencial.

Isso mostra que a exclusão do caso de sete essenciais na AH.7.334 era específica à família AH.7.322, não uma obstrução universal.

## 2. Família explícita

Seja (U=\{1,2,\ldots,10\}). Defina:
\[
\begin{aligned}
B_1&=\{1,4\},&
B_2&=\{2,5\},&
B_3&=\{3,6\},&
B_4&=\{1,2,3\},\\
B_5&=\{4,5,7,8\},&
B_6&=\{4,6,7,9\},&
B_7&=\{10\},\\
B_8&=\{1,10\},&
B_9&=\{2,10\},&
B_{10}&=\{3,10\}.
\end{aligned}
\]
A união dos dez conjuntos é (U), todos são distintos e não vazios. O grafo de sobreposição é conexo; por exemplo, (B_1\cap B_4=\{1\}), (B_2\cap B_4=\{2\}), (B_3\cap B_4=\{3\}), e (B_5\cap B_6=\{4,7\}), esta última interseção tem cardinalidade dois. Os conjuntos externos (B_7,B_8,B_9,B_{10}) conectam-se entre si pelo elemento 10 e conectam-se ao bloco interno por 1, 2 e 3.

O gerador redundante é:
\[
B_4=\{1,2,3\},\qquad |B_4|=3.
\]

## 3. Fibra inferior

Escolha:
\[
K=\{1,2,3\},\qquad I=K\cup\{4\}.
\]
A união inferior é:
\[
Y=\bigcup_{j\in K}B_j
=\{1,2,3,4,5,6\}.
\]
A enumeração de todos os (2^{10}=1024) subconjuntos de índices confirma:
\[
\Phi^{-1}(Y)=\{7,15\},
\]
isto é, exatamente (K) e (I). Os elementos 4, 5 e 6 são, respectivamente, exclusivos de (B_1,B_2,B_3) dentro do bloco interno, forçando os três geradores na fibra inferior; (B_4\subseteq Y) é redundante.

## 4. União superior e fatia externa única

Escolha a fatia externa:
\[
J=\{5,6\}.
\]
Então:
\[
Z=\bigcup_{j\in I\cup J}B_j
=\{1,2,\ldots,9\}.
\]
A enumeração de todos os subconjuntos dos seis índices externos confirma que (J) é a única fatia externa (J'\subseteq I^c) com:
\[
\bigcup_{j\in I\cup J'}B_j=Z.
\]
Além disso:
\[
Z\setminus\bigcup_{j\in J}B_j
=\{1,2,3\}=B_4.
\]
A fibra superior também foi calculada integralmente:
\[
\Phi^{-1}(Z)=\{55,56,57,58,59,60,61,62,63\}.
\]
Ela tem nove representantes. **Não se impôs cardinalidade dez para a fibra superior**; a condição verificada é a fibra exata, não um tamanho predeterminado.

## 5. Coberturas internas e componente essencial

Os subconjuntos internos (L\subseteq I) que, junto com (J), cobrem (Z) são:
\[
\mathcal K_J=\{7,8,9,10,11,12,13,14,15\}.
\]
As coberturas essenciais para o gerador redundante (B_4) são:
\[
\mathcal E_J=\{8,9,10,11,12,13,14\}.
\]
O grafo de adjacência por diferença de exatamente um índice tem nove arestas:
\[
\begin{aligned}
E=\{&(8,9),(8,10),(8,12),(9,11),(9,13),\\
&(10,11),(10,14),(12,13),(12,14)\}.
\end{aligned}
\]
O grafo é conexo; sua única componente é (mathcal E_J), com sete vértices.

## 6. Os sete rótulos residuais

Para cada vértice essencial (L\in\mathcal E_J):
\[
M(L)=Z\setminus\left(
\bigcup_{j\in L\setminus\{4\}}B_j
\cup\bigcup_{j\in J}B_j
\right).
\]
Os rótulos são:
\[
\begin{array}{c|c}
L&M(L)\\\hline
8&\{1,2,3\}\\
9&\{2,3\}\\
10&\{1,3\}\\
11&\{3\}\\
12&\{1,2\}\\
13&\{2\}\\
14&\{1\}
\end{array}
\]
Portanto:
\[
\boxed{\mathcal M(C)=
\{\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\}.}
\]
São exatamente os sete subconjuntos não vazios de (B_4). Em cada aresta do grafo essencial, os rótulos são comparáveis por inclusão; a verificação é feita aresta a aresta.

## 7. Consequência para o limite

A cota universal AH.320 é:
\[
|\mathcal M(C)|\le 2^{|B_i|}-1.
\]
Como (|B_4|=3), a cota é sete. A presente testemunha atinge a igualdade:
\[
\boxed{\max |\mathcal M(C)|=7}
\]
para a classe de famílias 10×10 que satisfaz os filtros de admissibilidade explicitados e verificados nesta etapa.

A AH.7.334 não é contradita: ela classificou somente levantamentos dentro da família específica AH.7.322. A nova família tem estrutura diferente e fibra superior de cardinalidade nove, em vez de dez. Se uma versão mais restrita do problema exigir adicionalmente fibra superior com cardinalidade dez, essa condição precisa ser explicitada e investigada separadamente.

## 8. Verificação

O verificador independente enumera todos os 1024 subconjuntos de índices e recalcula:
1. a união total e a conectividade do grafo de sobreposição;
2. a interseção de tamanho pelo menos dois;
3. as fibras exatas de (Y) e (Z);
4. a unicidade da fatia externa;
5. todas as coberturas e as sete coberturas essenciais;
6. as nove arestas e a conectividade da componente;
7. os sete rótulos residuais e sua inclusão em (B_4);
8. a comparabilidade dos rótulos em cada aresta.

Arquivos:
- `scripts/verify_stage583cz3ah7_335_seven_label_witness.py`
- `scripts/tests/test_stage583cz3ah7_335_seven_label_witness.py`
- `.github/workflows/verify-stage583cz3ah7-335.yml`

**Estado:** certificado exato construído; homologação CI pendente.

## 9. CI e homologação

A execução GitHub Actions [50036727645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50036727645) concluiu com sucesso. O verificador integral e os quatro testes automatizados passaram.

**AH.7.335 homologada pela CI.** A homologação confirma o certificado computacional da família e os filtros implementados; a identificação do escopo matemático continua sendo a explicitada nesta etapa.
