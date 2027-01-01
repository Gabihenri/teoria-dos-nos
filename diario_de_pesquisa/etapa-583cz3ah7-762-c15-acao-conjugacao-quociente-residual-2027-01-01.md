# AH.7.762-C15 — ação por conjugação no quociente residual

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53127179729`; job `verify` e etapa `Verify residual conjugation action` concluídos com sucesso).

## Objeto

Quando \(\dim W=1\), a AH.761 identifica
\[
C_0/\Gamma(2)\cong C_2^3.
\]
A AH.762 calcula a ação induzida por conjugação dos levantamentos
de elementos de \(G\) nesse quociente finito.

## Método

Cada levantamento admissível tem, módulo 2, matriz central em blocos
\[
C=\begin{pmatrix}B&F\\0&U\end{pmatrix}.
\]
Os elementos do quociente residual são representados pelas matrizes
\[
X=\begin{pmatrix}I&F_0\\0&U_0\end{pmatrix},
\quad U_0|_W=I,\quad F_0|_W=0.
\]
O verificador calcula \(CXC^{-1}\) para todos os elementos residuais
e todos os levantamentos centrais admissíveis. Testa também que a
permutação induzida é independente da escolha do levantamento,
como esperado porque duas escolhas diferem por um elemento de
\(C_0\), cujo quociente residual é abeliano.

Se \(\dim W=2\), o quociente residual é trivial e a ação induzida
também é trivial.

## Limites

A ação no quociente finito \(C_0/\Gamma(2)\) não determina a ação
por conjugação sobre o subgrupo infinito \(\Gamma(2)\). Assim,
esta etapa não decide a extensão integral
\(1\to C_0\to E/H\to G\to1\), nem a cisão da extensão completa.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
Workflow: `.github/workflows/ah7762-c15-residual-conjugation-action.yml`.


## Resultado da enumeração

Para todos os casos com dim(W)=1 (M1, k=1,...,8; M2/M3, k=2,...,8), a imagem da ação em C0/Gamma(2) tem ordem 6 e distribuição de ordens 1:1, 2:3, 3:2. Portanto, a imagem é isomorfa a S3. A ação é independente da escolha de levantamento central. Nos casos M2/M3 com k=1, o quociente residual é trivial.

CI: run `53127179729`, sucesso; o verificador confirma fechamento da imagem e a distribuição de ordens em todos os parâmetros examinados.
