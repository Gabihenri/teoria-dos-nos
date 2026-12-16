# Etapa 583-BO — filtração de Loewy da restrição ao Sylow 5

**Data:** 16/12/2026  
**Base:** Etapa 583-BN, commit documental a7bc0a623a00658f90ea1309501824f90d0275b5.  
**Estado:** homologada pela CI 49700658379, concluída com sucesso no commit c0f7987cc73d957c8225aa6a6bfa5ab7e31a0350.

## 1. Objetivo

Determinar a filtração radical do módulo \(Q\), de dimensão 1.579, restringido a \(P=C_5\times C_5\), e calcular as dimensões das camadas de Loewy e do socle.

## 2. Identificação correta do radical

Como P é um 5-grupo finito e o campo é \(\mathbb F_5\), a álgebra \(\mathbb F_5[P]\) é local. Identificando os geradores cíclicos por \(a,b\), temos
\[
\mathbb F_5[P]\cong\mathbb F_5[x,y]/(x^5,y^5),
\quad x=a-1,\quad y=b-1.
\]
Seu radical de Jacobson é \(J=(x,y)\). Consequentemente, \(JQ=(a-1)Q+(b-1)Q\) é o radical do módulo restrito a P, e \(J^kQ\) pode ser obtido iterativamente aplicando \(a-1\) e \(b-1\) às bases de \(J^{k-1}Q\).

Esta identificação vale para a álgebra do subgrupo P. Não se transfere para a álgebra do grupo maior \(S_5\times S_5\).

## 3. Verificações

O script reconstrói o quociente Fox a partir da entrada arquivada, induz as duas ações cíclicas e verifica:
- nulipotência de ordem cinco dos operadores de aumento em todos os vetores da base;
- comutação dos dois operadores em todos os vetores da base;
- dimensões sucessivas da filtração até o termo zero;
- dimensão do socle como núcleo comum dos operadores.

## 4. Resultados homologados

A CI 49700658379 confirmou a sequência das dimensões das potências do radical:
[
dim J^kQ=(1579,1504,1360,1158,898,580,348,174,58,0),
quad 0leq kleq9.
]

As dimensões das camadas sucessivas (J^kQ/J^{k+1}Q) são:
[
(75,144,202,260,318,232,174,116,58).
]

Consequências:
- comprimento de Loewy: 9;
- dimensão do topo (Q/JQ): 75;
- dimensão do socle (operatorname{Soc}_P(Q)=ker(a-1)capker(b-1)): 86;
- postos dos operadores (a-1,b-1): 1.220 e 1.212;
- 3.158 verificações de nulipotência e 1.579 verificações de comutação.

A soma das dimensões das nove camadas é 1.579, igual à dimensão de Q. A sequência termina em (J^9Q=0), como também é compatível com ((x,y)^9=0) em (mathbb F_5[x,y]/(x^5,y^5)).

O topo de dimensão 75 coincide com os coinvariantes da Etapa BN; o socle de dimensão 86 coincide com os invariantes comuns. Esses números são dimensões de espaços distintos (cabeça e socle), não identificações canônicas entre eles.


## 5. Limites

A filtração calculada é a filtração radical do módulo considerado como \(\mathbb F_5[P]\)-módulo. Ela não é, por si, a filtração radical do módulo sobre \(\mathbb F_5[S_5\times S_5]\), não classifica todas as extensões para o grupo maior e não decide pertencimento ao fecho normal. Estudo em andamento; bibliografia preliminar; sem alegações de originalidade ou prioridade.
