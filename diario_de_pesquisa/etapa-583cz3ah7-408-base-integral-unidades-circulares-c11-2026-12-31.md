# Etapa 583-CZ.3-AH.7.408 — base integral de unidades circulares em C11

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo

Fechar a lacuna da etapa 407: verificar se \(\alpha_1,\ldots,\alpha_4\) geram o grupo completo de unidades circulares reais de \(K^+=\mathbb Q(\zeta_{11}+\zeta_{11}^{-1})\).

Pela etapa 407, \(h(K^+)=1\), e pelo teorema do índice das unidades circulares para condutor primo, o grupo de unidades circulares tem índice 1 no grupo de unidades reais. Resta comparar explicitamente os geradores.

## 2. Geradores circulares padrão

Ponha \(\zeta=\zeta_{11}\) e, para \(a=2,3,4,5\), defina
\[
\varepsilon_a=
\frac{\zeta^{a/2}-\zeta^{-a/2}}
{\zeta^{1/2}-\zeta^{-1/2}},
\]
onde os expoentes \(1/2\) são interpretados módulo 11 (isto é, \(1/2\equiv6\pmod{11}\)). Esses são os quatro geradores circulares padrão do subcampo real, módulo \(\{\pm1\}\).

Com \(\alpha_k=\zeta^k+\zeta^{-k}\), identidades exatas em \(\mathbb Z[\zeta]\) dão:
\[
\alpha_1=-\varepsilon_2\varepsilon_4^{-1},
\]
\[
\alpha_2=-\varepsilon_3\varepsilon_4^{-1},
\]
\[
\alpha_3=-\varepsilon_5^{-1},
\]
\[
\alpha_4=-\varepsilon_3^{-1}\varepsilon_5.
\]
Os sinais são irrelevantes módulo \(\{\pm1\}\).

## 3. Matriz de mudança de geradores

Nas coordenadas multiplicativas da base \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5)\), as colunas correspondentes a \((\alpha_1,\alpha_2,\alpha_3,\alpha_4)\) formam
\[
M=
\begin{pmatrix}
-1&0&0&0\\
0&1&0&-1\\
1&-1&0&0\\
0&0&-1&1
\end{pmatrix}.
\]
O determinante é
\[
\boxed{\det M=1}.
\]
Logo \(M\in GL_4(\mathbb Z)\): os dois conjuntos geram exatamente o mesmo reticulado de unidades, sem índice residual.

## 4. Conclusão para o grupo de Whitehead

Combinando:
1. \(h(K^+)=1\) (etapa 407);
2. o teorema do índice das unidades circulares para condutor primo;
3. a mudança unimodular explícita acima;

concluímos que \(\alpha_1,\alpha_2,\alpha_3,\alpha_4\) formam uma base integral de \(\mathcal O_{K^+}^{\times}/\{\pm1\}\), e portanto a base residual correspondente de \(\operatorname{Wh}(C_{11})\).

Assim, a expressão da etapa 406 fornece agora coordenadas integrais definitivas:
\[
\boxed{\tau(f)=(2,1,1,1)_{\alpha}}
\]
na base \(([\alpha_1],[\alpha_2],[\alpha_3],[\alpha_4])\).

Na base circular \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5)\), a expressão é obtida pela matriz acima:
\[
\boxed{\tau(f)=(-2,1,-1,0)_{\varepsilon}}
\]
(módulo sinais e com a convenção de torsão fixada nas etapas 403–405).

**Correção de apresentação:** as coordenadas \((2,3,4,1)\) da etapa 406 eram coordenadas em uma base do sub-reticulado descrito pela congruência residual, não a base integral final escolhida. A base integral \((\alpha_1,\ldots,\alpha_4)\) torna a descrição mais direta; ambas as representações referem-se à mesma classe.

## 5. Verificação computacional

O verificador \`simulacoes/torcao_whitehead_lens_11.py\` verifica por aritmética polinomial exata módulo \(\Phi_{11}\):
- as quatro identidades entre \(\alpha_k\) e \(\varepsilon_a\);
- a matriz inteira de mudança;
- \(\det M=1\);
- a transformação da torção para coordenadas \((-2,1,-1,0)\).

Não foi executada CI remota. A afirmação de que os \(\varepsilon_a\) são geradores circulares padrão e a aplicação do teorema de índice são entradas teóricas, explicitamente separadas das verificações computacionais.

## 6. Estado epistemológico

- Número de classes \(h(K^+)=1\): demonstrado na etapa 407.
- Índice das unidades circulares no grupo de unidades reais: 1, pelo teorema para condutor primo.
- Mudança entre \(\varepsilon_a\) e \(\alpha_k\): identidades algébricas exatas.
- Determinante da mudança: 1, cálculo inteiro exato.
- Base integral de unidades reais e de \(\operatorname{Wh}(C_{11})\): estabelecida.
- Coordenadas da torção: \((2,1,1,1)\) na base \(\alpha\), ou \((-2,1,-1,0)\) na base \(\varepsilon\).

## Referências

- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, capítulos sobre unidades circulares e índice de unidades.
- J. Neukirch, *Algebraic Number Theory*, teorema de Minkowski.
- Davis e Kirk, *Lecture Notes in Algebraic Topology*, §11.6, para a construção do mapa e a convenção de torção.
