# Etapa 583-CZ.3-AH.7.309 — grafo de trocas das coberturas internas

**Data:** 17/12/2026  
**Branch:** main  
**Base:** contraexemplo exato da AH.7.308.

## 1. Construção

Fixamos a família da etapa anterior, a fibra dupla de
\(Y=\{1,2,3,4,5,6\}\), o índice redundante \(i=4\), e a fatia externa única \(J=\{5\}\).

Seja \(\mathcal K_J\) o conjunto das dez coberturas internas \(K\subseteq\{1,2,3,4\}\) para as quais:
\[
\bigcup_{j\in K\cup J}B_j=Z,\qquad Z=\{1,2,3,4,5,6,7\}.
\]

O grafo de trocas \(G_J\) tem vértices \(\mathcal K_J\), com uma aresta entre K e L quando:
\[
|K\triangle L|=1.
\]
A aresta é rotulada pelo gerador cujo índice é trocado.

## 2. Grafo completo

Em máscaras binárias dos quatro índices internos, os vértices são:
\[
\boxed{\{3,7,8,9,10,11,12,13,14,15\}.}
\]
O grafo tem 10 vértices, 15 arestas e é conexo. Os graus por máscara são:
\[
\begin{array}{c|cccccccccc}
K&3&7&8&9&10&11&12&13&14&15\\
\hline
d(K)&2&2&3&3&3&4&3&3&3&4
\end{array}
\]
As classes em relação ao índice redundante 4 (bit 3) são:
- sem 4: {3,7};
- com 4 e parceiro sem 4: {11,15};
- com 4 sem parceiro: {8,9,10,12,13,14}.

Portanto, as seis coberturas i-essenciais não são componentes isoladas: o subgrafo induzido por elas é conexo e possui sete arestas.

## 3. Estrutura cíclica das coberturas i-essenciais

O subgrafo induzido pelas seis coberturas i-essenciais contém dois ciclos de comprimento quatro:
\[
8\to9\to13\to12\to8,
\]
\[
8\to10\to14\to12\to8.
\]
Eles compartilham a aresta {8,12}. Logo a estrutura não é uma árvore nem uma coleção de pares: há duas alternativas cíclicas de troca que se sobrepõem.

Os sete vínculos internos são:
\[
\{8,9\},\{8,10\},\{8,12\},\{9,13\},
\{10,14\},\{12,13\},\{12,14\}.
\]

## 4. Uniões parciais e fibras globais

Para cada vértice K, examinamos a união parcial \(\Phi(K)\) na família completa de oito geradores, e não apenas na subfamília interna.

Resultado exato:
- K=3 e K=11 produzem a mesma união parcial, cuja fibra global é {3,11};
- K=7 e K=15 produzem a mesma união parcial, cuja fibra global é {7,15};
- os outros seis vértices 8,9,10,12,13,14 produzem uniões parciais distintas, cada uma com fibra global unitária.

Assim, as duas coberturas sem o índice redundante e suas duas extensões emparelhadas correspondem a duas fibras globais duplas. As seis coberturas i-essenciais atravessam seis uniões parciais de multiplicidade global 1.

Isto dá uma interpretação estrutural do contraexemplo AH.308: a falha do emparelhamento local u≤a aparece como uma região conexa de seis estados únicos, organizada por dois quadrados que compartilham uma aresta. Não há, dentro dessa região, fibras duplas que forneçam diretamente os pares faltantes.

## 5. Estado lógico

**Demonstrado por enumeração finita exata para esta testemunha:**
- os dez vértices e as quinze arestas do grafo de trocas;
- conectividade do grafo;
- conectividade do subgrafo i-essencial;
- dois ciclos de quatro vértices compartilhando uma aresta;
- perfil das fibras globais das uniões parciais.

**Não demonstrado:**
- que essa estrutura cíclica seja universal;
- que ciclos de trocas gerem capacidade de Hall;
- que exista uma alocação global injetiva de fibras duplas em fibras grandes;
- \(P\geq D\) em dimensão arbitrária.

A etapa é um estudo exato de uma testemunha, não uma prova da conjectura principal.

## 6. Verificação

O script scripts/verify_stage583cz3ah7_309_exchange_graph.py reconstrói as coberturas, o grafo, os graus, os ciclos e as fibras globais das uniões parciais.

Testes: scripts/tests/test_stage583cz3ah7_309_exchange_graph.py.

Workflow: .github/workflows/verify-stage583cz3ah7-309.yml.

## 7. Próxima etapa AH.7.310

Estudar se a topologia dos ciclos de troca é estável quando variamos a família:
1. enumerar outras famílias admissíveis com fibras duplas e fatias externas únicas;
2. comparar componentes e ciclos dos subgrafos i-essenciais;
3. identificar invariantes combinatórios que controlem o número de estados únicos;
4. procurar uma construção de rede bipartida global que use caminhos e ciclos, sem exigir emparelhamento local u≤a.

A conjectura P≥D, Hall em dimensão arbitrária e a conjectura principal permanecem abertas.
