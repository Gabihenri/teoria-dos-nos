# Modelo algébrico explícito para s₂ e graduação simétrica — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** modelo de referência documentado; ação graduada do twist horizontal ainda não calculada.

## 1. Exemplo concreto encontrado na literatura

Kotelskiy–Watson–Zibrowius, *Khovanov homology and strong inversions*, Example 2.1, descreve o tangle \(T_2\) da Figura 5: sua multicurva \(\widetilde{\mathrm{Kh}}(T_2)\) contém a componente especial \(s_2(\infty)\) e a componente racional \(r_1(4)\). Logo, existe um tangle efetivo cuja multicurva contém \(s_2\), e não precisamos começar por uma curva abstrata sem realização.

A fonte também explica que a multicurva é obtida do tipo D sobre a álgebra \(\mathcal B\), e que os geradores são as interseções com os dois arcos parametrizadores. Caminhos entre interseções codificam os diferenciais. Referência: *Observations in Mathematics* 5 (2022), artigo 10, §§2–3, DOI 10.2140/obs.2022.5.10.

## 2. Tipo D de s₂(∞)

A Figura 7 da fonte fornece o tipo D simetricamente bigraduado para \(s_2(\infty)\). Há doze geradores, organizados em duas linhas. Os graus \((q,h)\) indicados são:

Linha superior:
\[
(-5,-3),\ (-4,-2),\ (-2,-1),\ (0,0),\ (2,1),\ (3,2).
\]

Linha inferior:
\[
(-3,-2),\ (-2,-1),\ (0,0),\ (2,1),\ (4,2),\ (5,3).
\]

As setas horizontais são rotuladas, em ordem, por \(S,D,S^2,D,S\); há ainda setas verticais \(D\) entre os geradores extremos das duas linhas. A figura e o texto explicam que os rótulos \(S,D\) são elementos da álgebra \(\mathcal B\), com
\[
q(S)=-1,\qquad q(D)=-2,\qquad h(S)=h(D)=0.
\]
Os diferenciais preservam \(q\) e aumentam \(h\) em uma unidade; a graduação dos pontos de Floer é lida dos morfismos correspondentes.

O artigo fixa a normalização simétrica exigindo extremos homológicos \(\pm3\) e quânticos \(\pm5\) para \(n=1\). Para \(s_{2n}\), a figura/texto generaliza os extremos para \(\pm(2n+1)\) em \(h\) e \(\pm(4n+1)\) em \(q\).

## 3. Cálculo independente de Floer como teste de consistência

O Lema 2.3 calcula, para o arco \(a(0)\),
\[
\mathrm{HF}(a(0),s_2(\infty))
\cong q^0\delta^{-1/2}h^{1/2}V_\chi,
\]
onde \(V_\chi\) tem quatro geradores em graduação \(\delta=0\), com graus quânticos \(-5,-1,1,5\).

A prova dá o procedimento concreto: escolher o gerador-base \(x={}^0\!\bullet_0\), seguir um caminho até o ponto de interseção, homotopá-lo relativamente aos arcos parametrizadores para a fronteira do puncture especial e ler o rótulo correspondente \(1,S,D\). Então:
\[
h(\bullet)=h(y)-h(x),\qquad
q(\bullet)=q(y)-q(x)+q(\gamma),\qquad
\delta+h=\tfrac12q.
\]
Isso é um teste reproduzível do tipo D e dos rótulos, mas é um cálculo de Floer com um arco, não o cálculo da ação do twist sobre \(s_2(0)\).

## 4. Relação com o problema do twist horizontal

A família-alvo do nosso problema é \(s_{2n}(0)\), e o twist é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Uma mudança de inclinação que leva slope 0 a slope infinito pode ser representada por
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Na convenção matricial da literatura, a conjugação correspondente é
\[
J D_0 J^{-1}=\begin{pmatrix}1&0\\-2&1\end{pmatrix}.
\]
Assim, o problema em coordenadas de slope infinito é estudar a ação do parabolico conjugado, não aplicar sem justificativa a matriz original ao tipo D da Figura 7.

A fonte fornece o tipo D e a graduação simétrica de \(s_2(\infty)\), mas não fornece a cadeia de mapas graduados que representa esse elemento conjugado do grupo de mapeamento. Portanto, não se pode ler o shift do twist apenas comparando a lista de graus acima.

## 5. Próxima etapa técnica

Construir a ação do gerador parabólico conjugado sobre o modelo de tipo D:
1. fixar os dois arcos parametrizadores e a identificação da superfície após a conjugação;
2. calcular a imagem dos arcos e a correspondência dos doze geradores;
3. determinar os morfismos em \(\mathcal B\) induzidos pelos caminhos relativos aos arcos;
4. verificar se a equivalência de tipo D é homogênea e calcular seu grau;
5. transportar o resultado de volta para slope zero.

O exemplo \(T_2\) dá a realização geométrica e a graduação-base. O que falta é a representação graduada da ação do twist no tipo D.

## 6. Fontes primárias

- A. Kotelskiy, L. Watson e C. Zibrowius, *Khovanov homology and strong inversions*, Observations in Mathematics 5 (2022), artigo 10, §§2–3, DOI 10.2140/obs.2022.5.10.
- A. Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, §2.3 e Definição 2.4, DOI 10.1007/s00208-023-02697-5.

**Conclusão:** agora temos um modelo tipo D explícito e uma normalização simétrica para o caso-base \(s_2\), além de um tangle que o realiza. Ainda não há resultado sobre o shift produzido pelo twist; o elo faltante é a ação graduada do parabolico conjugado no tipo D.
