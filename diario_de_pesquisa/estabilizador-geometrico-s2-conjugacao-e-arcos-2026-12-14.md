# Estabilizador geométrico de s₂ₙ e redução aos arcos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** estabilização geométrica refinada; ação graduada nos geradores ainda não calculada.

## 1. O elemento do grupo de mapeamento

Na identificação
\[
\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z),
\]
o twist horizontal que estamos estudando é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Ele fixa a inclinação zero. A Figura 5 de *Cosmetic operations and Khovanov multicurves* mostra \(s_2(0),s_4(0),s_6(0)\) na região superior da esfera e identifica o twist como aquele que intercambia os dois punctures inferiores. A legenda destaca que a invariância de \(r_n(0)\) não é visualmente aparente; para as curvas especiais, a separação geométrica em relação à região inferior do twist é visível.

A Figura 14 de *Thin links and Conway spheres* fornece a descrição geral dos lifts \(\widetilde s_{2n}(0)\), não apenas os três exemplos. A construção permite escolher o representante do twist com suporte numa vizinhança anular dos dois punctures inferiores, disjunta do representante superior de \(s_{2n}(0)\). Com essa escolha, o difeomorfismo é identidade numa vizinhança da curva. Portanto,
\[
D_0(s_{2n}(0))=s_{2n}(0)
\]
como curva imersa representada, e não apenas como classe livre. Esta é uma afirmação geométrica; não inclui uma afirmação sobre a parametrização de Khovanov.

## 2. Conjugação para a inclinação infinita

Com
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
J D_0 J^{-1}
=
D_\infty=
\begin{pmatrix}1&0\\-2&1\end{pmatrix},
\]
a curva \(s_{2n}(0)\) é transportada para \(s_{2n}(\infty)\), e \(D_\infty\) fixa geometricamente essa curva. Para \(n=1\), isso permite usar o modelo tipo D simetricamente bigraduado da Figura 7 de *Khovanov homology and strong inversions* como modelo geométrico de referência.

## 3. O ponto que permanece não trivial

A parametrização de Khovanov não é a curva isolada: ela é dada por dois arcos pontilhados. Os geradores são as interseções da curva com esses arcos; os caminhos entre interseções codificam os diferenciais. No recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), o puncture especial é representado por quadrados marcados e os arcos terminam nos vértices desses quadrados (Figura 13(d) e §6.1 de *Thin links and Conway spheres*).

Logo, mesmo quando \(D_\infty\) é identidade numa vizinhança de \(s_{2n}(\infty)\), ele pode mover os arcos parametrizadores. O conjunto de pontos de interseção da curva com os arcos originais pode diferir do conjunto de interseção com os arcos transportados. A identificação dos geradores precisa ser construída.

A fórmula local disponível é
\[
\delta(x')-\delta(x)=-2e(\varphi),
\]
para um domínio de conexão \(\varphi\). O suporte disjunto garante que os dados da curva não mudam, mas não implica que os domínios entre os arcos antigos e os novos tenham medida de Euler zero.

## 4. Redução algébrica para o caso n=1

Para \(s_2(\infty)\), a Figura 7 de *Khovanov homology and strong inversions* dá doze geradores e seus graus na normalização simétrica. O cálculo restante deve ser feito assim:

1. Fixar os dois arcos da parametrização de Khovanov no lift.
2. Aplicar \(D_\infty\) aos arcos, mantendo a curva fixa.
3. Listar, em ordem ao longo de cada arco, as interseções com \(s_2(\infty)\).
4. Construir a bijeção entre os doze geradores antigos e os novos.
5. Para cada par de geradores conectados, construir o domínio e calcular \(e(\varphi)\).
6. Conferir os rótulos \(S,D\) dos diferenciais e obter a graduação do morfismo.

Se os domínios mostrarem diferenças de graduação preservadas, o shift global será determinado comparando um gerador-base. Se os domínios produzirem diferenças incompatíveis, então a ação não será uma simples translação bigradual na identificação escolhida.

## 5. Conclusões e limites

**Estabelecido geometricamente:** o twist horizontal fixa \(s_{2n}(0)\), e seu conjugado fixa \(s_{2n}(\infty)\), com representante de suporte disjunto.

**Não estabelecido:** que o automorfismo induzido no modelo tipo D seja a identidade, que a graduação relativa seja preservada sob a identificação dos geradores, ou que o shift absoluto seja zero.

A igualdade geométrica da curva não é uma prova de igualdade dos complexos graduados com uma identificação específica dos geradores.

## 6. Referências

- Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, Figura 5, Definição 2.4, DOI 10.1007/s00208-023-02697-5.
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Figuras 13(d), 14 e §6.1, Lema 6.1, DOI 10.1112/S0010437X24007152.
- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Figura 7, DOI 10.2140/obs.2022.5.10.
