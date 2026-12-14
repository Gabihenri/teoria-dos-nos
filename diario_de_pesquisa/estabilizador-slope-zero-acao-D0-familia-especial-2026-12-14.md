# Estabilizador do slope zero e ação de D₀ na família especial — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo algébrico demonstrado; conclusões geométricas limitadas explicitamente.

## 1. Convenção matricial

Em §5.3 de Kotelskiy–Watson–Zibrowius, uma matriz
\[
M=\begin{pmatrix}q&r\\p&s\end{pmatrix},\qquad qs-pr=1,
\]
age no pillowcase e leva retas de slope zero a retas de slope \(p/q\). O grupo de mapping classes que fixa o puncture especial é identificado com \(\mathrm{PSL}(2,\mathbb Z)\).

A transformação em estudo é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Logo \((q,r,p,s)=(1,2,0,1)\), e o slope zero permanece zero.

## 2. Cálculo completo do estabilizador de zero

Seja
\[
M=\begin{pmatrix}q&r\\p&s\end{pmatrix}\in\mathrm{SL}(2,\mathbb Z).
\]
A condição de preservar o slope zero é \(p/q=0\), portanto \(p=0\). A condição de determinante dá
\[
qs=1.
\]
Como \(q,s\in\mathbb Z\), temos \(q=s=1\) ou \(q=s=-1\). Em \(\mathrm{PSL}(2,\mathbb Z)\), as duas matrizes diferem apenas pelo sinal global. Assim, todo elemento do estabilizador tem representante único da forma
\[
M_r=\begin{pmatrix}1&r\\0&1\end{pmatrix},\qquad r\in\mathbb Z.
\]
A multiplicação satisfaz \(M_rM_t=M_{r+t}\). Portanto
\[
\operatorname{Stab}_{\mathrm{PSL}(2,\mathbb Z)}(0)
=\left\{\begin{pmatrix}1&r\\0&1\end{pmatrix}:r\in\mathbb Z\right\}
\cong\mathbb Z.
\]
Em particular,
\[
D_0=M_2=M_1^2.
\]

## 3. O que esse cálculo prova — e o que não prova

O cálculo prova que \(D_0\) pertence ao estabilizador do slope zero. Porém, esse estabilizador é infinito e contém elementos não triviais. Logo, a informação “slope zero” não determina a órbita de uma curva imersa sob o estabilizador.

Em particular, da igualdade de slopes
\[
\operatorname{slope}(D_0(s_{2n}(0)))=0
\]
não se pode deduzir
\[
D_0(s_{2n}(0))\simeq s_{2n}(0)
\]
para \(n>1\). Seria necessário comparar as classes de homotopia livre/regular homotopia das imersões, e, para o problema graduado, também os dados de graduação.

## 4. Caso simples n=1

A Figura 14(a) mostra \(s_2(0)\) como curva simples que separa o puncture especial e um puncture não especial dos outros dois. A torção de Dehn \(D_0\) é realizada em torno dessa mesma classe essencial de separação 2+2 (equivalentemente, em torno da curva que envolve o par inferior).

Uma torção de Dehn pode ser representada por um difeomorfismo suportado em um anel que fixa pontualmente o núcleo do anel. Escolhendo esse núcleo como representante de \(s_2(0)\), concluímos:
\[
D_0(s_2(0))=s_2(0)
\]
para esse representante, e portanto a classe geométrica não graduada é fixa.

Essa conclusão é específica da curva simples. Não se estende às curvas imersas \(s_{2n}(0)\), \(n>1\), apenas pelo fato de terem slope zero.

## 5. Consequência para a investigação graduada

O resultado atual não fornece uma identificação dos dois arcos parametrizadores da construção de Khovanov, nem uma correspondência entre seus pontos de interseção com \(s_2(0)\). A fórmula
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
só pode ser aplicada depois de identificar os domínios de conexão correspondentes. Portanto, não se conclui equivalência bigraduada de grau zero nem shift absoluto.

## 6. Próximo teste geométrico necessário

Para \(n>1\), deve-se representar explicitamente uma imersão \(s_{2n}(0)\) no recobrimento, aplicar \(D_0\) ao caminho parametrizado e comparar:
1. a classe de homotopia livre no quatro-punctured sphere;
2. a regular homotopia da imersão, incluindo a ordem dos cruzamentos;
3. a correspondência de interseções com os dois arcos parametrizadores;
4. os domínios e suas medidas de Euler, antes de comparar graduações.

Apenas igualdade de slope, de homologia no toro auxiliar ou de transformação de deck não substitui esses testes.

## 7. Referências primárias

- A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.3, Figura 14 e §6.1. https://doi.org/10.1112/S0010437X24007152
- C. B. Zibrowius, *On symmetries of peculiar modules*, Observation 3.2 e Figura 17. https://arxiv.org/abs/1909.04267

## Conclusão

**Demonstrado:** o estabilizador de slope zero em \(\mathrm{PSL}(2,\mathbb Z)\) é isomorfo a \(\mathbb Z\), e \(D_0\) é seu elemento \(M_2\); a curva simples \(s_2(0)\) é fixa como classe geométrica não graduada.

**Não demonstrado:** fixação das curvas imersas \(s_{2n}(0)\), para \(n>1\), ou equivalência bigraduada de grau zero.

Este resultado refina o registro anterior: preservação de slope é condição necessária, mas insuficiente para invariância de curvas imersas.
