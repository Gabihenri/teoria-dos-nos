# Etapa 583-CZ.3-AH.7.515-C15 — testemunhas explícitas de meia-relação para a 2-torção de \(H_1\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7515_c15_half_relator_torsion.py\`

## 1. Matriz de relações

Na abelianização da apresentação afim, usamos os cinco geradores \(T(e_1),\ldots,T(e_4),g\). A matriz de relações é
\[
B_i=\begin{pmatrix}H_i-I&-a_i\\0\ 0\ 0\ 0&2\end{pmatrix}.
\]
Uma coluna \(c\in\mathbb Z^5\) com \(B_ic=2z\) fornece uma testemunha de que a classe de \(z\) tem ordem dividindo dois em \(H_1\).

## 2. Testemunhas

As seguintes escolhas satisfazem exatamente \(B_ic=2z\):

- **M1:** \(c_1=(1,0,0,0,0)\), \(z_1=(-1,0,1,0,0)\); e \(c_2=(0,1,0,0,0)\), \(z_2=(0,-1,0,3,0)\).
- **M2:** \(c_1=(0,0,0,1,0)\), \(z_1=(0,1,0,-1,0)\).
- **M3:** \(c_1=(1,0,0,1,0)\), \(z_1=(-1,1,2,-1,0)\).

Cada \(z\) é não nulo módulo \(2\mathbb Z^5\), portanto não é duas vezes um vetor inteiro na cadeia de geradores. Com a forma de Smith já obtida em AH.491, os vetores selecionados representam os geradores das parcelas \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3.

## 3. Relação com a UCT de homologia

Em um complexo celular, uma relação \(\partial c=2z\), com \(z\) ciclo de grau um, produz um ciclo \(\bar c\) em grau dois com coeficientes \(\mathbb F_2\). Sua classe é a representante natural da parcela \(\operatorname{Tor}(H_1,\mathbb F_2)\) na sequência UCT, desde que \(c,z\) sejam realizados no complexo celular do espaço (ou transportados por um mapa de modelos que preserve a classe de \(H_1\)).

As testemunhas acima são obtidas na apresentação abelianizada. Elas certificam os dados algébricos de meia-relação, mas ainda não constituem, sem a realização celular e o mapa de comparação, ciclos geométricos completos de \(M_i\). Portanto não avaliamos aqui os cociclos cup nesses representantes.

**Demonstrado:** identidades inteiras \(B_ic=2z\) para os geradores de 2-torção indicados.

**Em aberto:** realização no complexo celular/bar de \(M_i\), comparação explícita com a UCT e avaliação dos cociclos cup.

Verificador: \`verificadores/ah7515_c15_half_relator_torsion.py\`.
