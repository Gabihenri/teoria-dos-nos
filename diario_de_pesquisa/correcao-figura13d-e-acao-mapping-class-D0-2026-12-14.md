# Correção da leitura da Figura 13(d) e consequência de naturalidade para D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção de interpretação visual e identificação exata da matriz na convenção do artigo.

## 1. Correção necessária

A análise anterior descreveu as faixas horizontais e verticais visíveis na Figura 13(d) como se fossem os dois arcos parametrizadores. Essa identificação não está justificada e deve ser retirada.

A leitura direta da Figura 13(d), p. 1498, mostra:
- a malha de punctures não especiais (pontos circulares);
- os punctures especiais representados por quadrados;
- as regiões não adjacentes e suas pré-imagens sombreadas;
- o lift da multicurva de \(\widetilde{\mathrm{BN}}(P_{2,-3})\).

O texto de §5.3 diz explicitamente que as faces não adjacentes e suas pré-imagens são as regiões sombreadas. Já o texto de §6.1 diz que os arcos parametrizadores terminam nos vértices dos quadrados. Portanto, as faixas sombreadas não devem ser confundidas com os arcos pontilhados da parametrização. O desenho não autoriza concluir que um dos arcos é horizontal e o outro vertical.

O cálculo linear das imagens de retas completas continua correto como cálculo independente:
\[
D_0(x,y)=(x+2y,y).
\]
Horizontais são preservadas como conjuntos; verticais são enviadas a retas oblíquas. Mas isso não identifica a imagem dos arcos reais, que têm endpoints e classes relativas específicos.

## 2. Identificação exata de D₀ na convenção de §5.3

O artigo define a ação por matrizes da forma
\[
\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1,
\]
e afirma que essa transformação leva retas de slope zero a retas de slope \(p/q\).

A matriz estudada é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Logo, na convenção do artigo,
\[
q=1,\quad r=2,\quad p=0,\quad s=1,
\qquad p/q=0.
\]
Portanto, \(D_0\) pertence ao estabilizador do slope zero. Isso confirma que a ação preserva a direção/slope zero, mas não prova que fixa a curva especial \(s_{2n}(0)\): a definição de \(s_{2n}(p/q)\) usa a imagem de uma curva imersa específica, não apenas sua direção assintótica.

## 3. Naturalidade: igualdade correta para o tangle transformado

O Teorema 5.2 afirma a naturalidade da construção:
\[
\widetilde{\mathrm{Kh}}(\tau(T))
=\tau\bigl(\widetilde{\mathrm{Kh}}(T)\bigr),
\]
e analogamente para \(\widetilde{\mathrm{BN}}\), para \(\tau\in\mathrm{Mod}(S^2_4)\).

Aplicando \(\tau=D_0\), obtemos
\[
\widetilde{\mathrm{Kh}}(D_0(T))
=D_0\bigl(\widetilde{\mathrm{Kh}}(T)\bigr).
\]
Essa é a consequência rigorosa da naturalidade. Ela relaciona o invariante do tangle transformado com a curva transformada.

Não se pode substituir o lado esquerdo por \(\widetilde{\mathrm{Kh}}(T)\) sem demonstrar que \(D_0(T)\) é isotópico a \(T\) relativamente à estrutura marcada. Tampouco a naturalidade, isoladamente, fixa o shift absoluto da graduação.

## 4. Consequências para a pergunta sobre s₂(0)

Para a curva especial abstrata, o dado \(p/q=0\) informa apenas que \(D_0\) preserva o slope. A questão relevante permanece sendo se
\[
D_0(s_2(0))\simeq s_2(0)
\]
como curva imersa marcada na esfera quatro-pontuada, e, se sim, se a equivalência pode ser realizada de modo compatível com a parametrização Khovanov e com a graduação.

Para resolver isso, é necessário reconstruir a curva \(s_2(0)\) da Figura 14(a) e seu lift na Figura 14(d), acompanhar os segmentos e endpoints marcados sob \(D_0\), e comparar a classe de homotopia relativa no recobrimento. Não basta comparar retas de slope zero.

## 5. Fonte primária e localizações

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), 1467–1524, DOI 10.1112/S0010437X24007152.

- Figura 13(c–d), p. 1498: arcos pontilhados, lift da parametrização, multicurva BN e regiões sombreadas.
- §5.1, Example 5.4: parametrização por dois arcos pontilhados.
- Teorema 5.2, p. 1498: naturalidade sob mapping classes.
- §5.3, p. 1500: matriz \(\begin{pmatrix}q&r\\p&s\end{pmatrix}\) e ação nos slopes.
- Figura 14, p. 1501: curvas \(r_n(0)\), \(s_{2n}(0)\) e seus lifts.
- §6.1, p. 1501: puncture especial representado por quadrados e endpoints dos arcos nos vértices.

PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf

## Conclusão

Correção de escopo: as faixas da Figura 13(d) não são identificadas aqui com os dois arcos parametrizadores. Resultado exato: \(D_0\) é a matriz \((q,r;p,s)=(1,2;0,1)\), portanto preserva o slope zero. Naturalidade fornece a igualdade para o tangle transformado, não invariância automática do tangle original. A isotopia marcada de \(D_0(s_2(0))\) e qualquer shift graduado continuam em aberto.
