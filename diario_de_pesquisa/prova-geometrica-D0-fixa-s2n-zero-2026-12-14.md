# Prova geométrica: D₀ fixa s₂ₙ(0) como curva não graduada — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** demonstrado para a classe geométrica não graduada, usando a identificação explícita da meia-torção na fonte primária. A ação graduada continua em aberto.

## 1. Identificação da matriz como quadrado de meia-torção

Na convenção de Zibrowius, *On symmetries of peculiar modules* (arXiv:1909.04267), Observation 3.2, os geradores de \(\mathrm{SL}(2,\mathbb Z)\)
\[
A=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
B=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\]
induzem, respectivamente, as meias-torções \(\tau_1\) e \(\tau_2\) da esfera quatro-pontuada. A Figura 17 identifica \(\tau_2\) com a meia-torção dos punctures inferiores 2 e 3, mantendo o puncture especial 1 fixo.

Como
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}
=B^2,
\]
a classe de mapping class de \(D_0\) é \(\tau_2^2\), isto é, a torção de Dehn completa ao redor de uma curva simples que envolve os punctures 2 e 3. O sentido positivo é o determinado pela matriz \(B^2\); a identificação do suporte independe da escolha de representante isotópico.

## 2. Separação topológica em s₂ₙ(0)

Na Figura 14 de *Thin links and Conway spheres*, as curvas especiais \(s_{2n}(0)\) são desenhadas na região superior da esfera, envolvendo o puncture especial \(*\) e o puncture superior adjacente. Para \(n=1\), a curva é \(s_2(0)\). Os punctures 2 e 3 estão na região inferior, do outro lado do equador.

Escolha uma curva simples \(C\) que separa o par inferior \(\{2,3\}\) do par superior \(\{*,4\}\), isotópica ao equador desenhado na Figura 14(a). Seja \(A\) um anel suficientemente estreito em torno de \(C\), contendo os punctures 2 e 3 no disco que ele delimita, mas disjunto da imagem escolhida de \(s_{2n}(0)\). O twist \(\tau_2^2\) admite representante com suporte em tal anel (ou em um anel equivalente após escolher o disco que envolve o par inferior).

Como
\[
A\cap s_{2n}(0)=\varnothing,
\]
esse representante de \(D_0\) age como identidade em uma vizinhança da curva. Consequentemente,
\[
D_0(s_{2n}(0))=s_{2n}(0)
\]
como curva imersa não graduada, ponto a ponto para esse representante.

Em particular,
\[
D_0(s_2(0))=s_2(0)
\]
na classe geométrica não graduada.

## 3. Alcance e hipóteses da prova

O argumento usa dois dados independentes e verificáveis:
1. a identificação matricial \(D_0=B^2=\tau_2^2\) e a identificação de \(\tau_2\) como meia-torção do par inferior 2,3 (Zibrowius, Observation 3.2 e Figura 17);
2. a separação visual/topológica entre a curva especial superior \(s_{2n}(0)\) e o par inferior 2,3 (Kotelskiy–Watson–Zibrowius, Figura 14).

A prova estabelece a ação na classe de isotopia não graduada da curva. Não estabelece:
- que os arcos pontilhados da parametrização Khovanov sejam fixados;
- que a bijeção de geradores definida por esses arcos seja a identidade;
- que os domínios de conexão relevantes sejam preservados;
- que a graduação bigraduada tenha shift zero;
- que exista um automorfismo graduado de grau zero do tipo D escolhido.

Em particular, a naturalidade da multicurva sob mapping classes compara o tangle transformado com a curva transformada. A conclusão geométrica acima não substitui uma identificação graduada do tangle com ele próprio.

## 4. Consequência para a pergunta central

A parte geométrica da pergunta sobre \(s_2(0)\) está resolvida: \(D_0\) fixa a curva não graduada, pois é representável por twist com suporte disjunto dela.

O problema restante é puramente mais fino: calcular a ação induzida na parametrização graduada. Para isso, é necessário transportar os dois arcos pontilhados, identificar as interseções com \(s_2(0)\), e comparar os domínios e suas medidas de Euler. A fórmula disponível continua sendo
\[
\delta(y)-\delta(x)=-2e(\varphi).
\]
Ela deve ser aplicada aos domínios efetivamente identificados, não inferida apenas da fixação geométrica da curva.

## 5. Referências primárias

1. C. B. Zibrowius, *On symmetries of peculiar modules or δ-graded link Floer homology is mutation invariant*, arXiv:1909.04267, Observation 3.2 e Figura 17. A matriz \(B=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) induz a meia-torção \(\tau_2\); seu quadrado é \(D_0\).
   https://arxiv.org/abs/1909.04267

2. A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), 1467–1524, §5.3, Figura 14 e §6.1.
   https://doi.org/10.1112/S0010437X24007152

## Conclusão

**Resultado demonstrado:** \(D_0\) fixa \(s_2(0)\), e na verdade a família \(s_{2n}(0)\), como curvas imersas não graduadas, porque \(D_0\) é a torção de Dehn ao redor do par inferior de punctures e as curvas especiais estão na região superior, com suporte disjunto.

**Em aberto:** a ação nos arcos parametrizadores e a graduação. Não se conclui shift absoluto zero nem equivalência bigraduada de grau zero.
