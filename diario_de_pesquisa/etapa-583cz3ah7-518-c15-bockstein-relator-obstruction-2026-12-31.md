# Etapa 583-CZ.3-AH.7.518-C15 — obstruções explícitas de Bockstein nos reladores afins

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7518_c15_bockstein_relator_obstruction.py\`

## 1. Objetivo

A AH.508 determinou os postos de \(Sq^1\), mas não os representantes das obstruções. Aqui escolhemos as bases de caracteres módulo dois da AH.514 e levantamos cada valor de gerador para \(0\) ou \(1\) em \(\mathbb Z\). Calculamos a obstrução a que esse levantamento seja um cociclo integral, avaliando-o nos cinco reladores da apresentação afim.

## 2. Fórmula

Se \(\chi=(\mu,e)\) é um caráter módulo dois, a soma integral do levantamento nos quatro reladores de conjugação é
\[
\Delta_j(\chi)=\mu(e_j)-\mu(H_ie_j),
\]
e no relator quadrático é
\[
\Delta_5(\chi)=2e-\mu(a_i).
\]
Pelas relações de invariância módulo dois, todos os \(\Delta_j\) são pares. A redução
\[
b_j(\chi)=\Delta_j(\chi)/2\pmod2
\]
é a obstrução de Bockstein no 2-esqueleto da apresentação.

## 3. Resultados

A execução imprime, para cada modelo, uma matriz com linhas correspondentes aos caracteres na ordem AH.514 e colunas correspondentes aos quatro reladores de conjugação e ao relator quadrático. O posto é calculado exatamente em \(\mathbb F_2\).

Essas matrizes são representantes de cochain-level da obstrução de levantamento. Elas não são automaticamente coordenadas em uma base de \(H^2(M_i;\mathbb F_2)\): o 2-esqueleto de uma apresentação não é, em geral, um complexo celular completo do espaço, e as relações de grau três e quatro podem impor identificações adicionais. Portanto, os postos dessas matrizes não substituem os postos globais de \(Sq^1\) homologados na AH.508.

**Demonstrado:** fórmulas e valores explícitos da obstrução nos reladores da apresentação.

**Em aberto:** transportar as obstruções para uma base global de \(H^2(M_i;\mathbb F_2)\) por uma resolução celular/bar comparada.

Verificador: \`verificadores/ah7518_c15_bockstein_relator_obstruction.py\`.


## 4. Matrizes explícitas obtidas

Na ordem de caracteres da AH.514, as matrizes de obstrução (linhas = caracteres; colunas = quatro reladores de conjugação e o relator quadrático) são:

\[
M1:\begin{pmatrix}
0&0&0&0&1\\
0&0&0&0&0\\
1&0&0&0&0\\
0&1&0&0&0
\end{pmatrix},\quad
M2:\begin{pmatrix}
1&0&0&0&0\\
0&0&0&0&1\\
0&0&0&1&0
\end{pmatrix},
\]
\[
M3:\begin{pmatrix}
1&0&0&1&0\\
1&0&0&1&1\\
0&0&0&1&0
\end{pmatrix}.
\]
As linhas são os valores \(\Delta_j/2\bmod2\). Elas mostram explicitamente quais reladores detectam o levantamento de cada caráter. Não se interpreta o posto dessas matrizes como posto global de \(Sq^1\): isso exigiria a comparação com o complexo celular completo e as relações entre 2-células.
