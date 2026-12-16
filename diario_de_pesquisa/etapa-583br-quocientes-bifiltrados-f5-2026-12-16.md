# Etapa 583-BR — quocientes associados à bifiltração monomial sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BQ, commit documental 5d864545911f00c3541e3ae1b5ac9a8684299911.  
**Estado:** homologada pela CI 49701702340, concluída com sucesso no commit de cálculo dbb8ce2c26808fff415a4e117d33ae999451fc71.

## 1. Objetivo

Para \(F_{i,j}=x^iy^jQ\), com \(x=a-1\), \(y=b-1\), investigar os quocientes associados
\[
G_{i,j}=F_{i,j}/(F_{i+1,j}+F_{i,j+1}),\qquad 0\leq i,j<5.
\]
Esses quocientes medem os novos graus de liberdade na posição \((i,j)\) da bifiltração.

## 2. Método exato

O módulo é reconstruído no quociente Fox de dimensão 1.579, sobre \(\mathbb F_5\). Para cada célula, o script calcula bases geradoras por colunas para \(F_{i,j}\), \(F_{i+1,j}\) e \(F_{i,j+1}\). A dimensão do quociente é obtida por
\[
\dim G_{i,j}=\dim F_{i,j}-\dim(F_{i+1,j}+F_{i,j+1}).
\]
A contenção das duas imagens sucessoras em \(F_{i,j}\) é verificada por estabilidade de posto. Também testamos, separadamente, se
\[
F_{i+1,j}\cap F_{i,j+1}=F_{i+1,j+1}.
\]
Não assumimos essa identidade a partir da Etapa BQ: ela é testada com postos exatos, incluindo a contenção do produto em cada sucessor.

## 3. Resultados

As matrizes de dimensões dos quocientes \(G_{i,j}\), das somas no denominador e das interseções sucessoras serão preenchidas após a CI gerar o certificado.

## 4. Limites

Os quocientes \(G_{i,j}\) constituem o objeto associado à bifiltração. Não se afirma que \(Q\) seja a soma direta desses quocientes, nem que a bifiltração determine uma decomposição canônica em submódulos. A análise permanece restrita ao módulo Fox calculado sobre \(\mathbb F_5\); não determina o radical de Jacobson de \(\mathbb F_5[S_5\times S_5]\), não classifica indecomponíveis e não decide pertencimento ao fecho normal.
