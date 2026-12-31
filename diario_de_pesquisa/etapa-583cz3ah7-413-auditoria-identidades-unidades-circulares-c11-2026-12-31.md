# Etapa 583-CZ.3-AH.7.413 — auditoria exata das identidades circulares em C11

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Escopo e não repetição

Esta etapa revisa somente as identidades de unidades e a conversão de coordenadas das etapas 408–409. Não reexecuta o mapa de cadeia (405), a identidade ciclotômica (406) nem o argumento de Minkowski (407). O arquivo verificador existente foi inspecionado; não se afirma execução integral dele nem CI remota.

## 2. Convenção exata

Com `t^11=1`, `Phi_11(t)=1+t+...+t^10`, `zeta=zeta_11` e
[
\varepsilon_a=\frac{\zeta^{6a}-\zeta^{-6a}}{\zeta^6-\zeta^{-6}},
\quad a=2,3,4,5,
\qquad \alpha_k=\zeta^k+\zeta^{-k},
]
a redução exata em `Z[t]/(Phi_11)` confirma:
[
\begin{aligned}
\alpha_1&=\varepsilon_2^{-1}\varepsilon_4,\\
\alpha_2&=-\varepsilon_3\varepsilon_4^{-1},\\
\alpha_3&=-\varepsilon_5^{-1},\\
\alpha_4&=-\varepsilon_3^{-1}\varepsilon_5.
\end{aligned}
]
A primeira identidade, portanto, **não** contém o sinal negativo nem a ordem invertida que constavam na redação original da etapa 408. As outras três identidades estão corretas.

## 3. Matriz e coordenadas

As colunas são os expoentes de \(\alpha_1,\ldots,\alpha_4\) na ordem \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5)\):
[
M=\begin{pmatrix}
-1&0&0&0\\
0&1&0&-1\\
1&-1&0&0\\
0&0&-1&1
\end{pmatrix},
\qquad \det M=1.
]
Logo a mudança é unimodular. Mantida a expressão da torção \(v_\alpha=(2,1,1,1)^T\), a multiplicação direta dá
[
Mv_\alpha=(-2,0,1,0)^T.
]
Assim, as coordenadas são \((2,1,1,1)\) na base \(\alpha\) e \((-2,0,1,0)\) na base \(\varepsilon\). O vetor \((-2,1,-1,0)\) que apareceu na versão inicial da etapa 408 é incorreto; a etapa 409 já havia corrigido esse produto matricial.

## 4. Verificação independente

A redução polinomial exata das quatro identidades acima retornou igualdade zero em cada caso. O determinante da matriz é 1 e o produto matricial foi recalculado diretamente. O bloco já existente em `simulacoes/torcao_whitehead_lens_11.py` usa precisamente os quatro vetores de expoentes acima e testa a imagem `(-2,0,1,0)`; sua primeira asserção compara \(\alpha_1\) com \(\varepsilon_2^{-1}\varepsilon_4\), sem sinal negativo.

## 5. Estado epistemológico

- Identidades de unidades: verificadas exatamente no anel ciclotômico.
- Mudança de geradores: unimodular, determinante 1.
- Conversão da torção: corrigida e confirmada.
- O argumento de classe número e o teorema de índice permanecem os fundamentos teóricos da identificação da base completa, conforme a etapa 407.
- Nenhuma CI remota ou execução integral do script é alegada.

**Efeito documental:** esta auditoria corrige a redação da etapa 408. A etapa 409 já contém o vetor circular correto; não é necessário reescrever nem repetir seus cálculos.
