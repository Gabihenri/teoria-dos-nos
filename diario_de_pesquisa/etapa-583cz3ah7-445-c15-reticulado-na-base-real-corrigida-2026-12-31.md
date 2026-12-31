# Etapa 583-CZ.3-AH.7.445-C15 — tradução do reticulado de levantamentos para a base real corrigida

**Data:** 31/12/2026  
**Branch:** `main`

## 1. Motivação e correção de coordenadas

As etapas AH.7.440–441 classificaram levantamentos para a família antiga \((\eta_2,\eta_4,u_5)\). A AH.7.443-C15 demonstrou que a base integral correta de unidades reais é
\[
(\xi_2,\xi_4,u_5),\qquad \eta_2=\xi_2^2,\quad \eta_4=\xi_4^2.
\]
Portanto, não é legítimo transportar os índices anteriores sem transformar as coordenadas. Esta etapa faz essa transformação e registra exatamente o que já decorre das etapas homologadas, sem alegar classificação além da família efetivamente testada.

## 2. Condição transportada

Na família antiga, a AH.7.441-C15 provou que, permitindo ajustes independentes por raízes da unidade, existe levantamento integral se e somente se
\[
c+2a\equiv0\pmod8
\]
para os alvos \(\eta_2^a\eta_4^b u_5^c\); a direção \(b\) era livre.

Escrevendo agora um elemento da base real corrigida como
\[
\xi_2^A\xi_4^B u_5^C,
\]
a parte coberta pela família antiga corresponde a \(A=2a\) e \(B=2b\). A condição transforma-se em
\[
\boxed{A\equiv0\pmod2,\quad B\equiv0\pmod2,\quad C+A\equiv0\pmod8.}
\]
Esta é uma condição necessária e suficiente **dentro da subfamília de expoentes pares nas duas direções \(\xi_2,\xi_4\)**. A AH.7.441 não classificou expoentes ímpares de \(A\) ou \(B\), e esta etapa não amplia indevidamente seu alcance.

## 3. Reticulado certificado e índice

O subreticulado transportado é
\[
L_{\rm even}
=\{(A,B,C)\in\mathbb Z^3:
A\equiv B\equiv0\pmod2,\ C+A\equiv0\pmod8\}.
\]
Uma base explícita é
\[
\boxed{(2,0,6),\quad(0,2,0),\quad(0,0,8).}
\]
O determinante da matriz dessas colunas tem valor absoluto
\[
\boxed{[\mathbb Z^3:L_{\rm even}]=32.}
\]
Este índice é relativo à base integral corrigida \((\xi_2,\xi_4,u_5)\), e não deve ser confundido com o índice 8 do reticulado ajustado na família antiga \((\eta_2,\eta_4,u_5)\).

## 4. Levantamentos unitários já certificados

Os geradores do subreticulado têm levantamentos unitários:

1. \((2,0,6)\): o levantamento canônico da AH.7.441 para \((a,c)=(1,6)\), com ajuste de sinal no componente \(\Phi_{15}\), tem avaliações
\[
(1,1,1,-\eta_2u_5^6)=
(1,1,1,-\xi_2^2u_5^6).
\]
O verificador AH.7.441 exibe o polinômio e seu inverso integral.

2. \((0,2,0)\): \(\eta_4=\xi_4^2\) tem o levantamento unitário \(U_4=\eta_4-N\) da AH.7.436.

3. \((0,0,8)\): o levantamento de \(u_5^8\) e seu inverso integral estão certificados na AH.7.440.

Produtos e potências desses levantamentos realizam todos os elementos de \(L_{\rm even}\).

## 5. Limite explícito

Não se conclui que \(L_{\rm even}\) seja o reticulado completo de expoentes na base corrigida. Permanecem por testar alvos com \(A\) ímpar e/ou \(B\) ímpar, inclusive ajustes independentes por raízes da unidade. Em particular, a compatibilidade interna de \(\xi_4\) em \(D=\mathbb F_{25}\) observada na AH.7.444 não basta, sozinha, para produzir um levantamento global em \(R\): ainda é preciso satisfazer simultaneamente a colagem externa com o bloco \(A\).

Também não se identifica este reticulado de levantamentos com \(\operatorname{Wh}(C_{15})\). O quociente por unidades triviais \(\pm t^j\), as colagens internas de \(K_1\) e as coordenadas da torção continuam a exigir análise própria.

## 6. Encadeamento editorial

Esta etapa corrige a linguagem e os índices das etapas AH.7.439–441 quando expressos na base real. O índice 16 permanece correto para o subreticulado normalizado na família antiga; o índice 8 permanece correto para a família antiga com ajustes por raízes. Na base integral corrigida, o subreticulado par correspondente tem índice 32. Nenhuma dessas três afirmações é, sem argumento adicional, o índice do reticulado completo de levantamentos na base corrigida.

Não se faz alegação de originalidade ou prioridade.
