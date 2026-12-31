# Etapa 583-CZ.3-AH.7.409 — correção da transformação de coordenadas em C11

**Data:** 31/12/2026  
**Escopo:** correção algébrica pontual da etapa 408; nenhuma etapa anterior foi reexecutada.

## 1. Motivo da correção

Na etapa 408, a matriz de mudança de base foi registrada corretamente, mas o produto matricial usado para converter as coordenadas da torção foi calculado incorretamente na apresentação e no teste final do script.

A matriz, cujas colunas são as coordenadas de \(\alpha_1,\ldots,\alpha_4\) na base \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5)\), é
\[
M=
\begin{pmatrix}
-1&0&0&0\\
0&1&0&-1\\
1&-1&0&0\\
0&0&-1&1
\end{pmatrix}.
\]
As coordenadas da torção na base \(\alpha\) são
\[
v_\alpha=(2,1,1,1)^T.
\]
Logo, por multiplicação direta,
\[
Mv_\alpha=
\begin{pmatrix}
-2\\0\\1\\0
\end{pmatrix}.
\]

## 2. Resultado corrigido

A coordenada correta na base circular é, portanto,
\[
\boxed{\tau(f)=(-2,0,1,0)_\varepsilon}.
\]
O vetor anteriormente publicado \((-2,1,-1,0)\) estava errado. A matriz e seu determinante não mudam:
\[
\det M=1.
\]
Assim, permanece válida a conclusão de que a mudança de geradores é unimodular e que as duas famílias definem a mesma base integral (módulo sinais).

## 3. Atualização do verificador

O teste final em \`simulacoes/torcao_whitehead_lens_11.py\` foi corrigido para exigir exatamente
\[
M(2,1,1,1)^T=(-2,0,1,0)^T.
\]
Não se declara execução integral do script nem CI remota nesta etapa. A correção é uma multiplicação matricial explícita, verificável diretamente.

## 4. Estado

- Base integral: permanece estabelecida sob as hipóteses teóricas explicitadas na etapa 408.
- Coordenadas na base \(\alpha\): \((2,1,1,1)\).
- Coordenadas na base \(\varepsilon\): \((-2,0,1,0)\).
- Determinante da mudança: \(1\).
- Correção registrada sem repetir as demonstrações das etapas 405–408.
