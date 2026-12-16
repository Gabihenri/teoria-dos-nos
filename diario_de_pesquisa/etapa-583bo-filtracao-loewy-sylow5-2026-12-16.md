# Etapa 583-BO — filtração de Loewy da restrição ao Sylow 5

**Data:** 16/12/2026  
**Base:** Etapa 583-BN, commit documental a7bc0a623a00658f90ea1309501824f90d0275b5.  
**Estado:** implementação publicada; resultados quantitativos aguardam CI.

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

## 4. Resultados

Dimensões das potências do radical, camadas de Loewy, comprimento, topo e socle serão preenchidos após a execução reprodutível da CI. Nenhum valor é antecipado.

## 5. Limites

A filtração calculada é a filtração radical do módulo considerado como \(\mathbb F_5[P]\)-módulo. Ela não é, por si, a filtração radical do módulo sobre \(\mathbb F_5[S_5\times S_5]\), não classifica todas as extensões para o grupo maior e não decide pertencimento ao fecho normal. Estudo em andamento; bibliografia preliminar; sem alegações de originalidade ou prioridade.
