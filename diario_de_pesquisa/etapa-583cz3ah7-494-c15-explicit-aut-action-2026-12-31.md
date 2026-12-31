# Etapa 583-CZ.3-AH.7.494-C15 — ação explícita de Aut(A) sobre as classes de extensão

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7494_c15_explicit_aut_action.py\`

## 1. Modelo da ação

Escreva \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\). Módulo \(2A\), toda classe é um vetor \((x,e)\in\mathbb F_2^2\oplus\mathbb F_2^r\). Os automorfismos relevantes induzem matrizes em blocos
\[
\begin{pmatrix}P&0\\ C&Q\end{pmatrix},
\quad P\in GL_2(\mathbb F_2),\ Q\in GL_r(\mathbb F_2),\
C\in M_{r\times2}(\mathbb F_2).
\]
O bloco \(C\) vem dos homomorfismos da parte livre para a torção. A ação é \((x,e)\mapsto(Px,Qe+Cx)\).

## 2. Órbitas explícitas

- Se \(x\neq0\), \(P\) leva \(x\) a \(e_1\), e \(C\) pode ajustar \(e\) arbitrariamente. Há \(3\cdot2^r\) elementos nessa órbita.
- Se \(x=0\), o bloco \(C\) não atua; \(GL_r(\mathbb F_2)\) tem uma órbita para \(e=0\) e outra para \(e\neq0\), de tamanhos \(1\) e \(2^r-1\).

O verificador enumera efetivamente todos os \(P,Q,C\) para \(r=1,2\), aplica a ação e obtém os três tamanhos esperados.

## 3. Consequência e limite

A AH.493 é agora apoiada por uma ação matricial explícita, e não apenas por uma partição de rótulos. A classificação das órbitas permanece abstrata: nenhum dos cálculos identifica a classe de extensão que a geometria de \(M_i\) realiza.
