# Etapa 583-CZ.3-AH.7.326 — fechamento de ciclos e conservação elemento a elemento

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** transição residual AH.7.325 e testemunha exata de cinco rótulos AH.7.322.

## 1. Lema de conservação em ciclo

Considere um ciclo fechado de coberturas essenciais. Para cada elemento (x\in B_i), associe a cada vértice (K) a variável indicadora
\[
\chi_x(K)=\mathbf 1_{\{x\in R(K)\}}.
\]
Ao percorrer uma aresta que alterna o gerador (B_j), a identidade de AH.7.325 implica que a pertinência de (x) só pode mudar se (x\in B_j). Como o percurso é fechado, a sequência de valores de (\chi_x) também é fechada. Logo o número de transições (0\to1) é igual ao número de transições (1\to0):
\[
N_x^{0\to1}=N_x^{1\to0}.
\]
A igualdade vale elemento a elemento, não apenas para a cardinalidade total do rótulo.

A prova é combinatória: em uma sequência binária cíclica, cada entrada no estado 1 precisa ser compensada por uma saída. A identidade de transição local localiza as arestas nas quais a mudança pode ocorrer: o elemento precisa pertencer ao gerador alternado.

## 2. Fechamento em quadrados

Quando dois índices (j,k\) podem ser alternados em qualquer ordem e os quatro vértices correspondentes existem, as duas rotas do quadrado precisam produzir o mesmo rótulo:
\[
R(K\cup\{j,k\})
=R(K)\setminus(B_j\cup B_k).
\]
Isso é a condição de independência de caminho para duas adições. Ela não fornece, por si só, uma obstrução: decorre da identidade de conjuntos e é automaticamente satisfeita quando os rótulos provêm da definição original.

## 3. Auditoria da testemunha AH.7.322

O grafo essencial tem seis vértices e sete arestas, logo posto ciclomático
\[
\beta_1=E-V+1=2.
\]
O enumerador encontra exatamente três ciclos simples: duas faces quadradas e o ciclo externo de comprimento seis. As sequências de índices de geradores alternados são verificadas em cada ciclo. Para cada elemento de (B_i=\{8,9,10\}), o certificado conta entradas e saídas do rótulo e confirma igualdade.

Resultados por ciclo:

- Quadrado (4\to132\to388\to260\to4): os elementos 9 e 10 entram e saem uma vez; 8 permanece.
- Quadrado (4\to260\to772\to516\to4): os elementos 8 e 9 entram e saem uma vez; 10 permanece.
- Ciclo externo (4\to132\to388\to260\to772\to516\to4): a conservação é verificada para os três elementos.

As duas faces quadradas também são verificadas por remoção conjunta (B_j\cup B_k), mostrando que os dois caminhos dão o mesmo rótulo no vértice oposto.

## 4. Limite lógico

O fechamento de ciclos é uma condição necessária e um certificado de consistência global para rótulos vindos de coberturas. Entretanto, a conservação binária em ciclo é tautológica para qualquer função de rótulo bem definida nos vértices; ela não exclui isoladamente seis ou sete rótulos. A independência de caminho em quadrados também é consequência da operação de remover uniões de geradores.

Portanto, esta etapa **não melhora** o limite atual:
\[
5\leq\max|\mathcal M(C)|\leq7.
\]
Ela explicita quais dados locais precisam se compensar em ciclos e fornece uma auditoria reproduzível da testemunha existente.

## 5. Verificação

O script `scripts/verify_stage583cz3ah7_326_cycle_closure.py` importa o certificado exato AH.7.322, enumera ciclos simples do grafo essencial, calcula os balanços por elemento e verifica as duas faces quadradas. Os testes cobrem a enumeração dos ciclos, a conservação, a independência de caminho e a preservação da testemunha de cinco rótulos.

**Estado:** lema de conservação demonstrado; auditoria computacional incluída; nenhuma obstrução para seis ou sete rótulos foi obtida.

## 6. CI e homologação

A execução GitHub Actions [50034185749](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50034185749) concluiu com sucesso. O passo de verificação exata e os quatro testes automatizados terminaram sem falhas. A execução foi disparada pelo commit `f3dcfcf2c8dad9f47ef73a73377ee645334bab7f`, que contém o script, os testes, o workflow e este diário; as atualizações posteriores dos índices são documentais.

**AH.7.326 homologada pela CI.** A homologação refere-se à enumeração e à auditoria cíclica da testemunha AH.7.322, não a uma obstrução geral para seis ou sete rótulos.
